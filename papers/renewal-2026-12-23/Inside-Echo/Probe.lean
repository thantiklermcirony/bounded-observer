import Mathlib

/-! Rescale the waiting interval to [0,π]. Positive odd integers index the lines. -/
namespace Probe
open Real
open scoped Interval

theorem vanish (k : ℤ) (h : k ≠ 0) : (∫ t in (0:ℝ)..π, cos (k*t)) = 0 := by
  have nn : (k:ℝ) ≠ 0 := by exact_mod_cast h
  rw [intervalIntegral.integral_comp_mul_left Real.cos nn, integral_cos,
    Real.sin_int_mul_pi,mul_zero,Real.sin_zero,sub_self,smul_zero]

theorem overlap (j n : ℤ) (hj : 0 < j) (hn : 0 < n) :
    (∫ t in (0:ℝ)..π, 2 * cos (j*t)*cos (n*t)) = if j=n then π else 0 := by
  have eq : (fun t : ℝ => 2 * cos (j*t)*cos (n*t)) =
      fun t => cos (((j-n:ℤ):ℝ)*t) + cos (((j+n:ℤ):ℝ)*t) := by
    funext t
    rw [Int.cast_sub, Int.cast_add,sub_mul,add_mul, Real.cos_sub,Real.cos_add]
    ring
  rw [eq, intervalIntegral.integral_add (by apply Continuous.intervalIntegrable; fun_prop)
    (by apply Continuous.intervalIntegrable; fun_prop), vanish (j+n) (by omega),add_zero]
  by_cases e : j=n
  · simp [e]
  · rw [vanish (j-n) (by omega)]
    simp [e]

theorem mask (lines : Finset ℤ) (h : ∀ j ∈ lines, 0 < j) (n : ℤ) (hn : 0 < n) :
    (∫ t in (0:ℝ)..π, ∑ j ∈ lines, 2 * cos (j*t)*cos (n*t)) =
      if n ∈ lines then π else 0 := by
  rw [intervalIntegral.integral_finsetSum (by
    intro j _;apply Continuous.intervalIntegrable;fun_prop)]
  refine (Finset.sum_congr rfl (fun j hj => overlap j n (h j hj) hn)).trans ?_
  simp

theorem remaining (p score err : ℝ) (h : score = 1-p)
    (e : ℝ) (h' : |e-score| ≤ err) : p ≤ 1-e+err := by
  linarith [(abs_le.mp h').2]

theorem secondMoment (r b : ℝ) (eq : r*b=1) : r^2*b = r := by
  rw [sq,mul_assoc,eq,mul_one]

end Probe

#print axioms Probe.vanish
#print axioms Probe.overlap
#print axioms Probe.mask
#print axioms Probe.remaining
#print axioms Probe.secondMoment
