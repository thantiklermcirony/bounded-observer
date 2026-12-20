import Mathlib

/-! Conditional selection by an acoustic energy form.
The metric identification, PDE coefficients and preparation paths are
physical inputs. q is logarithmic density. h is squared sound speed. -/
noncomputable section
namespace AcousticEnergy
open Set

theorem antisymmetry {h a b u g : ℝ} (hg : 0 < g) (hu : u ≠ 0) :
    (h*((1-b)/g) - (1/g^2)*(g*(h-a/u)))*u*g = a-u*h*b := by
  field_simp
  ring

theorem trace_bound {h a b u g : ℝ} (hg : 0 < g) (hu : u ≠ 0)
    (hcone : |u| ≤ g) (hh : 0 ≤ h) (he : a-u*h*b=0) :
    |b| ≤ |-a/g-g*b/u| := by
  have hhg : 0 < u^2*h+g^2 := by positivity
  have eq : -a/g-g*b/u = -(u^2*h+g^2)*b/(g*u) := by
    rw [show a = u*h*b by linarith]
    field_simp
    ring
  rw [eq,abs_div,abs_mul,abs_neg,abs_of_pos hhg,abs_mul,abs_of_pos hg]
  apply (le_div_iff₀ (mul_pos hg (abs_pos.mpr hu))).mpr
  calc
    _ = (g*|u|)*|b| := by ring
    _ ≤ (u^2*h+g^2)*|b| := by
      apply mul_le_mul_of_nonneg_right _ (abs_nonneg b)
      nlinarith [mul_nonneg (sq_nonneg u) hh]

/-- d(f/μ)/dn along μU constant. Inputs are the chain rule and local thermodynamics. -/
theorem characteristic {f m : ℝ → ℝ} {n u h fq fu a b : ℝ}
    (hn : 0 < n) (hm : 0 < m n)
    (df : HasDerivAt f ((fq-u*h*fu)/n) n)
    (dm : HasDerivAt m (h*m n/n) n)
    (eq1 : n*m n*a = fq-h*f n) (eq2 : n*m n*b = fu) :
    HasDerivAt (fun x => f x / m x) (a-u*h*b) n := by
  apply (df.div dm hm.ne').congr_deriv
  rw [show fq = n*m n*a+h*f n by linarith, ← eq2]
  field_simp
  ring

/-- Any finite endpoint bound can be transported up the density path. -/
theorem transfer {F e : ℝ → ℝ} {n N E K : ℝ} (hn : n ≤ N)
    (df : ∀ x ∈ Icc n N, HasDerivAt F (e x) x)
    (he : ∀ x ∈ Icc n N, |e x| ≤ E) (endpoint : |F n| ≤ K) :
    |F N| ≤ K+E*(N-n) := by
  have h := norm_image_sub_le_of_norm_deriv_le_segment'
    (fun x hx => (df x hx).hasDerivWithinAt)
    (fun x hx => by rw [Real.norm_eq_abs]; exact he x (Ico_subset_Icc_self hx))
    N (right_mem_Icc.mpr hn)
  rw [Real.norm_eq_abs] at h
  calc
    _ = |F n + (F N-F n)| := by ring_nf
    _ ≤ _ := (abs_add_le _ _).trans (add_le_add endpoint h)

/-- Exact and approximate results in one statement. Small low-density
endpoints follow on paper from bounded traces and the rest anchor. -/
theorem dilute {F e : ℝ → ℝ} {N E : ℝ} (hE : 0 ≤ E)
    (df : ∀ x ∈ Ioc 0 N, HasDerivAt F (e x) x)
    (he : ∀ x ∈ Ioc 0 N, |e x| ≤ E)
    (small : ∀ k : ℝ, 0 < k → ∃ n ∈ Ioc 0 N, |F n| ≤ k) :
    |F N| ≤ E*N := by
  by_contra! h
  obtain ⟨n,hn,hb⟩ := small ((|F N|-E*N)/2) (by linarith)
  have sub : Icc n N ⊆ Ioc 0 N := fun _ hx => ⟨hn.1.trans_le hx.1,hx.2⟩
  have t := transfer hn.2 (fun x hx => df x (sub hx)) (fun x hx => he x (sub hx)) hb
  nlinarith [mul_nonneg hE hn.1.le]

theorem selected {F e : ℝ → ℝ} {N : ℝ}
    (df : ∀ x ∈ Ioc 0 N, HasDerivAt F (e x) x)
    (energy : ∀ x ∈ Ioc 0 N, e x = 0)
    (small : ∀ k : ℝ, 0 < k → ∃ n ∈ Ioc 0 N, |F n| ≤ k) :
    F N = 0 := by
  have t := dilute (E:=0) le_rfl df (fun x hx => by rw [energy x hx,abs_zero]) small
  simpa using t

#print axioms antisymmetry
#print axioms trace_bound
#print axioms characteristic
#print axioms transfer
#print axioms dilute
#print axioms selected
end AcousticEnergy
