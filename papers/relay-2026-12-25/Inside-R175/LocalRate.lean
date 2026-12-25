import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Set Filter
noncomputable section
namespace LocalRate

theorem constant (h : ℝ → ℝ) (dh : ∀ t, HasDerivAt h 0 t)
    (x y : ℝ) : h x = h y := by
  exact isOpen_univ.is_const_of_deriv_eq_zero isPreconnected_univ
    (fun t _ => (dh t).differentiableAt.differentiableWithinAt)
    (fun t _ => (dh t).deriv) (mem_univ x) (mem_univ y)

theorem detect (f : ℝ → ℝ) (a b : ℝ)
    (active : ∀ t, f t ≠ 0)
    (trial : ∀ t, HasDerivAt (fun z => f z * (a+b*z)) 0 t) :
    b=0 := by
  by_contra n
  have e : a + b*(-a/b)=0 := by field_simp; ring
  have m := constant _ trial 0 (-a/b)
  rw [e,mul_zero,mul_zero,add_zero] at m
  have r := (mul_eq_zero.mp m).resolve_left (active 0)
  have d := constant _ trial 1 0
  rw [r,zero_add,zero_add,mul_one,mul_zero,mul_zero] at d
  exact n ((mul_eq_zero.mp d).resolve_left (active 1))

theorem same (f : ℝ → ℝ) (a : ℝ) (ha : a ≠ 0)
    (trial : ∀ t, HasDerivAt (fun z => f z * a) 0 t) :
    f 0=f 1 := by
  exact mul_right_cancel₀ ha (constant _ trial 0 1)

theorem dense (J : ℝ) (g : ℝ → ℝ) (continuous : ContinuousAt g 0)
    (trial : ∀ r, (J+r) * g r = 0) : g 0 = 0 := by
  by_cases eq : J = 0
  · subst J
    have h : ∀ᶠ t in nhdsWithin (0:ℝ) (Ioi 0), g t = 0 := by
      filter_upwards [eventually_mem_nhdsWithin] with t ht
      simpa only [zero_add] using (mul_eq_zero.mp (trial t)).resolve_left
        (by simpa using ne_of_gt (mem_Ioi.mp ht))
    have b : Tendsto g (nhdsWithin 0 (Ioi 0)) (nhds 0) :=
      tendsto_const_nhds.congr' (h.mono fun t ht => ht.symm)
    exact tendsto_nhds_unique continuous.continuousWithinAt b
  · have h := trial 0
    rw [add_zero] at h
    exact (mul_eq_zero.mp h).resolve_left eq

end LocalRate
#print axioms LocalRate.constant
#print axioms LocalRate.detect
#print axioms LocalRate.same
#print axioms LocalRate.dense
