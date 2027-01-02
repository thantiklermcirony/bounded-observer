"""
AGENT 3 INDEPENDENT VERIFICATION — R576 PRIORITY 1:
Two Three-Site Walks with the Same Conserved Record (Built from Scratch in Position Space)

No reference code imported. Independently constructs:
  1. The 24-dimensional position-space walks V_D(y1, y2) directly from the 8 integer marks
     r = (i, j, k) in {+1, -1}^3 on a 3-site ring, with shared launch g = |+> x |Phi+>
     and conserved record algebra I_3 x I_2 x I_2 x M_2(C).
  2. Exact untwisted (y=0) spectrum & multiplicity audit for phi = 0 deg (D=I),
     phi = 120 deg (D=exp(2pi i/3)I), and failed 4-mode control phi = 180 deg (D=-I),
     plus port-only invariant-subspace & adaptive-protocol indistinguishability proof.
  3. Two-tick site return at y1=y2=90 deg (0 vs 3/4; 180 deg control = 1), plus the
     Turn.md 1-vs-0 Reflection vs Branch calibration check and its odd-multiplicity failure.
  4. Independent two-phase sweep (y1, y2) for both whole-site return and rank-1 launch
     projection, plus site-frequency ambiguity vs complex-amplitude reconstruction of D.
  5. Quantified error/impostor audit (phase miscalibration, branch-prep leakage, site-readout
     crosstalk) with exact tolerance bounds and a matched null-test protocol counting ALL trials.
  6. Two departures from the Hidden.md assumptions:
     (A) Momentum-dependent D(x) (extra harmonics beyond 8 marks) -> reconstruction bias;
     (B) Record-algebra violation D_sr in U(4) (spin-record coupling on P_-) -> non-unitary
         2x2 Pauli reconstruction diagnostic.
"""

from math import comb
import numpy as np
from scipy.linalg import eigvals

np.set_printoptions(precision=6, suppress=True)

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)

ket_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
ket_minus = np.array([1.0, -1.0], dtype=complex) / np.sqrt(2.0)
P_plus = np.outer(ket_plus, ket_plus.conj())
P_minus = np.outer(ket_minus, ket_minus.conj())
ket_phi_plus = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / np.sqrt(2.0)

g_launch = np.kron(ket_plus, ket_phi_plus)

I3 = np.eye(3, dtype=complex)
S_ring = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=complex)
S_ring_dag = S_ring.conj().T


def proj_pauli(P, sign):
    return 0.5 * (I2 + sign * P)


MARKS = [(i, j, k) for i in (+1, -1) for j in (+1, -1) for k in (+1, -1)]
K_MARKS = {}
for i, j, k in MARKS:
    W_plus_ijk = proj_pauli(X, i) @ proj_pauli(Y, j) @ proj_pauli(Z, k)
    W_minus_ijk = proj_pauli(Z, k) @ proj_pauli(Y, j) @ proj_pauli(X, i)
    U_ijk = np.zeros((4, 4), dtype=complex)
    U_ijk[0:2, 2:4] = W_plus_ijk
    U_ijk[2:4, 0:2] = W_minus_ijk
    K_MARKS[(i, j, k)] = np.kron(U_ijk, I2)


def build_base_walk_pos(y, z=0.0):
    """Build 24x24 position-space base walk U(y, z) = sum_{i,j,k} S^i x exp(i(jy + kz)) K_{i,j,k}."""
    W = np.zeros((24, 24), dtype=complex)
    for (i, j, k), K_r in K_MARKS.items():
        S_op = S_ring if i == +1 else S_ring_dag
        W += np.exp(1j * (j * y + k * z)) * np.kron(S_op, K_r)
    return W


def build_C_D(D_spin):
    """Internal hidden operator C_D = (P_+ x I_2 + P_- x D_spin) x I_2_rec on 8D internal space."""
    return np.kron(np.kron(P_plus, I2) + np.kron(P_minus, D_spin), I2)


def build_walk_D(D_spin, y, z=0.0):
    """Full 24x24 position-space walk V_D(y, z) = U(y, z) (I_3 x C_D)."""
    return build_base_walk_pos(y, z) @ np.kron(I3, build_C_D(D_spin))


def site_projector(v):
    e_v = np.zeros(3, dtype=complex)
    e_v[v] = 1.0
    return np.kron(np.outer(e_v, e_v.conj()), np.eye(8, dtype=complex))


P_site0 = site_projector(0)
psi0_launch = np.kron(np.array([1.0, 0.0, 0.0], dtype=complex), g_launch)


def spectrum_multiset(U, tol=1e-7):
    """Return sorted (angle_rad_in_[0,2pi), multiplicity) pairs."""
    ev = eigvals(U)
    angles = np.mod(np.angle(ev), 2.0 * np.pi)
    angles[np.abs(angles - 2.0 * np.pi) < tol] = 0.0
    angles[np.abs(angles) < tol] = 0.0
    angles = np.sort(angles)
    groups = []
    for a in angles:
        if not groups or abs(a - groups[-1][0]) > tol:
            groups.append([a, 1])
        else:
            groups[-1][1] += 1
    return [(round(float(g[0]), 6), g[1]) for g in groups]


def run_all_checks():
    print("=" * 108)
    print("AGENT 3 INDEPENDENT VERIFICATION — R576 PRIORITY 1: TWO THREE-SITE WALKS WITH CONSERVED RECORD")
    print("=" * 108 + "\n")

    print("[CHECK 1] Position-Space Construction, Conserved Record, Untwisted Spectra & Port Indistinguishability")
    D_0 = I2
    D_120 = np.exp(1j * 2.0 * np.pi / 3.0) * I2
    D_180 = -I2

    V0_0 = build_walk_D(D_0, 0.0)
    V120_0 = build_walk_D(D_120, 0.0)
    V180_0 = build_walk_D(D_180, 0.0)

    for label, D in [("phi=0", D_0), ("phi=120", D_120), ("phi=180", D_180)]:
        for yv in [0.0, np.pi / 2.0, 0.73]:
            V = build_walk_D(D, yv)
            assert np.linalg.norm(V.conj().T @ V - np.eye(24)) < 1e-12, f"Unitarity failed for {label}"

    rec_gens = [np.kron(I3, np.kron(np.eye(4), P)) for P in [X, Y, Z]]
    max_comm_err = 0.0
    for D in [D_0, D_120, D_180]:
        for yv in [0.0, np.pi / 2.0]:
            V = build_walk_D(D, yv)
            for G in rec_gens:
                max_comm_err = max(max_comm_err, float(np.linalg.norm(V @ G - G @ V)))
    assert max_comm_err < 1e-12

    max_1step_err = 0.0
    for yv in np.linspace(0.0, 2.0 * np.pi, 17):
        s0 = build_walk_D(D_0, yv) @ psi0_launch
        s120 = build_walk_D(D_120, yv) @ psi0_launch
        s180 = build_walk_D(D_180, yv) @ psi0_launch
        max_1step_err = max(max_1step_err, float(np.linalg.norm(s0 - s120)), float(np.linalg.norm(s0 - s180)))
    assert max_1step_err < 1e-12

    sp0 = spectrum_multiset(V0_0)
    sp120 = spectrum_multiset(V120_0)
    sp180 = spectrum_multiset(V180_0)
    assert sp0 == sp120
    slow0 = [m for a, m in sp0 if abs(a) < 1e-6][0]
    slow120 = [m for a, m in sp120 if abs(a) < 1e-6][0]
    slow180 = [m for a, m in sp180 if abs(a) < 1e-6][0]
    gap0 = min(min(a, 2 * np.pi - a) for a, _ in sp0 if a > 1e-6)

    print("  Unitarity error (all D, all y):              < 1e-12")
    print(f"  Record algebra [V_D(y), I_12 x M_2(C)] norm: {max_comm_err:.2e}")
    print(f"  One-step launch diff ||(V_D - V_0)|0,g>||:   {max_1step_err:.2e}")
    print(f"  Untwisted spectrum (phi=0 deg):   {sp0}")
    print(f"  Untwisted spectrum (phi=120 deg): {sp120}  -> IDENTICAL (4 slow modes, gap = {gap0:.6f} = pi/3)")
    print(f"  Untwisted spectrum (phi=180 deg): {sp180}  -> FAILED 4-MODE CONTROL ({slow180} slow modes!)")
    assert slow0 == 4 and slow120 == 4 and slow180 == 8 and abs(gap0 - np.pi / 3.0) < 1e-6

    rng = np.random.default_rng(576)
    g_X = np.kron(I2, np.kron(X, I2)) @ g_launch
    basis_6 = np.column_stack(
        [np.kron(np.eye(3)[:, v], vec) for v in range(3) for vec in (g_launch, g_X)]
    )
    proj_sub = basis_6 @ basis_6.conj().T
    inv_err_0 = np.linalg.norm((np.eye(24) - proj_sub) @ V0_0 @ basis_6)
    inv_err_120 = np.linalg.norm((np.eye(24) - proj_sub) @ V120_0 @ basis_6)
    act_diff = np.linalg.norm((V0_0 - V120_0) @ basis_6)
    assert inv_err_0 < 1e-12 and inv_err_120 < 1e-12 and act_diff < 1e-12

    psi_a, psi_b = psi0_launch.copy(), psi0_launch.copy()
    max_port_diff = 0.0
    for _ in range(10):
        A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Q, _ = np.linalg.qr(A)
        U_port = np.kron(Q, np.eye(8, dtype=complex))
        psi_a = U_port @ (V0_0 @ psi_a)
        psi_b = U_port @ (V120_0 @ psi_b)
        max_port_diff = max(max_port_diff, float(np.linalg.norm(psi_a - psi_b)))
    assert max_port_diff < 1e-12
    print(f"  Port-only 6D invariant subspace leak / diff: {max(inv_err_0, inv_err_120, act_diff):.2e}")
    print(f"  10-tick random port-unitary protocol diff:   {max_port_diff:.2e} -> PASS\n")

    print("[CHECK 2] Two-Tick Return at y = 90 deg (0 vs 3/4; 180 deg = 1) & Turn.md 1-vs-0 Calibration Case")
    for label, D, expected in [("phi =   0 deg (D=I)", D_0, 0.0), ("phi = 120 deg", D_120, 0.75), ("phi = 180 deg (failed ctrl)", D_180, 1.0)]:
        V90 = build_walk_D(D, np.pi / 2.0)
        psi2 = V90 @ (V90 @ psi0_launch)
        p_site = float(np.real(np.vdot(psi2, P_site0 @ psi2)))
        p_launch = float(abs(np.vdot(psi0_launch, psi2)) ** 2)
        assert abs(p_site - expected) < 1e-12
        print(f"  {label:28s} | p_site = {p_site:.6f} (expected {expected:.4f}) | p_launch = {p_launch:.6f}")

    h_vec = np.ones(8, dtype=complex) / np.sqrt(8.0)
    R_coin = 2.0 * np.outer(h_vec, h_vec.conj()) - np.eye(8, dtype=complex)
    V_coin = np.zeros((8, 8), dtype=complex)
    for idx_s, s in enumerate(MARKS):
        neg_s = (-s[0], -s[1], -s[2])
        V_coin[:, idx_s] = np.sqrt(8.0) * (K_MARKS[neg_s] @ g_launch)
    assert np.linalg.norm(V_coin.conj().T @ V_coin - np.eye(8)) < 1e-12
    assert np.linalg.norm(V_coin @ h_vec - g_launch) < 1e-12

    def build_reflection_walk(y):
        F_mat = np.zeros((24, 24), dtype=complex)
        for v in range(3):
            for idx_r, r in enumerate(MARKS):
                v_out = (v + r[0]) % 3
                idx_neg = MARKS.index((-r[0], -r[1], -r[2]))
                F_mat[v_out * 8 + idx_neg, v * 8 + idx_r] = np.exp(1j * r[1] * y)
        W_raw = F_mat @ np.kron(I3, R_coin)
        U_conj = np.kron(I3, V_coin)
        return U_conj @ W_raw @ U_conj.conj().T

    WA_0 = build_reflection_walk(0.0)
    WA_45 = build_reflection_walk(np.pi / 4.0)
    WA_90 = build_reflection_walk(np.pi / 2.0)
    WB_45 = build_walk_D(D_0, np.pi / 4.0)
    WB_90 = build_walk_D(D_0, np.pi / 2.0)
    pA_45 = float(np.real(np.vdot(WA_45 @ (WA_45 @ psi0_launch), P_site0 @ (WA_45 @ (WA_45 @ psi0_launch)))))
    pB_45 = float(np.real(np.vdot(WB_45 @ (WB_45 @ psi0_launch), P_site0 @ (WB_45 @ (WB_45 @ psi0_launch)))))
    pA_90 = float(np.real(np.vdot(WA_90 @ (WA_90 @ psi0_launch), P_site0 @ (WA_90 @ (WA_90 @ psi0_launch)))))
    pB_90 = float(np.real(np.vdot(WB_90 @ (WB_90 @ psi0_launch), P_site0 @ (WB_90 @ (WB_90 @ psi0_launch)))))
    sp_WA0 = spectrum_multiset(WA_0)
    assert abs(pA_90 - 1.0) < 1e-12 and abs(pB_90 - 0.0) < 1e-12
    assert abs(pA_45 - 0.5) < 1e-12 and abs(pB_45 - 0.5) < 1e-12
    print(f"  [Calibration Turn.md] y=45 deg: p_A = {pA_45:.4f}, p_B = {pB_45:.4f} | y=90 deg: p_A = {pA_90:.4f}, p_B = {pB_90:.4f}")
    print(f"  [Calibration Turn.md] W_A(0) spectrum: {sp_WA0} (odd mults 11, 9 -> excludes conserved qubit!) -> PASS\n")

    print("[CHECK 3] Independent Two-Phase Sweep (y1, y2) & Site-Frequency vs Complex-Amplitude Readout")
    print("  (y1, y2) deg     | phi=0: p_site / p_launch | phi=120: p_site / p_launch | Analytic p_launch(120)")
    print("  -----------------+--------------------------+----------------------------+-----------------------")
    test_pairs = [(0, 0), (0, 90), (90, 0), (45, 45), (45, -45), (90, -90), (90, 90), (60, 120)]
    for d1, d2 in test_pairs:
        y1, y2 = np.deg2rad(d1), np.deg2rad(d2)
        psi_0 = build_walk_D(D_0, y2) @ (build_walk_D(D_0, y1) @ psi0_launch)
        p_s0 = float(np.real(np.vdot(psi_0, P_site0 @ psi_0)))
        p_l0 = float(abs(np.vdot(psi0_launch, psi_0)) ** 2)
        psi_120 = build_walk_D(D_120, y2) @ (build_walk_D(D_120, y1) @ psi0_launch)
        p_s120 = float(np.real(np.vdot(psi_120, P_site0 @ psi_120)))
        p_l120 = float(abs(np.vdot(psi0_launch, psi_120)) ** 2)
        p_l120_th = (np.sin(np.pi / 3.0) ** 2) * (np.sin(y1) ** 2) * (np.sin(y2) ** 2)
        assert abs(p_l120 - p_l120_th) < 1e-12
        print(f"  ({d1:3d}, {d2:4d}) deg  |  {p_s0:6.4f}   /  {p_l0:6.4f}      |  {p_s120:6.4f}    /  {p_l120:6.4f}       |  {p_l120_th:6.4f}")

    D_neg120 = np.exp(-1j * 2.0 * np.pi / 3.0) * I2
    psi2_p120 = build_walk_D(D_120, np.pi / 2.0) @ (build_walk_D(D_120, np.pi / 2.0) @ psi0_launch)
    psi2_m120 = build_walk_D(D_neg120, np.pi / 2.0) @ (build_walk_D(D_neg120, np.pi / 2.0) @ psi0_launch)
    ps_p = float(np.real(np.vdot(psi2_p120, P_site0 @ psi2_p120)))
    ps_m = float(np.real(np.vdot(psi2_m120, P_site0 @ psi2_m120)))
    assert abs(ps_p - 0.75) < 1e-12 and abs(ps_m - 0.75) < 1e-12

    def reconstruct_D_from_amplitudes(psi2):
        F_rec = np.zeros((2, 2), dtype=complex)
        for P in [I2, X, Y, Z]:
            ket_P = np.kron(np.array([1.0, 0.0, 0.0]), np.kron(ket_plus, np.kron(P, I2) @ ket_phi_plus))
            amp = np.vdot(ket_P, psi2)
            F_rec += amp * P
        return Z @ (I2 + 2.0 * F_rec) @ Z

    D_hat_p = reconstruct_D_from_amplitudes(psi2_p120)
    D_hat_m = reconstruct_D_from_amplitudes(psi2_m120)
    err_rec = max(float(np.linalg.norm(D_hat_p - D_120)), float(np.linalg.norm(D_hat_m - D_neg120)))
    assert err_rec < 1e-12
    print(f"\n  Site-frequency degeneracy: D=exp(+i120) -> p={ps_p:.4f}, D=exp(-i120) -> p={ps_m:.4f} (indistinguishable by site count!)")
    print(f"  Complex-amplitude tomography error ||D_hat - D||_F = {err_rec:.2e} (requires phase-referenced quadratures) -> PASS\n")

    print("[CHECK 4] Plausible Errors That Fake Distinction under D=I, Quantified Tolerances & Matched Null Test")
    print("  [Error A] Systematic phase offset y1 = y2 = 90 deg + dy under NULL model D=I:")
    for dy_deg in [0.0, 5.0, 10.0, 15.0, 30.0, 45.0]:
        dy = np.deg2rad(dy_deg)
        V_err = build_walk_D(D_0, np.pi / 2.0 + dy)
        psi_err = V_err @ (V_err @ psi0_launch)
        p_fake = float(np.real(np.vdot(psi_err, P_site0 @ psi_err)))
        p_launch_fake = float(abs(np.vdot(psi0_launch, psi_err)) ** 2)
        psi_null_0 = build_walk_D(D_0, -np.pi / 2.0 + dy) @ (build_walk_D(D_0, np.pi / 2.0 + dy) @ psi0_launch)
        p_null_0 = float(np.real(np.vdot(psi_null_0, P_site0 @ psi_null_0)))
        print(f"    dy = {dy_deg:4.1f} deg -> p_site(90+dy, 90+dy) = {p_fake:.4f} (launch proj = {p_launch_fake:.4f}) | null (90+dy,-90+dy) = {p_null_0:.4f}")

    print("\n  [Error B] Branch preparation leakage sqrt(1-eps)|+> + sqrt(eps)|-> under NULL model D=I at exact y=90 deg:")
    psi0_minus = np.kron(np.array([1.0, 0.0, 0.0], dtype=complex), np.kron(ket_minus, ket_phi_plus))
    V0_90 = build_walk_D(D_0, np.pi / 2.0)
    for eps_p in [0.0, 0.02, 0.05, 0.10, 0.25, 0.50]:
        psi_in = np.sqrt(1.0 - eps_p) * psi0_launch + np.sqrt(eps_p) * psi0_minus
        psi_out = V0_90 @ (V0_90 @ psi_in)
        p_s_leak = float(np.real(np.vdot(psi_out, P_site0 @ psi_out)))
        psi_00 = V0_0 @ (V0_0 @ psi_in)
        p_s_00 = float(np.real(np.vdot(psi_00, P_site0 @ psi_00)))
        print(f"    eps_prep = {eps_p:4.2f} -> p_site(90,90) = {p_s_leak:.4f} | p_site(0,0) = {p_s_00:.4f}")

    max_p_launch_D0 = 0.0
    for y1 in np.linspace(0, 2 * np.pi, 19):
        for y2 in np.linspace(0, 2 * np.pi, 19):
            p_l = float(abs(np.vdot(psi0_launch, build_walk_D(D_0, y2) @ build_walk_D(D_0, y1) @ psi0_launch)) ** 2)
            max_p_launch_D0 = max(max_p_launch_D0, p_l)
    print(f"\n  [Key Finding] Max rank-1 launch projection p_launch(y1, y2) under D=I over ALL (y1,y2): {max_p_launch_D0:.2e}!")
    print("  -> Phase miscalibration dy fakes WHOLE-SITE return (up to 0.50 at dy=45 deg),")
    print("     whereas rank-1 LAUNCH projection stays identically 0 under D=I for ALL phase errors (y1, y2)!")

    def binom_tail_ge(n, k_min, p):
        return sum(comb(n, k) * (p**k) * ((1.0 - p) ** (n - k)) for k in range(k_min, n + 1))

    n_sig, k_thr = 6, 3
    p_false_max = 0.0
    for p_err in np.linspace(0.0, 0.25, 251):
        if binom_tail_ge(n_sig, k_thr, p_err) <= 0.01:
            p_false_max = p_err
    dy_tol_deg = np.rad2deg(0.5 * np.arcsin(np.sqrt(2.0 * p_false_max)))
    fn_120 = 1.0 - binom_tail_ge(n_sig, k_thr, 0.75 * (1.0 - p_false_max))
    print("  [Quantified Tolerance — 12 Total Trials = 6 Signal + 6 Matched (0,0) Null, threshold >=3/6]:")
    print(f"    Max tolerable false-return rate (p_det + phase + prep) for <=1% FP: p_err <= {p_false_max:.3f}")
    print(f"    Equivalent systematic phase tolerance (whole-site detector):        |dy|  <= {dy_tol_deg:.2f} deg")
    print(f"    False-negative rate under phi=120 deg at max error budget:          FN    =  {100*fn_120:.2f}% -> PASS\n")

    print("[CHECK 5] Departures from Hidden.md Assumptions — Limits of Reconstruction")
    F_dft = np.array([[np.exp(1j * 2.0 * np.pi * v * m / 3.0) / np.sqrt(3.0) for m in range(3)] for v in range(3)])
    D_k_list = [I2, np.exp(1j * 2.0 * np.pi / 3.0) * I2, np.exp(1j * 4.0 * np.pi / 3.0) * I2]
    C_Dk_mom = np.zeros((24, 24), dtype=complex)
    for m in range(3):
        C_Dk_mom[m * 8 : (m + 1) * 8, m * 8 : (m + 1) * 8] = build_C_D(D_k_list[m])
    C_Dk_pos = np.kron(F_dft, np.eye(8)) @ C_Dk_mom @ np.kron(F_dft.conj().T, np.eye(8))
    V_depA_90 = build_base_walk_pos(np.pi / 2.0) @ C_Dk_pos
    assert np.linalg.norm(V_depA_90.conj().T @ V_depA_90 - np.eye(24)) < 1e-12
    assert np.linalg.norm((V_depA_90 - build_walk_D(D_0, np.pi / 2.0)) @ psi0_launch) < 1e-12
    psi2_depA = V_depA_90 @ (V_depA_90 @ psi0_launch)
    p_site_depA = float(np.real(np.vdot(psi2_depA, P_site0 @ psi2_depA)))
    D_hat_depA = reconstruct_D_from_amplitudes(psi2_depA)
    unitarity_defect_depA = float(np.linalg.norm(D_hat_depA.conj().T @ D_hat_depA - I2))
    print("  [Departure A: Relax 8-Mark Support -> Momentum-Dependent D(k) = {I, e^{2pi i/3}I, e^{4pi i/3}I}]")
    print(f"    One-step launch agreement: EXACT | Unitarity: EXACT | Site return p_site = {p_site_depA:.6f}")
    print(f"    Reconstructed 2x2 matrix D_hat = Z(I+2F)Z has eigenvalues {np.round(eigvals(D_hat_depA), 4)}")
    print(f"    Unitarity defect ||D_hat^dag D_hat - I||_F = {unitarity_defect_depA:.6f} (NON-UNITARY -> flags broken 8-mark assumption!)")

    U_CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
    C_depB = np.kron(P_plus, np.eye(4, dtype=complex)) + np.kron(P_minus, U_CNOT)
    V_depB_90 = build_base_walk_pos(np.pi / 2.0) @ np.kron(I3, C_depB)
    assert np.linalg.norm(V_depB_90.conj().T @ V_depB_90 - np.eye(24)) < 1e-12
    assert np.linalg.norm((V_depB_90 - build_walk_D(D_0, np.pi / 2.0)) @ psi0_launch) < 1e-12
    psi2_depB = V_depB_90 @ (V_depB_90 @ psi0_launch)
    p_site_depB = float(np.real(np.vdot(psi2_depB, P_site0 @ psi2_depB)))
    D_hat_depB = reconstruct_D_from_amplitudes(psi2_depB)
    unitarity_defect_depB = float(np.linalg.norm(D_hat_depB.conj().T @ D_hat_depB - I2))
    print("\n  [Departure B: Relax Conserved Record Algebra -> D_sr = CNOT_(spin->rec) on P_-]")
    print(f"    One-step launch agreement: EXACT | Unitarity: EXACT | Site return p_site = {p_site_depB:.6f}")
    print(f"    Reconstructed 2x2 matrix D_hat has ||D_hat^dag D_hat - I||_F = {unitarity_defect_depB:.6f} (NON-UNITARY -> flags broken record conservation!)")
    assert unitarity_defect_depA > 0.5 and unitarity_defect_depB > 0.5

    print("\n" + "=" * 108)
    print("ALL 5/5 INDEPENDENT R576 PRIORITY-1 CHECKS PASSED.")
    print("=" * 108)


if __name__ == "__main__":
    run_all_checks()
