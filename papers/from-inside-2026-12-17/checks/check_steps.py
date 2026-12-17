"""If links are alike and echoes count them, edges grow in whole steps. Could today's black holes show it?

Formula for what a spinning hole can take in, if its edge grows in steps of alpha Planck areas:
  M w_n = [ n alpha sqrt(1-a^2) + 8 pi a m ] / [ 16 pi (1 + sqrt(1-a^2)) ]        Foit & Kleban, arXiv 1611.07009, eq. 4
How a hole rings (l = m = 2, first tone), fit of Berti, Cardoso & Will 2006:
  M w = 1.5251 - 1.1568 (1-a)^0.1292,   Q = 0.7000 + 1.4187 (1-a)^-0.4990
The comparison of the two is our own estimate.
"""
from math import pi, sqrt, log, exp

PLANCK_AREA = 2.612e-70  # square metres, hbar G / c^3


def ring(a):
    w = 1.5251 - 1.1568 * (1 - a) ** 0.1292
    q = 0.7000 + 1.4187 * (1 - a) ** -0.4990
    return w, w / (2 * q)


def line(n, alpha, a, m=2):
    s = sqrt(1 - a * a)
    return (n * alpha * s + 8 * pi * a * m) / (16 * pi * (1 + s))


print("smallest step, two ways to be for each link: %.2f Planck areas = %.2e square metres" % (4 * log(2), 4 * log(2) * PLANCK_AREA))
print("\nspin  ring   its half width   gap between steps: k=2     k=3     k=10    | k needed to see steps")
for a in (0.0, 0.3, 0.5, 0.68, 0.8, 0.9):
    w, half = ring(a)
    gap = lambda k: line(1, 4 * log(k), a) - line(0, 4 * log(k), a)
    per = line(1, 1, a) - line(0, 1, a)
    need = exp(2 * half / per / 4)
    print("%.2f  %.3f  %.3f                             %.4f  %.4f  %.4f  | %.0f" % (a, w, half, gap(2), gap(3), gap(10), need))
print("\nA gap smaller than twice the half width is smeared out by the ringing itself.")
