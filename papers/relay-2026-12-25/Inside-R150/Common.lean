import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Logic.Function.Iterate

namespace Common

/-- The fast and intermediate replies start at the same two local events. -/
theorem affineGap (F : ℝ → ℝ) (A c a b : ℝ)
    (law : ∀ t, F t = A*t+c) (n : ℕ) :
    F^[n] b - F^[n] a = A^n * (b-a) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', law, law, pow_succ]
    linear_combination A * ih

theorem fourth (A : ℝ) : (4*A-1)^3 ≤ 27*A^4 := by
  have p : 0 ≤ (A-1)^2*((27*A-5)^2+2) := by positivity
  linarith

theorem fifth (A : ℝ) (h : 1 ≤ A) : (5*A-2)^3 ≤ 27*A^5 := by
  have t : 0 ≤ A-1 := sub_nonneg.mpr h
  have p : 0 ≤ (A-1)^2*(45+145*(A-1)+135*(A-1)^2+27*(A-1)^3) := by positivity
  linarith

/-- Either orientation of relative motion is covered, including the tied case. -/
theorem bracket (A B r : ℝ) (hb : 0 ≤ B)
    (response : B = 1 + r*(A-1)) (lo : 4/3 ≤ r) (hi : r ≤ 5/3) :
    B^3 ≤ A^4 ∨ B^3 ≤ A^5 := by
  rcases le_total A 1 with ha|ha
  · left
    have t : 3*B ≤ 4*A-1 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr ha)]
    have u := pow_le_pow_left₀ (by positivity : 0 ≤ 3*B) t 3
    linarith [fourth A]
  · right
    have t : 3*B ≤ 5*A-2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr ha)]
    have u := pow_le_pow_left₀ (by positivity : 0 ≤ 3*B) t 3
    linarith [fifth A ha]

/-- A finite witness only needs gap laws at the three compared return pairs. -/
theorem incompatible (A B r d f₀ f₁ p₀ p₁ q₀ q₁ : ℝ)
    (hd : 0 < d) (hb : 0 ≤ B) (response : B = 1 + r*(A-1))
    (lo : 4/3 ≤ r) (hi : r ≤ 5/3)
    (fast4 : f₁-f₀ = A^4*d) (fast5 : p₁-p₀ = A^5*d)
    (middle3 : q₁-q₀ = B^3*d)
    (start4 : q₀ < f₀) (end4 : f₁ < q₁)
    (start5 : q₀ < p₀) (end5 : p₁ < q₁) : False := by
  rcases bracket A B r hb response lo hi with h|h
  · linarith [mul_le_mul_of_nonneg_right h hd.le]
  · linarith [mul_le_mul_of_nonneg_right h hd.le]

/-- No auxiliary equal-duration operation and no sign test for recession. -/
theorem commonLaunch (F G : ℝ → ℝ) (A B c e r a b : ℝ)
    (fast : ∀ t, F t = A*t+c) (middle : ∀ t, G t = B*t+e)
    (order : a < b) (hb : 0 ≤ B) (response : B = 1 + r*(A-1))
    (lo : 4/3 ≤ r) (hi : r ≤ 5/3)
    (start4 : G^[3] a < F^[4] a) (end4 : F^[4] b < G^[3] b)
    (start5 : G^[3] a < F^[5] a) (end5 : F^[5] b < G^[3] b) : False :=
  incompatible A B r (b-a) _ _ _ _ _ _ (sub_pos.mpr order) hb response lo hi
    (affineGap F A c a b fast 4) (affineGap F A c a b fast 5)
    (affineGap G B e a b middle 3) start4 end4 start5 end5

/-- The intermediate launch interval can itself lie inside the fast one.
    No measured equalities between launch events and no sign of motion. -/
theorem strictLaunch (F G : ℝ → ℝ) (A B c e r a b u v : ℝ)
    (fast : ∀ t, F t = A*t+c) (middle : ∀ t, G t = B*t+e)
    (left : a < u) (ordered : u < v) (right : v < b)
    (hb : 0 ≤ B) (response : B = 1 + r*(A-1))
    (lo : 4/3 ≤ r) (hi : r ≤ 5/3)
    (start4 : G^[3] u < F^[4] a) (end4 : F^[4] b < G^[3] v)
    (start5 : G^[3] u < F^[5] a) (end5 : F^[5] b < G^[3] v) : False := by
  have hd : 0 < b-a := by linarith
  have mid := affineGap G B e u v middle 3
  have hle := mul_le_mul_of_nonneg_left (show v-u ≤ b-a by linarith)
    (show 0 ≤ B^3 by positivity)
  rcases bracket A B r hb response lo hi with h|h
  · linarith [affineGap F A c a b fast 4, mul_le_mul_of_nonneg_right h hd.le]
  · linarith [affineGap F A c a b fast 5, mul_le_mul_of_nonneg_right h hd.le]

/-- A later start and earlier finish forces a shorter duration. -/
theorem handicap (a b x y : ℝ) (late : b < a) (early : a+x < b+y) : x < y := by
  linarith

/-- Convert both strict duration comparisons into the local bracket. -/
theorem races (x₄ y₄ x₅ y₅ c f r : ℝ) (pos : 0 < f) (defn : c=r*f)
    (four : x₄-y₄=3*c-4*f) (five : x₅-y₅=3*c-5*f)
    (shorter : y₄<x₄) (longer : x₅<y₅) : 4/3<r ∧ r<5/3 := by
  constructor
  · by_contra! h
    nlinarith [mul_le_mul_of_nonneg_right h pos.le]
  · by_contra! h
    nlinarith [mul_le_mul_of_nonneg_right h pos.le]

end Common
#print axioms Common.affineGap
#print axioms Common.fourth
#print axioms Common.fifth
#print axioms Common.bracket
#print axioms Common.incompatible
#print axioms Common.commonLaunch
#print axioms Common.strictLaunch
#print axioms Common.handicap
#print axioms Common.races
