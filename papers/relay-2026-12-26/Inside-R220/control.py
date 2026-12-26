"""R220 Control, Section 10. Standard-library, serial, no file outputs."""

from decimal import Decimal as D, localcontext


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def act(matrix, x):
    return [dot(row, x) for row in matrix]


def unit(x):
    norm = dot(x, x).sqrt()
    assert norm > 0
    return [v / norm for v in x]


def prop(t, present):
    """First three columns of the laboratory propagator through order 79."""
    edges = [D("0.5"), D("0.5"), D(1), D(1), D(present)]
    generator = [[D(0)] * 6 for _ in range(6)]
    for j, coupling in enumerate(edges):
        generator[j + 1][j] = coupling
        generator[j][j + 1] = -coupling
    cols = []
    for i in range(3):
        term = [D(int(i == j)) for j in range(6)]
        col = term[:]
        for order in range(1, 80):
            term = [v * t / order for v in act(generator, term)]
            col = [r + s for r, s in zip(col, term)]
        cols.append(col)
    for i, col in enumerate(cols):
        for j, other in enumerate(cols):
            assert abs(dot(col, other) - int(i == j)) < D("1e-75")
    return list(zip(*cols))


def trial(t):
    cut = prop(t, 0)
    full = prop(t, 1)
    left, right = cut[3:5]
    # Cross product gives an input with zero amplitude on both cut loss rows.
    h = unit([left[j - 2] * right[j - 1] - left[j - 1] * right[j - 2]
              for j in range(3)])
    a = unit([D(int(i == 2)) - h[i] * h[2] for i in range(3)])
    w = unit(act(cut[:3], h))
    assert abs(dot(h, a)) < D("1e-75")
    assert all(abs(v) < D("1e-75") for v in act(cut[3:], h))
    false = abs(dot(w, act(cut[:3], a)))
    rotation = abs(dot(w, act(full[:3], a)))
    survival = dot(w, act(full[:3], h))
    loss = 1 - survival ** 2
    assert false < D("1e-79")
    assert rotation > 0 and 0 < loss < 1

    # Section 8. Mix the protected mode with an uncoupled mode at amplitude
    # alpha = T on the active part. The same generator is used every time.
    alpha = t
    idle = (1 - alpha ** 2).sqrt()
    mixed_w = [alpha * v for v in w] + [idle]
    mixed_h = [alpha * v for v in h]
    mixed_rotation = abs(dot(mixed_w, act(full[:3], a) + [D(0)]))
    mixed_loss = 1 - dot(mixed_w, act(full[:3], mixed_h) + [idle]) ** 2
    assert abs(mixed_rotation / (alpha * rotation) - 1) < D("1e-45")
    residual = mixed_loss / alpha ** 2 - loss
    assert abs(residual - (1 - alpha ** 2) * (1 - survival) ** 2) < D("1e-70")
    return rotation * 96768 / t ** 8, loss * 8294400 / t ** 10, false


def main():
    with localcontext() as ctx:
        ctx.prec = 80
        print("R220 CONTROL  T  rotation/(T^8/96768)  loss/(T^10/8294400)  cut leakage")
        previous = (D(1), D(1))
        for t in map(D, ["0.2", "0.1", "0.05", "0.01", "0.001"]):
            rotation, loss, leakage = trial(t)
            errors = (abs(rotation - 1), abs(loss - 1))
            for err, prior in zip(errors, previous):
                assert err < prior
                assert err < D("0.07") * t ** 2
            previous = errors
            print(f"R220 CONTROL  {t}  {rotation:.10f}  {loss:.10f}  {leakage:.3E}")
        assert max(previous) < D("1e-7")
        print("R220 CONTROL PASS  5 deadlines, fixed generator, idle-mode check")


if __name__ == "__main__":
    main()
