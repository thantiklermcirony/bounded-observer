"""What a loop leaves over: tests outside the quantum computers. Expectations are in SHADOWS.md, written first.
Run: python shadows.py          (numpy and scipy, half a minute)

Sources, all read from web pages on 16 December 2026:
  sundial   Wikimedia Commons, "1913 sundial.jpg" by TwoWings, Tea Museum, Munnar, India. Marks found by computer in the 3840-pixel view,
            in the band between the two upper engraved lines (quarter hours, half hours and hours all cross it)
  yeast     T. Carlson, Biochemische Zeitschrift 57, 313 (1913), from math.arizona.edu/~dsl/byeast.htm
  people    Wikipedia, "Estimates of historical world population": United Nations (2015) to 1940, US Census Bureau (2017) from 1950
  states    Wikipedia, "Demographic history of the United States": the censuses, in millions
  universe  35 expansion rates from the ages of old galaxies, table in arXiv:2505.18226; the 32 shared with arXiv:2506.12709 agree
  Bach      D. Tymoczko, "Root motion, function, scale-degree" (2003), Examples 4 and 9; Palestrina from Example 4
  rock      T. de Clercq and D. Temperley, Popular Music 30, 47 (2011), Table 3
"""
import itertools
import numpy as np
from scipy.optimize import least_squares

rng = np.random.default_rng(16)
number = lambda a, b, c, d: (a - c) * (b - d) / ((a - b) * (c - d))     # the four readings


def foretell(a, b, c, d):
    "the one two-number step that takes a to b, b to c and c to d: its matrix and the two places it leaves alone"
    A = np.array([[x, 1, -x * y, -y] for x, y in ((a, b), (b, c), (c, d))], float)
    m = np.linalg.svd(A / np.abs(A).max(0))[2][-1] / np.abs(A).max(0)
    p, q, r, s = m; roots = np.roots([r, s - p, -q]) if r else np.array([q / (s - p), np.inf])
    return lambda x: (p * x + q) / (r * x + s), roots


def sets(t, y, gap):
    "all fours with one equal gap"
    at = dict(zip(t, y)); return [(s, number(*[at[s + k * gap] for k in range(4)])) for s in t if all(s + k * gap in at for k in range(4))]


# ---------------------------------------------------------------- S1 the sundial
print("S1  A SUNDIAL IN A PHOTOGRAPH")
morning = {-5: 469.30, -4.75: 778.95, -4.5: 979.19, -4.25: 1135.60, -4: 1240.92, -3.75: 1341.92, -3.5: 1408.34, -3.25: 1471.93, -3: 1524.62,
           -2.75: 1570.88, -2.5: 1612.60, -2.25: 1654.00, -2: 1686.72, -1.75: 1718.91, -1.5: 1747.89, -1.25: 1775.38, -1: 1800.98, -.75: 1828.24,
           -.25: 1881.70, 0: 1910.39}
afternoon = {2: 2165.20, 2.25: 2195.74, 2.5: 2232.09, 2.75: 2274.08, 3: 2325.81, 3.25: 2378.33, 3.5: 2436.00, 3.75: 2504.31, 4: 2602.05,
             4.25: 2704.95, 4.5: 2858.31, 4.75: 3045.55, 5: 3341.80}
px = 2.                                                                  # a fair guess for the error of one engraved mark, in pixels
every = []
for title, marks in (("morning", morning), ("afternoon", afternoon)):
    t, x = np.array(list(marks)), np.array(list(marks.values())); at = dict(marks); rows = []
    for gap in (.25, .5, .75, 1, 1.25, 1.5):
        for s, n in sets(t, x, gap):
            v = np.array([at[s + k * gap] for k in range(4)]); e = np.sqrt(sum(((number(*(v + px * np.eye(4)[k])) - n)) ** 2 for k in range(4)))
            if 0 < n < 4: w = np.degrees(np.arccos(np.sqrt(n / 4))) / gap; rows.append((gap, s, n, w, np.degrees(e / (4 * np.sin(2 * np.radians(w * gap)))) / gap))
    hour = [r for r in rows if r[0] == 1]
    print("  %-9s hour by hour: " % title + "  ".join("from %+.2f: %.3f, %.1f deg" % (s, n, w) for _, s, n, w, _ in hour if float(s).is_integer()))
    r = np.array([r[3:] for r in rows if r[0] == 1]); m = (r[:, 0] / r[:, 1] ** 2).sum() / (1 / r[:, 1] ** 2).sum()
    print("            all %d fours one hour apart, weighted: %.2f degrees an hour, one turn in %.1f hours" % (len(r), m, 360 / m)); every += rows


def dial(p, t): u = np.tan(np.radians(p[3] * t)); return (p[0] + p[1] * u) / (1 + p[2] * u)


def fit(marks, speed=None):
    t, x = np.array(list(marks)), np.array(list(marks.values())); best = None
    for c in (-.03, 0., .03):
        g = lambda p: dial(np.append(p[:3], p[3] if speed is None else speed), t) - x
        f = least_squares(g, [1915., 390., c] + ([15.] if speed is None else []), x_scale=[10, 10, .01] + ([1.] if speed is None else []))
        if best is None or f.cost < best.cost: best = f
    return best, len(t)


tot = []
for title, marks in (("morning", morning), ("afternoon", afternoon)):
    f, n = fit(marks); s2 = 2 * f.cost / (n - 4); e = np.sqrt(np.linalg.inv(f.jac.T @ f.jac)[3, 3] * s2); g = fit(marks, 15.)[0]
    print("  %-9s one curve through all %d marks: %.2f +- %.2f degrees an hour, one turn in %.2f +- %.2f hours; marks off by %.1f px (%.1f px at exactly 15)" % (
        title, n, f.x[3], e, 360 / f.x[3], 360 * e / f.x[3] ** 2, np.sqrt(s2), np.sqrt(2 * g.cost / (n - 3)))); tot.append((f.x[3], e))
v, e = np.array(tot).T; m, s = (v / e ** 2).sum() / (1 / e ** 2).sum(), (1 / e ** 2).sum() ** -.5
print("  together: %.2f +- %.2f degrees an hour, so ONE TURN IN %.2f +- %.2f HOURS" % (m, s, 360 / m, 360 * s / m ** 2))

# ---------------------------------------------------------------- growth
yeast = dict(enumerate([9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0, 513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8]))
world = {1750: .791, 1800: .978, 1850: 1.262, 1900: 1.650, 1910: 1.750, 1920: 1.860, 1930: 2.070, 1940: 2.300}
world |= dict(zip(range(1950, 2017), np.array([2557628654, 2594939877, 2636772306, 2682053389, 2730228104, 2782098943, 2835299673, 2891349717, 2948137248, 3000716593,
    3043001508, 3083966929, 3140093217, 3209827882, 3281201306, 3350425793, 3420677923, 3490333715, 3562313822, 3637159050, 3712697742, 3790326948, 3866568653, 3942096442,
    4016608813, 4089083233, 4160185010, 4232084578, 4304105753, 4379013942, 4451362735, 4534410125, 4614566561, 4695736743, 4774569391, 4856462699, 4940571232, 5027200492,
    5114557167, 5201440110, 5288955934, 5371585922, 5456136278, 5538268316, 5618682132, 5699202985, 5779440593, 5857972543, 5935213248, 6012074922, 6088571383, 6165219247,
    6242016348, 6318590956, 6395699509, 6473044732, 6551263534, 6629913759, 6709049780, 6788214394, 6858584755, 6935999491, 7013871313, 7092128094, 7169968185, 7247892788,
    7325996709]) / 1e9))
states = dict(zip(range(1790, 2021, 10), [3.929214, 5.308483, 7.239881, 9.638453, 12.866020, 17.069453, 23.191876, 31.443321, 38.558371, 50.189209, 62.979766, 76.212168,
    92.228496, 106.021537, 123.202624, 132.164569, 151.325798, 179.323175, 203.211926, 226.545805, 248.709873, 281.421906, 308.745538, 331.449281]))

print("\nS2  YEAST")
step, ends = foretell(*[yeast[h] for h in (0, 3, 6, 9)]); z = 441.0; told = []
for h in (12, 15, 18): z = step(z); told.append("%d h: %.0f (measured %.1f)" % (h, z, yeast[h]))
print("  hours 0, 3, 6, 9 give %.3f. Foretold: %s; ceiling %.0f, floor %.1f" % (number(*[yeast[h] for h in (0, 3, 6, 9)]), ", ".join(told), max(ends), min(ends)))
for gap in (2, 3, 4, 5):
    r = sets(list(yeast), list(yeast.values()), gap); c = [max(foretell(*[yeast[s + k * gap] for k in range(4)])[1].real) for s, _ in r]
    print("  gap %d h, starts 0 to %d: N = %s" % (gap, r[-1][0], " ".join("%.2f" % n for _, n in r)) + "\n      growth per hour from each: " + " ".join("%.2f" % (2 * np.arccosh(np.sqrt(n) / 2) / gap) if n > 4 else "  - " for _, n in r)
          + "\n      ceiling from each:         " + " ".join("%.0f" % v for v in c))

print("\nS3  PEOPLE ON EARTH (billions)")
for gap in (50, 25, 20, 15, 10):
    r = sets(list(world), list(world.values()), gap)
    if gap < 50: r = [q for q in r if q[0] % 5 == 0]
    out = []
    for s, n in r:
        e = foretell(*[world[s + k * gap] for k in range(4)])[1]; up = [v.real for v in e if abs(v.imag) < 1e-9 and v.real > world[s + 3 * gap]]
        out.append("%d-%d: %.2f%s" % (s, s + 3 * gap, n, " (ceiling %.1f)" % min(up) if n > 4 and up else ""))
    print("  gap %d years: " % gap + "; ".join(out))

print("\nS4  PEOPLE IN THE UNITED STATES (millions)")
for gap in (30, 40, 50):
    r = sets(list(states), list(states.values()), gap); out = []
    for s, n in r:
        e = foretell(*[states[s + k * gap] for k in range(4)])[1]; up = [v.real for v in e if abs(v.imag) < 1e-9 and v.real > states[s + 3 * gap]]
        out.append("%d: %.2f%s" % (s, n, " (%.0f)" % min(up) if n > 4 and up else ""))
    print("  gap %d years, start: N (ceiling): " % gap + "; ".join(out))

# ---------------------------------------------------------------- S5 the expanding universe
H = np.array([float(v) for v in """0.07 69.0 19.6 0.09 69.0 11.9991 0.12 68.6 26.2 0.17 83.0 8.00037 0.1791 74.91 3.8069 0.1993 74.96 4.9001 0.2 72.9 29.6 0.27 77.0 13.9986
0.28 88.8 36.6 0.3519 82.78 13.9484 0.3802 83.0 13.54 0.4 95.0 16.9955 0.4004 76.97 10.18 0.4247 87.08 11.24 0.4497 92.78 12.9 0.4783 80.91 9.044 0.47 89.0 49.6
0.48 97.0 62.0024 0.5929 103.8 12.4975 0.6797 91.6 7.9619 0.75 98.8 33.6 0.75 105.0 10.76 0.7812 104.5 12.1951 0.8 113.1 31.2 0.8754 125.1 16.7009 0.88 90.0 39.996
0.9 117.0 23.0022 1.037 153.7 19.6736 1.26 135.0 65.0 1.3 168.0 17.0016 1.363 160.0 33.58 1.43 177.0 18.0009 1.53 140.0 14.0 1.75 202.0 39.996 1.965 186.5 50.43""".split()]).reshape(-1, 3)
z, h, dh = H.T; GYR = 977.8                                                # 1/(km/s/Mpc) in billions of years
print("\nS5  THE EXPANDING UNIVERSE: -dH/dt = C (H^2 - F^2), that is H = F coth(C F t), the law of UHL read upside down")


def run(free_c, zz=z, hh=h, ss=dh):
    def g(p): c = p[2] if free_c else 1.5; return (np.sqrt(np.maximum(p[0] + (p[1] ** 2 - p[0]) * (1 + zz) ** (2 * c), 1e-6)) - hh) / ss
    f = least_squares(g, [3000., 68.] + ([1.5] if free_c else []), x_scale=[1000, 10] + ([.3] if free_c else [])); return f, np.sqrt(np.diag(np.linalg.inv(f.jac.T @ f.jac)))


for free in (False, True):
    f, e = run(free); F2, H0 = f.x[:2]; c = f.x[2] if free else 1.5; F = np.sqrt(max(F2, 0))
    print("  C %s: F^2 = %.0f +- %.0f (%.1f standard errors above zero), final rate F = %.1f, today %.1f +- %.1f km/s/Mpc%s; chi^2 %.1f for %d" % (
        "free" if free else "= 3/2, as for ordinary matter", F2, e[0], F2 / e[0], F, H0, e[1], ", C = %.2f +- %.2f" % (c, e[2]) if free else "", 2 * f.cost, len(z) - len(f.x)))
    if not free:
        w = c * F * 3 / GYR; age = np.arctanh(F / H0) / (c * F) * GYR; n = 4 * np.cosh(w) ** 2
        t = age - np.array([9, 6, 3, 0.]); r = F / np.tanh(c * F * t / GYR); print("      four readings three billion years apart: %s -> N = %.3f; time since 1/H = 0: %.1f billion years" % (" ".join("%.0f" % v for v in r), number(*r), age))
        b = [];
        for _ in range(400):
            q, _e = run(False, hh=F / F * np.sqrt(F2 + (H0 ** 2 - F2) * (1 + z) ** 3) + dh * rng.normal(size=len(z))); b.append(q.x[0])
        print("      400 made-up universes with this F: F^2 scatters by %.0f; below zero in %.1f%%" % (np.std(b), 100 * np.mean(np.array(b) < 0)))

# ---------------------------------------------------------------- S6 music
bach = np.array([[73, 36, 1, 74, 99, 26, 6], [7, 12, 1, 2, 39, 5, 20], [0, 4, 1, 5, 1, 8, 1], [33, 16, 3, 14, 40, 5, 25], [174, 2, 3, 11, 40, 29, 0], [10, 19, 5, 16, 18, 9, 10],
                 [43, 0, 2, 3, 3, 2, 0]], float); names_b = "I ii iii IV V vi vii".split(); assert bach.sum() == 956
rock = np.array([[0, 25, 132, 94, 44, 1052, 2, 710, 104, 302, 470, 16], [31, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 12], [120, 1, 0, 2, 20, 58, 0, 97, 0, 24, 10, 0], [50, 6, 6, 0, 0, 64, 2, 2, 67, 0, 41, 0],
                 [16, 0, 39, 0, 0, 46, 0, 6, 0, 60, 3, 4], [1162, 14, 30, 98, 45, 0, 4, 514, 57, 72, 90, 4], [7, 0, 0, 6, 0, 10, 0, 0, 0, 0, 0, 0], [788, 0, 36, 6, 17, 392, 4, 0, 6, 191, 48, 0],
                 [208, 0, 1, 20, 0, 22, 6, 22, 0, 10, 78, 0], [144, 0, 87, 0, 32, 260, 0, 124, 21, 0, 3, 0], [386, 0, 0, 11, 2, 188, 2, 26, 114, 6, 0, 0], [18, 0, 0, 0, 12, 0, 4, 0, 0, 3, 0, 0]], float)
names_r = "I bII II bIII III IV #IV V bVI VI bVII VII".split()
print("\nS6  MUSIC: how many chord changes until a listener is 99% sure the tape runs backwards")


def arrow(c, add=.5):
    "evidence per change for a memoryless listener who knows both tables; repeats left out"
    c = c + add * (c + c.T > 0); np.fill_diagonal(c, 0); P = c / c.sum(1, keepdims=True); w = np.linalg.eig(P.T); s = np.real(w[1][:, np.argmax(w[0].real)]); s /= s.sum()
    J = s[:, None] * P; ok = J > 0; B = (J.T / s[:, None]); return (J[ok] * np.log(P[ok] / B[ok])).sum(), P, B, s


def wait(c, sure=99., tries=4000):
    "play the music forwards or backwards; count changes until the odds reach 99 to 1, and how often the listener is then wrong"
    _, P, B, s = arrow(c); L = np.log(np.where(P > 0, P, 1) / np.where(B > 0, B, 1)); n = len(s); cp = np.cumsum(P, 1); steps, wrong = [], 0
    for _ in range(tries):
        x, o, k = rng.choice(n, p=s), 0., 0
        while abs(o) < np.log(sure) and k < 20000: y = min(np.searchsorted(cp[x], rng.random()), n - 1); o += L[x, y]; x = y; k += 1
        steps.append(k); wrong += o < 0
    return np.mean(steps), np.median(steps), 100 * wrong / tries


for title, c, names in (("Bach", bach, names_b), ("rock", rock, names_r)):
    s = arrow(c)[0]; null = []
    for _ in range(300):
        q = (c + c.T) / 2; np.fill_diagonal(q, 0); null.append(arrow(rng.poisson(q).astype(float))[0])
    boot = [arrow(rng.poisson(np.where(np.eye(len(c)) > 0, 0, c)).astype(float))[0] for _ in range(300)]; m, md, bad = wait(c)
    print("  %s: evidence per change %.3f +- %.3f (a directionless piece of the same size would show %.3f +- %.3f by luck); 99%% sure after %.0f changes on average, %.0f in the middle case, wrong %.1f%% of the time"
          % (title, s, np.std(boot), np.mean(null), np.std(null), m, md, bad))
    k = {v: i for i, v in enumerate(names)}
    for loop in (("I", "IV", "V"), ("I", "ii" if "ii" in k else "II", "V"), ("I", "V", "vi" if "vi" in k else "VI"), ("I", "vi" if "vi" in k else "VI", "IV"), ("I", "bVII", "IV")):
        if not all(v in k for v in loop): continue
        i = [k[v] for v in loop]; f = [c[i[a], i[(a + 1) % 3]] for a in range(3)]; b = [c[i[(a + 1) % 3], i[a]] for a in range(3)]
        if min(f + b) == 0: continue
        l = np.log(np.prod(f) / np.prod(b)); e = np.sqrt(sum(1 / v for v in f + b)); print("      loop %s: leaves %+.2f +- %.2f, %.1f times likelier one way round; reading tanh(half) = %+.2f" % ("-".join(loop + loop[:1]), l, e, np.exp(abs(l)), np.tanh(l / 2)))
for title, pairs in (("Bach, size of the move only", ((1842, 510), (682, 533), (318, 1354))), ("Palestrina, size of the move only", ((319, 168), (253, 152), (91, 176))),
                     ("rock, size of the move only", ((2266, 2220), (736, 866), (1497, 1548)))):
    v = np.array(pairs, float); T = v.sum(); s = ((v[:, 0] - v[:, 1]) * np.log(v[:, 0] / v[:, 1])).sum() / T; print("  %-34s %.4f per change, %.0f changes" % (title + ":", s, np.log(99) / s))
