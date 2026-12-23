import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Pointwise split of a timelike energy and flux into four pairs of dust
streams. The smooth decomposition of the surplus into four squares is
an input, as are the gravitational constraint data. In an orthonormal
frame L is |J|² and x is the component J·e along a chosen unit vector.
-/
noncomputable section
namespace ReadReserve

def extra (R A t : ℝ) := t ^ 2 / (R + A)
def share (R A t : ℝ) := (A / 4 + extra R A t) / R
def drift (R A t : ℝ) := t * Real.sqrt ((2 * (A / 4) + extra R A t) / (R + A))

/-- A denotes the final rest amount R₁. -/
theorem shares_sum {R A : ℝ} (hR : 0 < R) (hA : 0 < A)
    (t : Fin 4 → ℝ) (ht : ∑ i, t i ^ 2 = R ^ 2 - A ^ 2) :
    ∑ i, share R A (t i) = 1 := by
  unfold share extra
  rw [← Finset.sum_div, Finset.sum_add_distrib, Finset.sum_const, ← Finset.sum_div, ht]
  simp only [Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    Nat.cast_ofNat]
  field_simp
  ring

theorem share_mass {R A : ℝ} (hR : 0 < R) (hA : 0 < A) (t : ℝ) :
    0 < share R A t ∧
    (share R A t * R) ^ 2 - drift R A t ^ 2 = (A / 4) ^ 2 := by
  have hu : 0 ≤ extra R A t := by unfold extra; positivity
  unfold share drift
  refine ⟨by positivity, ?_⟩
  rw [div_mul_cancel₀ _ hR.ne', mul_pow t, Real.sq_sqrt (by positivity)]
  unfold extra
  field_simp
  ring

/-- The auxiliary vector (v,e+kJ) is orthogonal to (D,J), has
spacelike unit norm and satisfies the temporal component bound. -/
theorem orthogonal {D R L x : ℝ} (hD : 0 < D) (hR : 0 < R)
    (hL : D ^ 2 - L = R ^ 2) (hx : x ^ 2 ≤ L) :
    let k := x / (R * (D + R))
    let v := x / R
    D * v = x + k * L ∧
    v ^ 2 + 1 = 1 + 2 * k * x + k ^ 2 * L ∧
    (R * v) ^ 2 < D ^ 2 := by
  dsimp
  have hl : L = D ^ 2 - R ^ 2 := by linarith
  rw [hl]
  refine ⟨?_, ?_, ?_⟩
  · field_simp
    ring
  · field_simp
    ring
  · rw [mul_div_cancel₀ _ hR.ne']
    nlinarith [sq_pos_of_pos hR]

/-- Use b = ±drift. The spatial flux is ((q+bk)J + b e)/2.
Its displayed norm is the Euclidean square in the orthonormal frame. -/
theorem stream {D R L x v k q b m : ℝ}
    (hD : 0 < D) (hq : 0 < q)
    (hL : D ^ 2 - L = R ^ 2)
    (ho : D * v = x + k * L)
    (hu : v ^ 2 + 1 = 1 + 2 * k * x + k ^ 2 * L)
    (hv : (R * v) ^ 2 < D ^ 2) (hb : (q * R) ^ 2 - b ^ 2 = m ^ 2) :
    0 < (q * D + b * v) / 2 ∧
    ((q * D + b * v) / 2) ^ 2 -
      ((q + b * k) ^ 2 * L + 2 * (q + b * k) * b * x + b ^ 2) / 4 = m ^ 2 / 4 := by
  constructor
  · have h₁ : b ^ 2 ≤ (q * R) ^ 2 := by linarith [sq_nonneg m]
    have h₂ : (b * v) ^ 2 < (q * D) ^ 2 := by
      calc
        (b * v) ^ 2 = b ^ 2 * v ^ 2 := mul_pow _ _ _
        _ ≤ (q * R) ^ 2 * v ^ 2 := mul_le_mul_of_nonneg_right h₁ (sq_nonneg v)
        _ = q ^ 2 * (R * v) ^ 2 := by ring
        _ < q ^ 2 * D ^ 2 := mul_lt_mul_of_pos_left hv (sq_pos_of_pos hq)
        _ = (q * D) ^ 2 := (mul_pow _ _ _).symm
    by_contra! h
    have h₃ : q * D ≤ -(b * v) := by linarith
    have h₄ := pow_le_pow_left₀ (mul_pos hq hD).le h₃ 2
    nlinarith
  · linear_combination (q ^ 2 / 4) * hL + (q * b / 2) * ho +
      (b ^ 2 / 4) * hu + (1 / 4) * hb

/-- Both stream signs have positive energy and the same normal rest
amount A/8 per stream. The expression on the right is its square. -/
theorem dust_split {D R L x A s : ℝ} (hD : 0 < D) (hR : 0 < R) (hA : 0 < A)
    (hL : D ^ 2 - L = R ^ 2) (hx : x ^ 2 ≤ L) (hs : s ^ 2 = 1) (t : ℝ) :
    let q := share R A t
    let b := s * drift R A t
    let k := x / (R * (D + R))
    let v := x / R
    0 < (q * D + b * v) / 2 ∧
    ((q * D + b * v) / 2) ^ 2 -
      ((q + b * k) ^ 2 * L + 2 * (q + b * k) * b * x + b ^ 2) / 4 = (A / 8) ^ 2 := by
  obtain ⟨ho, hu, hv⟩ := orthogonal hD hR hL hx
  obtain ⟨hq, hb⟩ := share_mass hR hA t
  have he : (share R A t * R) ^ 2 - (s * drift R A t) ^ 2 = (A / 4) ^ 2 := by
    rw [mul_pow s, hs, one_mul, hb]
  rw [show (A / 8) ^ 2 = (A / 4) ^ 2 / 4 by ring]
  exact stream hD hq hL ho hu hv he

/-- Pairwise reconstruction for any one time or spatial component. -/
theorem pair_total (q D b v : ℝ) :
    (q * D + b * v) / 2 + (q * D - b * v) / 2 = q * D := by ring

/-- Sum over all eight streams for a component Z of the residual pair.
V is the matching component of the auxiliary spacelike vector. -/
theorem reconstruct {R A : ℝ} (hR : 0 < R) (hA : 0 < A)
    (t : Fin 4 → ℝ) (ht : ∑ i, t i ^ 2 = R ^ 2 - A ^ 2) (Z V : ℝ) :
    ∑ i, ((share R A (t i) * Z + drift R A (t i) * V) / 2 +
          (share R A (t i) * Z - drift R A (t i) * V) / 2) = Z := by
  simp_rw [pair_total, ← Finset.sum_mul, shares_sum hR hA t ht, one_mul]

#print axioms shares_sum
#print axioms share_mass
#print axioms orthogonal
#print axioms stream
#print axioms dust_split
#print axioms pair_total
#print axioms reconstruct
end ReadReserve
