"""Numerical sign/normalization cross-check for the Gauss linking formula."""
import numpy as np


def circles(n, center, reverse1=1, reverse2=1, mirror=1):
    s = np.arange(n) * (2*np.pi/n)
    t = s.copy()
    # Disk of K1 is in xy; K2 crosses it at (0,0,0) for center=1.
    s *= reverse1
    t *= reverse2
    k1 = np.array([np.cos(s), np.sin(s), np.zeros(n)]).T
    v1 = reverse1*np.array([-np.sin(s), np.cos(s), np.zeros(n)]).T
    k2 = np.array([center + np.cos(t), np.zeros(n), mirror*np.sin(t)]).T
    v2 = reverse2*np.array([-np.sin(t), np.zeros(n), mirror*np.cos(t)]).T
    d = k1[:,None,:] - k2[None,:,:]
    norm = np.linalg.norm(d, axis=2)
    assert np.min(norm) > 0.5
    cross = np.cross(v1[:,None,:], v2[None,:,:])
    # Negative coordinate orientation is the convention in TWZ-02/03.
    return -(2*np.pi/n)**2/(4*np.pi)*np.sum(np.sum(d*cross, axis=2)/norm**3)


for center in (1., 3., 4.):
    for reverse1 in (-1, 1):
        for reverse2 in (-1, 1):
            for mirror in (-1, 1):
                for n in (48, 96, 192):
                    result = circles(n, center, reverse1, reverse2, mirror)
                    expected = reverse1*reverse2*mirror if center == 1. else 0
                    assert abs(result-expected) < 1e-8, (result, expected)
print("TWZ03: 72 Gauss quadratures, sign reversal, mirror, Hopf and unlink PASS")
