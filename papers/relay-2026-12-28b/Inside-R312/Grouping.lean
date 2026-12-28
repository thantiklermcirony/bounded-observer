import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Grouping312

/-- Eliminate the two primitive exponents in favour of the inferred
coefficient and the deviation from the required ratio. -/
theorem factor (r s β D e : ℝ) (hb : β = -(r+1))
    (hd : D = r*(s-r)/2) (he : e = s+r+2) :
    D = -(1+β)*(β+e/2) := by
  rw [hb, hd, he]
  ring

/-- On the exact ratio line, precisely two coefficients give zero defect. -/
theorem exact_ratio (r s β D e : ℝ) (hb : β = -(r+1))
    (hd : D = r*(s-r)/2) (he : e = s+r+2) (hz : e = 0) :
    D = 0 ↔ β = 0 ∨ β = -1 := by
  rw [factor r s β D e hb hd he, hz, zero_div, add_zero, mul_eq_zero, neg_eq_zero]
  constructor
  · rintro (h | h)
    · exact Or.inr (by linarith)
    · exact Or.inl h
  · rintro (h | h)
    · exact Or.inr h
    · exact Or.inl (by linarith)

/-- The full quadratic constraint implies a simpler linear error budget.
Nonnegativity of both tolerances follows from the absolute error bounds. -/
theorem tolerance (r s β D e δ η : ℝ) (hb : β = -(r+1))
    (hd : D = r*(s-r)/2) (he : e = s+r+2) (hp : 0 ≤ β)
    (hD : |D| ≤ δ) (hE : |e| ≤ η) :
    (β+1)*(β-η/2) ≤ δ ∧ β ≤ δ+η/2 := by
  have h := factor r s β D e hb hd he
  have t := mul_le_mul_of_nonneg_left (abs_le.mp hE).1 (show 0 ≤ 1+β by linarith)
  have q : (β+1)*(β-η/2) ≤ δ := by
    linarith only [t, (abs_le.mp hD).1, h]
  refine ⟨q, ?_⟩
  rcases le_total (β-η/2) 0 with h₀ | h₀
  · linarith only [h₀, (abs_nonneg D).trans hD]
  · linarith only [q, mul_nonneg hp h₀]

/- Four leaves have primitive weights a, b, u, u. A normalized root split
with sibling weights p and q precedes the normalized split at a child.
For the first tree, equal group weights may both be written as one.
For the second tree we retain the two arbitrary positive group weights. -/

noncomputable def leaf (p q a b : ℝ) : ℝ := (p/(p+q)) * (a/(a+b))

theorem leaf_positive (p q a b : ℝ) (hp : 0 < p) (hq : 0 < q)
    (ha : 0 < a) (hb : 0 < b) : 0 < leaf p q a b := by
  unfold leaf
  positivity

theorem normalized (p q a b c d : ℝ) (hp : 0 < p) (hq : 0 < q)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    leaf p q a b + leaf p q b a + leaf q p c d + leaf q p d c = 1 := by
  unfold leaf
  rw [add_comm b a, add_comm d c, add_comm q p]
  field_simp
  ring

/-- Cells one and three are in separate groups in the first tree and in
the same group in the second. Their cross ratio eliminates the root split. -/
theorem cross_ratio (a b u p q : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hu : 0 < u) (hp : 0 < p) (hq : 0 < q) :
    (leaf 1 1 a b / leaf 1 1 u u) / (leaf p q a u / leaf p q u a) =
      2*u/(a+b) := by
  unfold leaf
  rw [add_comm u a]
  field_simp
  ring

theorem ratio_iff (a b u p q : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hu : 0 < u) (hp : 0 < p) (hq : 0 < q) :
    leaf 1 1 a b / leaf 1 1 u u = leaf p q a u / leaf p q u a ↔ 2*u = a+b := by
  have hpos := div_pos (leaf_positive p q a u hp hq ha hu)
    (leaf_positive p q u a hp hq hu ha)
  rw [← div_eq_one_iff_eq hpos.ne', cross_ratio a b u p q ha hb hu hp hq,
    div_eq_one_iff_eq (add_pos ha hb).ne']

/-- Equal responses at all four leaves require both the midpoint identity
and a compatible second root split. The two conditions also suffice. -/
theorem all_four_iff (a b u p q : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hu : 0 < u) (hp : 0 < p) (hq : 0 < q) :
    (leaf 1 1 a b = leaf p q a u ∧ leaf 1 1 b a = leaf q p b u ∧
      leaf 1 1 u u = leaf p q u a ∧ leaf 1 1 u u = leaf q p u b) ↔
      (2*u = a+b ∧ p*(b+u) = q*(a+u)) := by
  constructor
  · rintro ⟨h₁, _, h₃, _⟩
    have hm := (ratio_iff a b u p q ha hb hu hp hq).mp (by rw [h₁, h₃])
    refine ⟨hm, ?_⟩
    unfold leaf at h₁
    field_simp at h₁
    linarith only [h₁, congrArg (fun x : ℝ => p*x) hm]
  · rintro ⟨hm, hr⟩
    unfold leaf
    rw [add_comm b a, add_comm q p, add_comm u a, add_comm u b]
    refine ⟨?_, ?_, ?_, ?_⟩
    all_goals
      field_simp
      linarith only [hr, congrArg (fun x : ℝ => p*x) hm, congrArg (fun x : ℝ => q*x) hm]

#print axioms factor
#print axioms exact_ratio
#print axioms tolerance
#print axioms leaf_positive
#print axioms normalized
#print axioms cross_ratio
#print axioms ratio_iff
#print axioms all_four_iff

end Grouping312
