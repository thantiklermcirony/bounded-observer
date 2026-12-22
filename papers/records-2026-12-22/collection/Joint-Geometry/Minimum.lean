import Mathlib
open Set Filter Topology
namespace Minimum

/-- H is the material energy on the ray (t*q,t^2*W), with q and g magnitudes.
The supplied ray derivative is the chain rule after application of the flux law.
The extension of b outside the unit interval may be constant on each side. -/
theorem boundAndEquality (q g : ℝ) (H b : ℝ → ℝ)
    (hzero : H 0 = 0) (hc : ContinuousOn H (Icc 0 1)) (bc : Continuous b)
    (hp : ∀ t ∈ Ioo (0:ℝ) 1, 0 < b t)
    (hd : ∀ t ∈ Ioo (0:ℝ) 1,
       HasDerivAt H (t*(q^2/b t + b t*g^2)) t) :
    q*g ≤ H 1 ∧ (H 1 = q*g ↔ ∀ t ∈ Icc (0:ℝ) 1, q = b t * g) := by
  let F : ℝ → ℝ := fun t => H t - q*g*t^2
  have fzero : F 0 = 0 := by simp [F,hzero]
  have fone : F 1 = H 1 - q*g := by simp [F]
  have fc : ContinuousOn F (Icc 0 1) := hc.sub (by fun_prop)
  have fd (t : ℝ) (ht : t ∈ Ioo (0:ℝ) 1) :
      HasDerivAt F (t*(q-b t*g)^2/b t) t := by
    have hbt := hp t ht
    have hs := (hd t ht).sub (((hasDerivAt_id' t).pow 2).const_mul (q*g))
    convert hs using 1
    field_simp
    ring
  have mono : MonotoneOn F (Icc 0 1) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc _ _) fc
    · rw [interior_Icc]
      exact fun t ht => (fd t ht).differentiableAt.differentiableWithinAt
    · rw [interior_Icc]
      intro t ht
      rw [(fd t ht).deriv]
      exact div_nonneg (mul_nonneg ht.1.le (sq_nonneg _)) (hp t ht).le
  have h0 : (0:ℝ) ∈ Icc 0 1 := by simp
  have h1 : (1:ℝ) ∈ Icc 0 1 := by simp
  have hh := mono h0 h1 zero_le_one
  refine ⟨by linarith, ?_⟩
  constructor
  · intro eq
    have he : EqOn (fun _ => q) (fun t => b t*g) (Ioo (0:ℝ) 1) := by
      intro t ht
      have hz : F =ᶠ[𝓝 t] fun _ => 0 := by
        filter_upwards [isOpen_Ioo.mem_nhds ht] with x hx
        have hx' : x ∈ Icc (0:ℝ) 1 := Ioo_subset_Icc_self hx
        have low := mono h0 hx' hx'.1
        have high := mono hx' h1 hx'.2
        linarith
      have z := (fd t ht).unique ((hasDerivAt_const t (0:ℝ)).congr_of_eventuallyEq hz)
      have num := (div_eq_zero_iff.mp z).resolve_right (hp t ht).ne'
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp num).resolve_left ht.1.ne'))
    have he' := he.closure continuous_const (bc.mul continuous_const)
    rw [closure_Ioo (by norm_num : (0:ℝ) ≠ 1)] at he'
    exact fun _ ht => he' ht
  · intro eq
    have anti : AntitoneOn F (Icc 0 1) := by
      apply antitoneOn_of_deriv_nonpos (convex_Icc _ _) fc
      · rw [interior_Icc]
        exact fun t ht => (fd t ht).differentiableAt.differentiableWithinAt
      · rw [interior_Icc]
        intro t ht
        rw [(fd t ht).deriv,eq t (Ioo_subset_Icc_self ht)]
        simp
    have h := anti h0 h1 zero_le_one
    linarith

#print axioms boundAndEquality
end Minimum
