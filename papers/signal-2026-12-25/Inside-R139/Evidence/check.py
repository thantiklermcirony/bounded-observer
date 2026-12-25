"""Offline Bultink et al. comparison. Optional local 1711.05336 PDF for source audit."""
from hashlib import sha256
from math import exp, sqrt, log
from pathlib import Path
from statistics import NormalDist
import sys
import zlib


# Fig. 1(d), calibration from the first pulse shape.
ETA = 0.165
ETA_WIDTH = 0.002
# Fig. S2(e), 13 equally spaced drive settings from 0 to 0.4 V.
# y rows of marker centres, measured downward in PDF image object 505.
COH = (1077, 1082, 1119, 1161, 1216, 1252, 1279, 1298, 1311, 1320, 1322, 1325, 1324)
SNR = (1325.5, 1310.5, 1291.5, 1278.5, 1248.5, 1234.5, 1213.5,
       1194.5, 1176.5, 1161.5, 1137.5, 1118.5, 1104.5)
# Left y axis, bottom tick = 0. Right, bottom tick = 0 and top tick = 2.
C0, S0, S2 = 1326, 1329, 1118
C = [(C0-y)/(C0-COH[0]) for y in COH]
S = [2*(S0-y)/(S0-S2) for y in SNR]


def verify_source(pdf):
    """Locate each plotted marker independently of the fitted curves."""
    digest = "313dd9dfeced64bb57b9ec3f612744a5b99a80dbfbe8063299dcefe873b594f7"
    if sha256(pdf).hexdigest() != digest:
        raise ValueError("Different PDF revision or encoding")
    offset = pdf.index(b"stream\n", pdf.index(b"\n505 0 obj\n")) + 7
    data = zlib.decompress(pdf[offset:])
    assert len(data) == 1003*1417*4
    black = bytes((233, 201, 158, 249))
    green = bytes((220, 56, 255, 27))

    def matches(x, y, color, half_width):
        first = 4*(1003*y+x-half_width)
        return data.startswith(color*(2*half_width+1), first)

    for x, row in ((125, C0), (910, S0), (910, S2)):
        assert [y for y in range(row-3, row+4) if matches(x, y, black, 0)] == [
            row-1, row, row+1]
    for i in range(13):
        x = 139 + 63*i
        for color, dx, height, rows in ((green, 2, 15, COH), (black, 4, 16, SNR)):
            # A marker has a thicker solid interior than the dashed fitted line.
            ys = {y for y in range(1052, 1336) if matches(x, y, color, dx)}
            spans = []
            for start in sorted(ys):
                if start-1 in ys:
                    continue
                end = start
                while end+1 in ys:
                    end += 1
                if end-start+1 == height:  # Also skips the larger legend symbol.
                    spans.append((start+end)/2)
            assert spans == [rows[i]], (i, spans)


def prediction(s, eta=ETA):
    return exp(-s*s/(4*eta))


def rms(values):
    return sqrt(sum(x*x for x in values)/len(values))


def error(eta):
    return rms([prediction(s, eta)-c for s, c in zip(S[1:], C[1:])])


def graphical_envelope(n):
    """Independently allow each marker and endpoint tick to move by n pixels.
    Also vary the efficiency by the quoted width. Interval arithmetic overbounds
    the RMS error by ignoring common calibration and tick errors across rows.
    """
    bounds = []
    for yc, ys in zip(COH[1:], SNR[1:]):
        d = 2*n
        low = max(0, (C0-yc-d)/(C0-COH[0]+d))
        high = (C0-yc+d)/(C0-COH[0]-d)
        s_low = max(0, 2*(S0-ys-d)/(S0-S2+d))
        s_high = 2*(S0-ys+d)/(S0-S2-d)
        p_low = prediction(s_high, ETA-ETA_WIDTH)
        p_high = prediction(s_low, ETA+ETA_WIDTH)
        bounds.append(max(abs(high-p_low), abs(low-p_high)))
    return rms(bounds)


def main():
    print("Bultink et al. Fig 1 calibration eta = 0.165. Test on Fig S2.")
    print(f"Baseline marker S = {S[0]:.4f}. Coherence normalized there, no baseline prediction scored.")
    print("Drive_V      S       C_data    C_pred    data-pred")
    for i in range(1, 13):
        p = prediction(S[i])
        print(f"{i/30:7.4f}   {S[i]:7.4f}   {C[i]:7.4f}   {p:7.4f}   {C[i]-p:+9.4f}")
    print("RMS error on normalized coherence, 12 nonzero settings")
    for eta in (ETA/2, ETA, 2*ETA, 1.0):
        print(f"eta = {eta:.4f}    {error(eta):.6f}")
    print(f"1 pixel plus calibration-width sensitivity, RMS upper envelope {graphical_envelope(1):.6f}")
    print("Six drive doublings, RMS of C(2a)-C(a)^k")
    for k in (2, 4):
        print(f"k = {k}   {rms([C[i*2]-C[i]**k for i in range(1,7)]):.6f}")
    print("Conditional Gaussian equal-prior readout, independent repeats, fixed efficiency")
    for accuracy in (0.75, 0.80, 0.85):
        s = 2*NormalDist().inv_cdf(accuracy)
        print(f"accuracy {accuracy:.2f}   S_needed {s:.6f}   C_max {prediction(s):.6f}")
    print(f"Keeping C >= 0.5 gives accuracy <= {NormalDist().cdf(sqrt(ETA*log(2))):.6f}")
    assert 0.0209 < error(ETA) < 0.0211
    assert error(ETA) < graphical_envelope(1) < min(error(ETA/2), error(2*ETA))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify_source(Path(sys.argv[1]).read_bytes())
    main()
