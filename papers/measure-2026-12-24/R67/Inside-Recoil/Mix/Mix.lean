import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

namespace Matched

theorem kinetic (F b t u : ℝ) (hf : 0 < F) :
    t^2 + 2*b*t*u + F*u^2 =
    (1-b^2/F)*t^2 + F*(u+b*t/F)^2 := by
  field_simp
  ring

theorem stress (F b k t u r v : ℝ) (hf : 0 < F) (hs : b^2=k) :
    t*r + b*(t*v+u*r) + F*u*v =
    (1-k/F)*t*r + F*(u+b*t/F)*(v+b*r/F) := by
  rw [← hs]
  field_simp
  ring

theorem clock_cost (F b : ℝ) (h : b^2 < F) :
    0 < 1-b^2/F ∧ 1-b^2/F ≤ 1 := by
  have hp : 0 < F := lt_of_le_of_lt (sq_nonneg _) h
  exact ⟨sub_pos.mpr ((div_lt_iff₀ hp).mpr (by simpa using h)),
    sub_le_self _ (div_nonneg (sq_nonneg _) hp.le)⟩

theorem momentum (F b t u s Q : ℝ) (hf : 0 < F)
    (hs : s=t+b*u) (hq : Q=b*t+F*u) :
    s-b*Q/F=(1-b^2/F)*t := by
  rw [hs,hq]
  field_simp
  ring

theorem constraint (p Q R D F t : ℝ) (hd : 0 < D)
    (shell : t^2=D*(p^2/6-Q^2/F-R^2)) :
    -p^2/12 + (t^2/D+Q^2/F+R^2)/2=0 := by
  rw [shell,mul_div_cancel_left₀ _ hd.ne']
  ring

theorem equal_background (A B Q G s : ℝ) :
    (G-Q*A+s)-(G-Q*B+s)= -Q*(A-B) := by ring

theorem sign_power (u r : ℝ) (hu : u^2 = 1) :
    (u*r)^2 = r^2 := by rw [mul_pow,hu,one_mul]

theorem moment_error (W x y z : ℝ) (h : -W ≤ x ∧ x ≤ W)
    (h' : -W ≤ y ∧ y ≤ W) (hz : z=x-y) : -2*W ≤ z ∧ z ≤ 2*W := by
  constructor <;> linarith

theorem chord (l x : ℝ) (hx : l ≤ x) (hu : x ≤ 1) :
    x^2 ≤ (1+l)*x-l := by nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hu)]

theorem price (l d m v : ℝ) (hl : l ≤ 1) (hn : -1 ≤ l) (hd : 0 ≤ d)
    (hm : m ≤ d) (hv : 1-d ≤ 2*v) (h : v ≤ (1+l)*m-l) :
    1+2*l ≤ 5*d := by
  nlinarith [mul_le_mul_of_nonneg_left hm (show 0 ≤ 1+l by linarith),
    mul_le_mul_of_nonneg_right hl hd]

theorem error {x : ℝ} (small : x^2 ≤ 1) :
    1-((1+2*Real.cos x)/3)^2 ≤ 2*x^2/3 := by
  have lo := Real.one_sub_sq_div_two_le_cos (x := x)
  have u : 0 ≤ 1-x^2/3 := by linarith
  have v : 1-x^2/3 ≤ (1+2*Real.cos x)/3 := by linarith
  nlinarith [pow_le_pow_left₀ u v 2, sq_nonneg (x^2)]

open Finset in
theorem finite_price {ι : Type*} (I : Finset ι) (p x : ι → ℝ) (l d : ℝ)
    (hl : l ≤ 1) (hn : -1 ≤ l) (hd : 0 ≤ d)
    (prob : ∀ i ∈ I, 0 ≤ p i) (total : ∑ i ∈ I, p i = 1)
    (box : ∀ i ∈ I, l ≤ x i ∧ x i ≤ 1)
    (h1 : (∑ i ∈ I, p i*x i) ≤ d)
    (h2 : -d ≤ ∑ i ∈ I, p i*(2*(x i)^2-1)) :
    1+2*l ≤ 5*d := by
  apply price l d (∑ i ∈ I, p i*x i) (∑ i ∈ I, p i*(x i)^2) hl hn hd h1
  · have id : (∑ i ∈ I, p i*(2*(x i)^2-1)) =
        2*(∑ i ∈ I, p i*(x i)^2) - ∑ i ∈ I, p i := by
      rw [mul_sum, ← sum_sub_distrib]
      apply sum_congr rfl
      intro i _
      ring
    rw [id,total] at h2
    linarith
  · calc
      _ ≤ ∑ i ∈ I, p i*((1+l)*x i-l) := by
        apply sum_le_sum
        intro i hi
        exact mul_le_mul_of_nonneg_left (chord l _ (box i hi).1 (box i hi).2) (prob i hi)
      _ = (1+l)*(∑ i ∈ I, p i*x i)-l*(∑ i ∈ I, p i) := by
        rw [mul_sum,mul_sum,← sum_sub_distrib]
        apply sum_congr rfl
        intro i _
        ring
      _ = _ := by rw [total,mul_one]

theorem matched_phase (A Q h : ℝ) (hc : 6*A*Q*h^3=Real.pi) :
    1+2*Real.cos (4*A*Q*h^3)=0 := by
  rw [show 4*A*Q*h^3=Real.pi-Real.pi/3 by linarith,
      Real.cos_pi_sub,Real.cos_pi_div_three]
  norm_num

end Matched
#print axioms Matched.kinetic
#print axioms Matched.stress
#print axioms Matched.clock_cost
#print axioms Matched.momentum
#print axioms Matched.constraint
#print axioms Matched.equal_background
#print axioms Matched.sign_power
#print axioms Matched.moment_error
#print axioms Matched.chord
#print axioms Matched.price
#print axioms Matched.error
#print axioms Matched.finite_price
#print axioms Matched.matched_phase
