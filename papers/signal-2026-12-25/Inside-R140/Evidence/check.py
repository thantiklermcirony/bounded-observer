"""Replay two optical comparisons. Optionally verify the first against a local source PDF."""
from hashlib import sha256
from math import sqrt, log10
from pathlib import Path
import re
from statistics import mean
import sys
import zlib


# Yoshikawa et al. Fig. 7, linear power ratios to the shot trace in each box.
# Each row has the excited input, then empty and excited values for x1,p1,x2,p2.
# The four inputs in order are x1, p1, x2, p2. Repeated blue traces share data.
ROWS = (
    (10.747227, 3.437475, 24.493767, 3.145779, 3.183171, 3.400679, 13.177891, 3.260291, 3.252832),
    (10.348784, 3.437481, 3.420470, 3.145781, 22.295021, 3.400681, 3.420951, 3.260288, 12.458874),
    (12.925432, 3.437487, 16.833344, 3.145786, 3.174558, 3.400674, 31.034252, 3.260291, 3.229361),
    (8.692183, 3.437482, 3.412624, 3.145780, 10.246228, 3.400672, 3.368975, 3.260289, 19.255324),
)


# Lock-in centres, Figs 3(a) and 5(a), common scale on both axes.
# Each row is origin x,p, green x,p, blue x,p. No theory points.
CENTRES = (
    (1198.13, 4283.63, 1345.95, 4422.9, 1330.65, 4161.9),
    (3828.52, 4283.63, 3970.5, 4123.43, 3971.63, 4456.65),
)


def extract(pdf):
    prefix = b"3809.45 6280.4 m"
    d = None
    checked_centres = False
    for m in re.finditer(rb"(?<!end)stream\r?\n(.*?)endstream", pdf, re.S):
        try:
            raw = zlib.decompress(m[1])
        except zlib.error:
            continue
        if b"1345.95 4422.9 m" in raw:
            for x0, p0, x1, p1, x2, p2 in CENTRES:
                assert f"{x0} 3848.25 m\n{x0} 4718.77 l".encode() in raw
                assert f"{p0} m".encode() in raw
                for x,p in ((x1,p1),(x2,p2)):
                    assert f"1 J\n{x} {p} m\n{x} {p} l".encode() in raw
            checked_centres = True
        if prefix in raw:
            d = raw[raw.index(prefix):].decode("latin-1")
            break
    assert checked_centres and d and "3809.45 7233.33 m" in d
    curves = []
    for m in re.finditer(r"([01] [01] [01]) RG\n((?:[\d.]+ [\d.]+ [lm]\n|S\n){300,})",d):
        xy = re.findall(r"([\d.]+) ([\d.]+) [lm]",m[2])
        points = dict(xy)  # repeated points at the three joins
        assert len(points)==401
        curves.append((m[1], list(map(float,points.values()))))
    assert len(curves)==56
    unit = (7233.33-6280.4)/20
    out = []
    for i in range(4):
        values = []
        for j in (0,2,5,8,11):
            channels = curves[14*i+j:14*i+j+(2 if j==0 else 3)]
            assert [c for c,y in channels] == (["0 1 1","1 0 1"] if j==0 else ["0 1 1","0 0 1","1 0 0"])
            ref = channels[0][1][0]
            powers = [mean(10**((v-ref)/(10*unit)) for v in y) for c,y in channels]
            values.extend(round(v/powers[0],6) for v in powers[1:])
        out.append(tuple(values))
    return tuple(out)


def amplifier():
    print("Yoshikawa Fig 7. Dimensionless powers in shot-noise units, finite-displacement estimates.")
    for case, start in ((0,5),(1,1)):
        gx, gp, ux, up = [], [], [], []
        for j in range(2):
            row = ROWS[case*2+j]
            x0,x1,p0,p1 = row[start:start+4]
            gx.append((x1-x0)/(row[0]-1))
            gp.append((p1-p0)/(row[0]-1))
            ux.append(x0)
            up.append(p0)
        n = (mean(ux)+mean(up)-2)/4
        b2 = (sqrt(gx[0])+sqrt(gp[1]))**2/4
        frob = (sum(gx)+sum(gp))/2
        print(f"mode {case+1} -> {2-case}: Vx {mean(ux):.5f} Vp {mean(up):.5f} n_empty {n:.5f}")
        print(f"  power map [[{gx[0]:+.5f}, {gx[1]:+.5f}], [{gp[0]:+.5f}, {gp[1]:+.5f}]]")
        print(f"  diagonal beta^2 {b2:.5f}   beta^2 / n_empty {b2/n:.5f}   margin {n-b2:.5f}")
        print(f"  half squared matrix norm estimate {frob:.5f}   relative scale to equality {n/b2:.5f}")
        print(f"  differential power shift to equality {10*log10(n/b2):.4f} dB")
        stress = (sum(max(0, v+0.01) for v in gx+gp))/2
        print(f"  matrix ceiling under +/-0.01 per squared response {stress:.5f}")
        x0,p0,x,p,u,v = CENTRES[case]
        dx,dp = (u-x0)/(x-x0), (v-p0)/(p-p0)
        print(f"  single-vector lock-in ratios x {dx:.5f} p {dp:.5f}   diagonal beta^2 {(dx-dp)**2/4:.5f}")
        assert stress < n and b2 < n
        assert max(abs(gx[1]),abs(gp[0])) < 0.004
        assert 0.84 < b2/n < 0.90


# Migdall et al. Table 2, measured ratio, IR throughput including overlap,
# independent conventional radiance, with fractional standard uncertainties.
BANDS = (
    (3.415, 0.4381, 0.0072, 0.7433, 0.0092, 0.6057, 0.0130),
    (4.772, 0.9380, 0.0051, 0.5905, 0.0179, 1.6455, 0.0322),
)


def downconversion():
    print("Migdall Table 2. Excess relative to spontaneous counts, arc in photons per mode.")
    for wave, r, sr, t, st, radiance, sn in BANDS:
        ratio = r/(t*radiance)
        sigma = ratio*sqrt(sr**2+st**2+sn**2)
        print(f"{wave:.3f} um   measured {r:.4f}   predicted {t*radiance:.6f}"
              f"   normalized ratio {ratio:.6f}   first-order width {sigma:.6f}")
        print(f"  without IR throughput {r/radiance:.6f}   normalized reciprocal {1/ratio:.6f}")
        assert abs(1-ratio) < 2*sigma


if __name__ == "__main__":
    if len(sys.argv) > 1:
        pdf = Path(sys.argv[1]).read_bytes()
        assert sha256(pdf).hexdigest() == "1fd3300165e9a9f638a62319e39f6728f310058fa2493fac04fd7d5789fd6a4c"
        assert extract(pdf) == ROWS
    amplifier()
    print()
    downconversion()
