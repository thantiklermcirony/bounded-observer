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
namespace Match

theorem inject {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (s : ℝ) (hs : s ≠ 0) (t : X →L[ℝ] ℝ) (v : X) (hv : t v = s)
    (x : X) (zero : s • x + t x • v = 0) : x = 0 := by
  have d := congrArg t zero
  rw [map_add,map_smul,map_smul,map_zero,hv,smul_eq_mul,smul_eq_mul] at d
  have r : s * t x = 0 := by linarith
  rw [(mul_eq_zero.mp r).resolve_left hs,zero_smul,add_zero] at zero
  exact (smul_eq_zero.mp zero).resolve_left hs

theorem onto {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (s : ℝ) (hs : s ≠ 0) (t : X →L[ℝ] ℝ) (v : X) (hv : t v = s)
    (y : X) : ∃ x, s • x + t x • v = y := by
  refine ⟨s⁻¹ • (y - (t y / (2*s)) • v),?_⟩
  have e : t (s⁻¹ • (y - (t y / (2*s)) • v)) = t y / (2*s) := by
    rw [map_smul,map_sub,map_smul,hv,smul_eq_mul,smul_eq_mul]
    field_simp
    ring
  rw [e,smul_smul,mul_inv_cancel₀ hs,one_smul,sub_add_cancel]

theorem curlZero (u : ℝ → ℝ) (g c : ℝ) (hg : g ≠ 0)
    (du : HasDerivAt u (g*c) 0)
    (hidden : ∀ᶠ t in nhds (0:ℝ), u t = 0) : c = 0 := by
  have r : HasDerivAt (fun _ : ℝ => (0:ℝ)) (g*c) 0 :=
    du.congr_of_eventuallyEq (hidden.mono fun _ h => h.symm)
  have e := r.unique (hasDerivAt_const (0:ℝ) (0:ℝ))
  exact (mul_eq_zero.mp e).resolve_left hg

theorem isolate (lambda c n : ℝ) (active : lambda ≠ 0)
    (positive : 0 < n) (test : lambda * c * n = 0) : c = 0 := by
  exact (mul_eq_zero.mp ((mul_eq_zero.mp test).resolve_right
    (ne_of_gt positive))).resolve_left active

theorem calibration (g d b p q : ℝ)
    (two : p ≠ q)
    (first : (d-g)*p+b=0) (second : (d-g)*q+b=0) :
    g = d ∧ b = 0 := by
  have h : (d-g)*(p-q)=0 := by linarith
  have e := (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr two)
  rw [e,zero_mul,zero_add] at first
  exact ⟨(sub_eq_zero.mp e).symm,first⟩

theorem identify (g d b p q n l m : ℝ)
    (nz : l ≠ 0) (mz : m ≠ 0) (hn : 0 < n) (two : p ≠ q)
    (first : l * ((d-g)*p+b) * n = 0)
    (second : m * ((d-g)*q+b) * n = 0) :
    g = d ∧ b = 0 :=
  calibration g d b p q two (isolate l _ n nz hn first) (isolate m _ n mz hn second)

end Match
#print axioms Match.inject
#print axioms Match.onto
#print axioms Match.curlZero
#print axioms Match.isolate
#print axioms Match.calibration
#print axioms Match.identify
