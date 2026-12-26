import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Threshold
noncomputable section
open Real

-- Positive null coordinates for the observer (a,b) and momentum (u,w).
def reading (a b u w : ℝ) := (a*w + b*u)/2
def edge (m a b : ℝ) := m * √(a*b)

variable {a b u w m M : ℝ}

theorem edge_sq (m : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    edge m a b ^ 2 = m ^ 2 * (a*b) := by
  rw [edge, mul_pow, Real.sq_sqrt (mul_nonneg ha hb)]

theorem excess (m u w : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    reading a b u w ^ 2 - edge m a b ^ 2 =
      (a*w-b*u)^2 / 4 + a*b*(u*w-m^2) := by
  rw [edge_sq m ha hb, reading]
  ring

theorem lower_bound (ha : 0 < a) (hb : 0 < b) (hu : 0 ≤ u) (hw : 0 ≤ w)
    (hm : 0 ≤ m) (hs : m^2 ≤ u*w) : edge m a b ≤ reading a b u w := by
  have he : 0 ≤ edge m a b := by unfold edge; positivity
  have hr : 0 ≤ reading a b u w := by unfold reading; positivity
  apply (sq_le_sq₀ he hr).mp
  apply sub_nonneg.mp
  rw [excess m u w ha.le hb.le]
  exact add_nonneg (by positivity) (mul_nonneg (mul_pos ha hb).le (sub_nonneg.mpr hs))

theorem equality_iff (ha : 0 < a) (hb : 0 < b) (hu : 0 ≤ u) (hw : 0 ≤ w)
    (hm : 0 ≤ m) (hs : m^2 ≤ u*w) :
    reading a b u w = edge m a b ↔ u*w = m^2 ∧ a*w = b*u := by
  have he : 0 ≤ edge m a b := by unfold edge; positivity
  have hr : 0 ≤ reading a b u w := by unfold reading; positivity
  rw [← sq_eq_sq₀ hr he, ← sub_eq_zero, excess m u w ha.le hb.le]
  constructor
  · intro h
    have hq := sq_nonneg (a*w-b*u)
    have hp := mul_nonneg (mul_pos ha hb).le (sub_nonneg.mpr hs)
    have h1 : a*b*(u*w-m^2) = 0 := by linarith
    have h2 : (a*w-b*u)^2 = 0 := by linarith
    exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_left (mul_pos ha hb).ne'),
      sub_eq_zero.mp (sq_eq_zero_iff.mp h2)⟩
  · rintro ⟨h1, h2⟩
    rw [h1, h2]
    ring

theorem minimizing_vector (ha : 0 < a) (hb : 0 < b) (hm : 0 ≤ m) :
    let u := m*a / √(a*b)
    let w := m*b / √(a*b)
    0 ≤ u ∧ 0 ≤ w ∧ u*w = m^2 ∧ reading a b u w = edge m a b := by
  have hr : 0 < √(a*b) := by positivity
  have h : m*a / √(a*b) * (m*b / √(a*b)) = m^2 := by
    rw [div_mul_div_comm, ← sq, Real.sq_sqrt (mul_pos ha hb).le]
    field_simp
  refine ⟨by positivity, by positivity, h, ?_⟩
  apply (equality_iff ha hb (by positivity) (by positivity) hm h.ge).mpr
  exact ⟨h, by ring⟩

theorem polarization (m : ℝ) {c d : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) :
    edge m (a+c) (b+d)^2 - edge m a b ^ 2 - edge m c d ^ 2 =
      2*m^2*reading a b c d := by
  rw [edge_sq m (add_nonneg ha hc) (add_nonneg hb hd), edge_sq m ha hb,
    edge_sq m hc hd, reading]
  ring

-- The pair (u,w), (w,u) has total null coordinates (M,M).
theorem opposite_pair (hm : 0 ≤ m) (hM : 2*m ≤ M) :
    ∃ u w : ℝ, 0 ≤ u ∧ 0 ≤ w ∧ u*w = m^2 ∧ w*u = m^2 ∧ u+w = M ∧ w+u = M := by
  have h0 : 0 ≤ M := by linarith
  have hd : 0 ≤ M^2 - 4*m^2 := by nlinarith
  let r := √(M^2-4*m^2)
  have hp : 0 ≤ r := Real.sqrt_nonneg _
  have hr : r^2 = M^2-4*m^2 := Real.sq_sqrt hd
  have hl : r ≤ M := (sq_le_sq₀ hp h0).mp (by nlinarith)
  refine ⟨(M+r)/2, (M-r)/2, by positivity, by linarith, ?_, ?_, ?_, ?_⟩ <;> nlinarith

end
end Threshold

#print axioms Threshold.edge_sq
#print axioms Threshold.excess
#print axioms Threshold.lower_bound
#print axioms Threshold.equality_iff
#print axioms Threshold.minimizing_vector
#print axioms Threshold.polarization
#print axioms Threshold.opposite_pair
