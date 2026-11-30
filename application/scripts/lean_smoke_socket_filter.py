"""CI-only seccomp restriction inherited by the pinned Ollama exec.

This blocks new AF_UNIX and AF_VSOCK sockets in the runtime child. It
does not certify every IPC channel or grant inference authorization.
"""
import ctypes
import errno
import socket
import sys


class ArgCompare(ctypes.Structure):
    _fields_ = [
        ("arg", ctypes.c_uint),
        ("op", ctypes.c_int),
        ("datum_a", ctypes.c_uint64),
        ("datum_b", ctypes.c_uint64),
    ]


def install_and_probe():
    """Install in a dedicated no-new-privs child; failures abort launch."""
    if sys.platform != "linux" or not hasattr(socket, "AF_VSOCK"):
        raise RuntimeError("Linux socket filter prerequisites missing")
    lib = ctypes.CDLL("libseccomp.so.2")
    lib.seccomp_init.argtypes = [ctypes.c_uint32]
    lib.seccomp_init.restype = ctypes.c_void_p
    lib.seccomp_release.argtypes = [ctypes.c_void_p]
    lib.seccomp_release.restype = None
    lib.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    lib.seccomp_syscall_resolve_name.restype = ctypes.c_int
    lib.seccomp_rule_add_array.argtypes = [
        ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int,
        ctypes.c_uint, ctypes.POINTER(ArgCompare),
    ]
    lib.seccomp_rule_add_array.restype = ctypes.c_int
    lib.seccomp_load.argtypes = [ctypes.c_void_p]
    lib.seccomp_load.restype = ctypes.c_int
    ctx = lib.seccomp_init(0x7FFF0000)  # SCMP_ACT_ALLOW
    if not ctx:
        raise RuntimeError("seccomp_init failed")
    action = 0x00050000 | errno.EAFNOSUPPORT  # SCMP_ACT_ERRNO
    try:
        for name in (b"socket", b"socketpair"):
            number = lib.seccomp_syscall_resolve_name(name)
            if number < 0:
                raise RuntimeError("seccomp syscall unavailable")
            for family in (socket.AF_UNIX, socket.AF_VSOCK):
                cmp = ArgCompare(0, 4, int(family), 0)  # SCMP_CMP_EQ
                if lib.seccomp_rule_add_array(ctx, action, number, 1, ctypes.byref(cmp)):
                    raise RuntimeError("seccomp rule installation failed")
        if lib.seccomp_load(ctx):
            raise RuntimeError("seccomp_load failed")
    finally:
        lib.seccomp_release(ctx)

    def rejected(create):
        try:
            result = create()
        except OSError as exc:
            if exc.errno != errno.EAFNOSUPPORT:
                raise RuntimeError("unexpected socket filter errno") from exc
        else:
            for item in result if isinstance(result, tuple) else (result,):
                item.close()
            raise RuntimeError("forbidden socket creation succeeded")

    rejected(lambda: socket.socket(socket.AF_UNIX, socket.SOCK_STREAM))
    rejected(lambda: socket.socketpair(socket.AF_UNIX))
    rejected(lambda: socket.socket(socket.AF_VSOCK, socket.SOCK_STREAM))
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM):
        pass
