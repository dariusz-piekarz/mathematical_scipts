# Pilot: verified AM2 cache in RTPC/FSG CI (2026-12-13)

User approved optimization after run 49138166101 (AM2 had previously taken
6m48s for three pdflatex passes). No mathematical source or audit status change.

Reuse is limited to exact, validated RTPC-NN request-marker pushes on ITER6.
PR, manual workflow dispatch, structural and ordinary pushes retain the full
AM2 compilation; trusted successful pushes can seed the cache. Restore uses
an exact key only. The key includes the complete bootstrap RTPC AUX, AM2 Git
inputs and shared compilation inputs, workflow/helper identity, native package
and engine versions, and runner/toolchain environment. The full AUX is
intentionally conservative: a change in unused labels can cause a miss.

The recorder collects INPUT entries across all AM2 passes; stored hashes
of actual project and external files must still match. Cached PDF/AUX/log
are checked for integrity, provenance and clean/stable compilation before
copying them into the build. Missing/changed inputs or output corruption
trigger the full build, never a PASS shortcut. Native environment setup is
retained. All other regressions, compilations and the final seven-PDF gate
are preserved. Cache is saved only after that gate succeeds on a trusted
ITER6 push. No PR cache is saved or used.

Production validation required: full PR CI, first trusted cold run (cache
seed), exact warm request (hit; verify final seven-PDF gate and origin),
and miss on actual AUX/source changes. Unit tests cover integrity and
dependency invalidation but do not prove runner cache behavior. Keep the
central integration gate unchanged. Future targeted AUX-export fingerprint
requires separate proof that all imported references are covered.

## Follow-up: cold/warm runs 49141947065 / 49145100248

Both full seven-PDF gates passed. The second exact request was a cache miss
despite identical Git compilation inputs. Keys: 5065431197b9... and
13d5e91d74cc.... Both runner images report ubuntu-26.04, release 20261129.15,
and the same 82 installed-package setup/version lines, but different cloud
mirrors (Azure/AWS). Version 1 did not expose per-component digests, so the
exact differing component is not established.

Version 2 uses the TeX/font package inventory, hashes of pdflatex/kpsewhich
and their dynamic libraries, native TeX configuration, relevant environment,
complete external AUX, Git inputs and existing recorded-input/output checks.
Unrelated cloud agent packages no longer alter the key. Full system inventory
and every key component are logged as digests for comparison, without raw
environment values. The key schema changes; old caches cannot be used.
A fresh full PR validation and trusted cold/warm validation are required.
No cache hit or performance improvement is claimed yet.

## Follow-up V3: verified exact hit rejected on generated native format

Warm run 49150462642 restored exact V2 key 709c2dd2fe82... but correctly
rejected abs:/var/lib/texmf/web2c/pdftex/pdflatex.fmt (changed hash).
All V2 key components were identical to cold run 49149115599; final
seven-PDF gate passed after fallback (AM2 5m56s). No saved format is copied
or ignored, and all recorder hashes remain mandatory.

V3 rebuilds only the native pdflatex format after package installation,
using a fixed format-generation epoch (2026-01-01 UTC),
SOURCE_DATE_EPOCH and FORCE_SOURCE_DATE=1. These variables are scoped to
fmtutil-sys, not the actual document compilation. Two regenerations and
exact SHA-256 comparison are required before cache identity is computed;
a differing result disables cache and retains full AM2 compilation.
The actual selected format hash is also included in the key. Its recorded
hash is still independently checked at restore. No mathematics changes.

Background: Debian's reproducible live-build hook explicitly identifies
timestamps in generated .fmt files and uses FORCE_SOURCE_DATE before
fmtutil. See https://sources.debian.org/src/live-build/1%3A20250505%2Bdeb13u1/examples/hooks/reproducible/2006-reproducible-texlive-binaries-fmt-files.hook.chroot
and https://manpages.debian.org/trixie/texlive-latex-base/pdflatex.1.en.html .
No changes to hyphenation or TeX input files are made. Full PR CI and
cross-run native format hash / warm reuse evidence are still required.
