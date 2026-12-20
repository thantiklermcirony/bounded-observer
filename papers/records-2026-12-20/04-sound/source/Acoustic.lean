import Mathlib

/-!
# Work from the sum of two acoustic speeds

Algebra of the constrained principal part and a quantitative comparison
on a path of frozen states. Real variables unless otherwise specified.
The PDE and the differentiability and chain-rule inputs for the specific
state path are assumptions. No existence theorem for a fluid is used.
-/
noncomputable section
namespace Acoustic
open Set

def tr (a b g u : ℝ) := -a/g - g*b/u

theorem principal {qX vX qT vT a b g u c : ℝ} (g0 : 0 < g) (u0 : u ≠ 0)
    (first : g*qT = -vX + (a*qX+b*vX))
    (second : u*vT = -u*g*c*qX + g*(a*qX+b*vX)) :
    qT + (-a/g)*qX + ((1-b)/g)*vX = 0 ∧
    vT + g*(c-a/u)*qX - (g*b/u)*vX = 0 := by
  constructor
  · field_simp
    linear_combination first
  · field_simp
    linear_combination second

theorem spectrum {a b g u c s t : ℝ} (g0 : 0 < g) (u0 : u ≠ 0)
    (sum : s+t = tr a b g u)
    (prod : s*t = (-a/g)*(-g*b/u) - ((1-b)/g)*(g*(c-a/u))) :
    s*t = a/u - c*(1-b) ∧
    (s+t)^2 - 4*(a/u - c*(1-b)) = (s-t)^2 ∧
    s+t = -a/g - g*b/u := by
  have p : s*t = a/u - c*(1-b) := by
    rw [prod]
    field_simp
    ring
  exact ⟨p, by rw [← p]; ring, sum⟩

theorem sound_trace {H a b g u c f fq fu : ℝ}
    (g0 : 0 < g) (u0 : u ≠ 0)
    (eq1 : H*a = fq-c*f) (eq2 : H*b = fu) :
    H*u*g*tr a b g u = -(g^2*fu + u*(fq-c*f)) := by
  unfold tr
  rw [← eq1, ← eq2]
  field_simp
  ring

/-- Along v(t)=tV and q'(t)=v V/g^2. H=n μ and r=n/g is constant.
The time-like derivative used here is differentiation in state space. -/
theorem path_derivative {F m : ℝ → ℝ} {t V u g c fq fu r a b : ℝ}
    (g0 : 0 < g) (u0 : u ≠ 0) (m0 : 0 < m t) (v : u = t*V)
    (df : HasDerivAt F (fq*(u*V/g^2) + fu*V) t)
    (dm : HasDerivAt m (c*m t*(u*V/g^2)) t)
    (eq1 : r*g*m t*a = fq-c*F t) (eq2 : r*g*m t*b = fu) :
    HasDerivAt (fun x => F x / m x) (-r*V^2*t*tr a b g u) t := by
  apply (df.div dm m0.ne').congr_deriv
  rw [show fq = r*g*m t*a+c*F t by linarith, ← eq2]
  unfold tr
  have ev : V^2*t = u*V := by rw [v]; ring
  rw [mul_assoc (-r) (V^2) t, ev]
  field_simp
  ring

theorem quadratic_upper {f : ℝ → ℝ} {d : ℝ → ℝ} {C : ℝ}
    (cf : ContinuousOn f (Icc 0 1))
    (df : ∀ t ∈ Ioo (0 : ℝ) 1, HasDerivAt f (d t) t)
    (bound : ∀ t ∈ Ioo (0 : ℝ) 1, d t ≤ C*t) :
    f 1 - f 0 ≤ C/2 := by
  have mono : MonotoneOn (fun x => C/2*x^2 - f x) (Icc (0 : ℝ) 1) := by
    apply monotoneOn_of_hasDerivWithinAt_nonneg (f' := fun t => C*t - d t)
      (convex_Icc _ _) (ContinuousOn.sub (by fun_prop) cf)
    · rw [interior_Icc]
      intro t ht
      have dm : HasDerivAt (fun x => C/2*x^2) (C*t) t := by
        convert ((hasDerivAt_id' t).pow 2).const_mul (C/2) using 1
        norm_num
        ring
      exact (dm.sub (df t ht)).hasDerivWithinAt
    · rw [interior_Icc]
      exact fun t ht => sub_nonneg.mpr (bound t ht)
  have k := mono (left_mem_Icc.mpr zero_le_one) (right_mem_Icc.mpr zero_le_one) zero_le_one
  norm_num at k
  linarith

theorem error_bound {F τ : ℝ → ℝ} {r V e : ℝ} (hr : 0 ≤ r)
    (cf : ContinuousOn F (Icc 0 1))
    (df : ∀ t ∈ Ioo (0 : ℝ) 1, HasDerivAt F (-r*V^2*t*τ t) t)
    (bound : ∀ t ∈ Ioo (0 : ℝ) 1, |τ t| ≤ e) :
    |F 1 - F 0| ≤ (r*V^2*e)/2 := by
  have hh (t : ℝ) (ht : t ∈ Ioo (0 : ℝ) 1) :
      |-r*V^2*t*τ t| ≤ r*V^2*e*t := by
    have pos := ht.1
    rw [abs_mul, abs_mul, abs_mul, abs_neg, abs_of_nonneg hr,
        abs_of_nonneg (sq_nonneg V), abs_of_pos pos]
    calc
      _ ≤ r*V^2*t*e := mul_le_mul_of_nonneg_left (bound t ht) (by positivity)
      _ = _ := by ring
  refine abs_le.mpr ⟨?_, quadratic_upper cf df (fun t ht => (abs_le.mp (hh t ht)).2)⟩
  have hu := quadratic_upper (C := r*V^2*e) (f := fun t => -F t)
    (d := fun t => -(-r*V^2*t*τ t)) cf.neg (fun t ht => (df t ht).neg)
    (fun t ht => neg_le.mpr (abs_le.mp (hh t ht)).1)
  linarith

theorem reciprocal {F τ : ℝ → ℝ} {r V : ℝ} (hr : 0 ≤ r)
    (initial : F 0 = 0) (cf : ContinuousOn F (Icc 0 1))
    (df : ∀ t ∈ Ioo (0 : ℝ) 1, HasDerivAt F (-r*V^2*t*τ t) t)
    (equalSpeeds : ∀ t ∈ Ioo (0 : ℝ) 1, τ t = 0) : F 1 = 0 := by
  have a := error_bound (e := 0) hr cf df (fun t ht => by rw [equalSpeeds t ht,abs_zero])
  simpa [initial] using a

#print axioms principal
#print axioms spectrum
#print axioms sound_trace
#print axioms path_derivative
#print axioms quadratic_upper
#print axioms error_bound
#print axioms reciprocal
end Acoustic
