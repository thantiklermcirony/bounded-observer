import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Trine315
noncomputable section

/-- Scalar support of three balanced readings. The endpoint is attained
for example at (1, -1, 0). -/
theorem balanced (a b c : ℝ) (hz : a+b+c = 0)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) (hc : |c| ≤ 1) :
    |a| + |b| + |c| ≤ 2 := by
  have cases_abs (t : ℝ) : |t| = t ∨ |t| = -t := by
    rcases le_total 0 t with h | h
    · exact Or.inl (abs_of_nonneg h)
    · exact Or.inr (abs_of_nonpos h)
  obtain ⟨ha₁, ha₂⟩ := abs_le.mp ha
  obtain ⟨hb₁, hb₂⟩ := abs_le.mp hb
  obtain ⟨hc₁, hc₂⟩ := abs_le.mp hc
  rcases cases_abs a with h₁ | h₁ <;>
    rcases cases_abs b with h₂ | h₂ <;>
    rcases cases_abs c with h₃ | h₃ <;> linarith

theorem score (a b c : ℝ) (hz : a+b+c = 0)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) (hc : |c| ≤ 1) :
    1/2 + (|a| + |b| + |c|)/6 ≤ 5/6 := by
  linarith only [balanced a b c hz ha hb hc]

/-- A real two-direction quadratic bound supplies both diagonal caps and
the determinant test. This includes the singular case x = 4. -/
theorem projected (x y z : ℝ)
    (h : ∀ s t : ℝ, x*s^2 + 2*z*s*t + y*t^2 ≤ 4*(s^2+t^2)) :
    x ≤ 4 ∧ y ≤ 4 ∧ z^2 ≤ (4-x)*(4-y) := by
  have hx : x ≤ 4 := by linarith only [h 1 0]
  have hy : y ≤ 4 := by linarith only [h 0 1]
  refine ⟨hx, hy, ?_⟩
  rcases hx.eq_or_lt with he | hl
  · rw [he, sub_self, zero_mul]
    have hh := h (5-y) z
    rw [he] at hh
    linarith only [hh, mul_nonneg (sub_nonneg.mpr hy) (sq_nonneg z)]
  · apply le_of_mul_le_mul_left _ (sub_pos.mpr hl)
    linarith only [h z (4-x)]

/-- The larger eigenvalue of the real two-by-two Gram matrix is at
most four exactly when the remaining determinant is nonnegative,
given the two diagonal caps. -/
theorem trace_cap_iff (x y z : ℝ) (hx : x ≤ 4) (hy : y ≤ 4) :
    (x+y+Real.sqrt ((x-y)^2+4*z^2))/2 ≤ 4 ↔ z^2 ≤ (4-x)*(4-y) := by
  have h : 0 ≤ 8-(x+y) := by linarith
  have hc : (x+y+Real.sqrt ((x-y)^2+4*z^2))/2 ≤ 4 ↔
      Real.sqrt ((x-y)^2+4*z^2) ≤ 8-(x+y) := by
    constructor <;> intro he <;> linarith
  rw [hc, Real.sqrt_le_left h]
  constructor <;> intro he <;> linarith

theorem trace_cap (x y z : ℝ) (hx : x ≤ 4) (hy : y ≤ 4)
    (hz : z^2 ≤ (4-x)*(4-y)) :
    (x+y+Real.sqrt ((x-y)^2+4*z^2))/2 ≤ 4 :=
  (trace_cap_iff x y z hx hy).mpr hz

theorem projection_to_trace (x y z : ℝ)
    (h : ∀ s t : ℝ, x*s^2 + 2*z*s*t + y*t^2 ≤ 4*(s^2+t^2)) :
    (x+y+Real.sqrt ((x-y)^2+4*z^2))/2 ≤ 4 := by
  obtain ⟨hx,hy,hz⟩ := projected x y z h
  exact trace_cap x y z hx hy hz

/- At least 54 successes means zero through three failures. The following
arithmetic assumes the stated binomial law. It does not infer independence. -/
def pass57 (p : ℝ) : ℝ :=
  ∑ j ∈ Finset.range 4, (Nat.choose 57 j : ℝ) * (1-p)^j * p^(57-j)

theorem expand_pass (p : ℝ) :
    pass57 p = p^57 + 57*(1-p)*p^56 + 1596*(1-p)^2*p^55 + 29260*(1-p)^3*p^54 := by
  have h₃ : Nat.choose 57 3 = 29260 := by
    have h := Nat.descFactorial_eq_factorial_mul_choose 57 3
    norm_num [Nat.descFactorial, Nat.factorial] at h
    linarith
  norm_num [pass57, Finset.sum_range_succ, h₃, Nat.choose_two_right]

theorem false_pass : pass57 (5/6) < 1/100 := by
  rw [expand_pass]
  norm_num

theorem missed_pass : 1 - pass57 (99/100) < 26/10000 := by
  rw [expand_pass]
  norm_num

/-- The endpoint calculations control whole intervals of binomial parameters. -/
theorem tail_derivative (p : ℝ) :
    HasDerivAt pass57 (54*29260*p^53*(1-p)^3) p := by
  have hp := hasDerivAt_id' p
  have hq := hp.const_sub 1
  have h₁ := (hq.const_mul 57).mul (hp.pow 56)
  have h₂ := ((hq.pow 2).const_mul 1596).mul (hp.pow 55)
  have h₃ := ((hq.pow 3).const_mul 29260).mul (hp.pow 54)
  have e : pass57 = fun x => x^57 + 57*(1-x)*x^56 + 1596*(1-x)^2*x^55 +
      29260*(1-x)^3*x^54 := funext expand_pass
  rw [e]
  convert (((hp.pow 57).add h₁).add h₂).add h₃ using 1
  simp only [Pi.pow_apply]
  ring

theorem tail_mono : MonotoneOn pass57 (Set.Icc 0 1) := by
  have h : Differentiable ℝ pass57 := fun x => (tail_derivative x).differentiableAt
  refine monotoneOn_of_deriv_nonneg (convex_Icc 0 1) h.continuous.continuousOn
    h.differentiableOn ?_
  intro x hx
  obtain ⟨hl, hu⟩ := Set.mem_Icc.mp (interior_subset hx)
  rw [(tail_derivative x).deriv]
  exact mul_nonneg (by positivity) (pow_nonneg (sub_nonneg.mpr hu) _)

theorem false_pass_range (p : ℝ) (hp : 0 ≤ p) (hu : p ≤ 5/6) :
    pass57 p < 1/100 :=
  lt_of_le_of_lt (tail_mono ⟨hp, by linarith⟩ (by norm_num) hu) false_pass

theorem missed_pass_range (p : ℝ) (hp : 99/100 ≤ p) (hu : p ≤ 1) :
    1 - pass57 p < 26/10000 := by
  have hz : (99/100 : ℝ) ∈ Set.Icc (0 : ℝ) 1 := by norm_num
  have ht : p ∈ Set.Icc (0 : ℝ) 1 := ⟨by linarith, hu⟩
  calc
    _ ≤ 1 - pass57 (99/100) := sub_le_sub_left (tail_mono hz ht hp) 1
    _ < _ := by rw [expand_pass]; norm_num

end

#print axioms balanced
#print axioms score
#print axioms projected
#print axioms trace_cap_iff
#print axioms trace_cap
#print axioms projection_to_trace
#print axioms expand_pass
#print axioms false_pass
#print axioms missed_pass
#print axioms tail_derivative
#print axioms tail_mono
#print axioms false_pass_range
#print axioms missed_pass_range

end Trine315
