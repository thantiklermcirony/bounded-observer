import Mathlib

/-!
# Gap-two obstruction to independent canonical time sampling

The observation site is 2 and the perturbed momentum site is 4, up to
translation. The continuum-time variational ODE and the Taylor remainder
bound are matching hypotheses, not deduced from a microscopic Hamiltonian.
-/
noncomputable section
namespace TiltSampling

variable {n : ℕ} [NeZero n]

def lap (u : ZMod n → ℝ) (i : ZMod n) : ℝ :=
  u (i+1) - 2 * u i + u (i-1)

def impulse (n : ℕ) [NeZero n] (j : ZMod n) : ℝ :=
  if j.val = 4 then 1 else 0

theorem impulse_values (hn : 4 < n) :
    impulse n 0 = 0 ∧ impulse n 1 = 0 ∧ impulse n 2 = 0 ∧
    impulse n 3 = 0 ∧ impulse n 4 = 1 := by
  have h (i : ℕ) (hi : i ≤ 4) :
      impulse n i = if i = 4 then 1 else 0 := by
    simp only [impulse, ZMod.val_natCast_of_lt (hi.trans_lt hn)]
  exact ⟨by simpa using h 0 (by decide), by simpa using h 1 (by decide),
    by simpa using h 2 (by decide), by simpa using h 3 (by decide),
    by simpa using h 4 (by decide)⟩

theorem gap_two (hn : 4 < n) :
    impulse n 2 = 0 ∧ lap (impulse n) 2 = 0 ∧ lap (lap (impulse n)) 2 = 1 := by
  obtain ⟨h0,h1,h2,h3,h4⟩ := impulse_values hn
  norm_num [lap, h0, h1, h2, h3, h4, show (2 : ZMod n) - 1 = 1 by ring,
    show (3 : ZMod n) - 1 = 2 by ring, show (2 : ZMod n) + 1 = 3 by ring,
    show (3 : ZMod n) + 1 = 4 by ring, show (1 : ZMod n) + 1 = 2 by ring]

def speedSq (g K q : ℝ) := 2*K*q / (g + 2*K*q)
def coeff (g K q h : ℝ) := (2*K/h) * (speedSq g K q / h^2)^2 / 120

/-- Taylor terms through degree five of the signed unequal-time bracket.
The sign corresponds to {φ_2(t), φ_4(0)}. -/
def jet5 (n : ℕ) [NeZero n] (g K q h t : ℝ) :=
  -(2*K/h) * (t * impulse n 2
    + (speedSq g K q / h^2) * (t^3 / 6) * lap (impulse n) 2
    + (speedSq g K q / h^2)^2 * (t^5 / 120) * lap (lap (impulse n)) 2)

theorem leading (hn : 4 < n) (g K q h t : ℝ) :
    jet5 n g K q h t = -coeff g K q h * t^5 := by
  obtain ⟨h0,h1,h2⟩ := gap_two hn
  rw [jet5, h0, h1, h2, coeff]
  ring

variable {g K q h B t : ℝ}

theorem coeff_pos (hg : 0 < g) (hk : 0 < K) (hq : 0 < q) (hh : 0 < h) :
    0 < coeff g K q h := by
  unfold coeff speedSq
  positivity

theorem signed_nonzero (hn : 4 < n) (kernel : ℝ → ℝ)
    (ht : 0 < t) (small : B*t^2 < coeff g K q h)
    (remainder : |kernel t - jet5 n g K q h t| ≤ B*t^7) :
    kernel t < 0 := by
  rw [leading hn] at remainder
  have s : B*t^7 < coeff g K q h*t^5 := by
    convert mul_lt_mul_of_pos_right small (pow_pos ht 5) using 1
    ring
  linarith only [(abs_le.mp remainder).2, s]

/-- An O(t^7) remainder precludes exact commutation on any right
neighborhood of zero, however small the allowed tilts. -/
theorem no_local_commutation (hn : 4 < n) (hg : 0 < g) (hk : 0 < K)
    (hq : 0 < q) (hh : 0 < h) (kernel : ℝ → ℝ)
    {r : ℝ} (hr : 0 < r) (hB : 0 ≤ B)
    (rem : ∀ x ∈ Set.Ioo 0 r, |kernel x - jet5 n g K q h x| ≤ B*x^7) :
    ∀ ε : ℝ, 0 < ε → ∃ x ∈ Set.Ioo 0 ε, kernel x < 0 := by
  intro ε hε
  have hc := coeff_pos hg hk hq hh
  let d := Real.sqrt (coeff g K q h / (B+1))
  have hd : 0 < d := Real.sqrt_pos.mpr (by positivity)
  obtain ⟨x, hx, bound⟩ := exists_between (lt_min hr (lt_min hε hd))
  obtain ⟨xr, xe, xd⟩ := (lt_min_iff.mp bound).imp_right lt_min_iff.mp
  have sq : x^2 < coeff g K q h / (B+1) := by
    rw [← Real.sq_sqrt (show 0 ≤ coeff g K q h / (B+1) by positivity)]
    exact pow_lt_pow_left₀ xd hx.le (by decide)
  have small : B*x^2 < coeff g K q h := by
    nlinarith only [(lt_div_iff₀ (show 0 < B+1 by positivity)).mp sq, sq_nonneg x]
  exact ⟨x, ⟨hx, xe⟩, signed_nonzero hn kernel hx small (rem x ⟨hx, xr⟩)⟩

#print axioms impulse_values
#print axioms gap_two
#print axioms leading
#print axioms coeff_pos
#print axioms signed_nonzero
#print axioms no_local_commutation
end TiltSampling
