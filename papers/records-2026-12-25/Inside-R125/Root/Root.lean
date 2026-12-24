import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Scalar root, pressure, spectral weights, a finite bistochastic rearrangement
   bound, and the meter tradeoff. The quantum arguments are in the papers. -/
namespace Root
open Finset Real
noncomputable section

theorem square_load (u z : ℝ) (hu : 0 ≤ u) :
    u+2*√u*z+z^2=(√u+z)^2 := by
  nlinarith only [sq_sqrt hu]

theorem linear_root (u z : ℝ) (hu : 1 ≤ u) (hz : -1 ≤ z) :
    √(u+2*√u*z+z^2)=√u+z := by
  have a : 1 ≤ √u := by simpa using Real.sqrt_le_sqrt hu
  rw [square_load u z (by linarith),sqrt_sq (by linarith)]

theorem excess (P u b f k : ℝ) (hu : 1 ≤ u)
    (h : -1 ≤ b*f*k) (b0 : 4*P*b=π) :
    2*P*√(u+2*√u*(b*f*k)+(b*f*k)^2)-2*P*√u=π/2*f*k := by
  rw [linear_root u _ hu h,← b0]
  ring

theorem density_bound (v z : ℝ) (hv : |v| ≤ 2) (hz : |z| ≤ 1) :
    |2*v*z+z^2| ≤ 5*|z| := by
  have h := abs_add_le (2*v*z) (z^2)
  rw [abs_mul,abs_mul,abs_of_pos (show (0:ℝ)<2 by norm_num),
    abs_pow] at h
  nlinarith only [h,mul_le_mul_of_nonneg_right hv (abs_nonneg z),
    mul_le_mul_of_nonneg_right hz (abs_nonneg z)]

theorem pressure_bounds (u g d h : ℝ)
    (hu : 1 ≤ u) (hg : |g-u| ≤ 1/32) (hd : |d| ≤ 1/32)
    (hh : |h| ≤ 1/32) :
    0 < g ∧ 0 < g-d ∧ g-d < 3*g ∧ 0 < 4*g-d ∧
    0 < 4*g-4*d+h ∧ 4*g-4*d+h < 3*(4*g-d) := by
  obtain ⟨l,a⟩ := abs_le.mp hg
  obtain ⟨b,c⟩ := abs_le.mp hd
  obtain ⟨e,f⟩ := abs_le.mp hh
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem spectral_weights (m e : ℝ) :
    (e+m)/2+(e-m)/2+(1-e)=1 ∧
    (e+m)/2-(e-m)/2=m ∧ (e+m)/2+(e-m)/2=e := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem common_process (f : ℤ → ℝ) (p q u v w : ℝ)
    (e : p+q=w) (z : p-q=0) (e' : u+v=w) (z' : u-v=0) :
    p*f 1+q*f (-1)+(1-w)*f 0 = u*f 1+v*f (-1)+(1-w)*f 0 := by
  have a : p=u := by linarith
  have b : q=v := by linarith
  rw [a,b]

theorem pulse_variance (b x w : ℝ) :
    (1-w)*b^2+w/2*(b+x)^2+w/2*(b-x)^2-b^2=w*x^2 := by ring

theorem density_variance (u x w : ℝ) :
    (1-w)*(u^2)^2+w/2*((u+x)^2)^2+w/2*((u-x)^2)^2-
      (u^2+w*x^2)^2=4*u^2*w*x^2+w*(1-w)*x^4 := by ring

theorem step_bounds (p g : ℕ → ℝ) (r : ℝ) (lo : 0 ≤ r) (hi : r ≤ 1)
    (mono : Antitone p)
    (step : ∀ k, g (k+1)-g k=(1-r)*p k)
    (ratio : ∀ k, (1-r)*p k=(1+r)*p (k+1))
    (i j : ℕ) (le : i ≤ j) :
    (1+r)*p j*((j:ℝ)-i) ≤ g j-g i ∧ g j-g i ≤ (1-r)*p i*((j:ℝ)-i) := by
  induction j, le using Nat.le_induction with
  | base => simp
  | succ j hj ih =>
    have b : 0 ≤ 1-r := by linarith
    have u := mul_le_mul_of_nonneg_left (mono hj) b
    have e := step j
    have a := ratio j
    have t : (i:ℝ) ≤ j := by exact_mod_cast hj
    have d := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left (mono (Nat.le_succ j)) (show 0 ≤ 1+r by linarith))
      (sub_nonneg.mpr t)
    rw [Nat.cast_succ]
    constructor <;> linarith only [ih.1,ih.2,u,e,a,d]

theorem rising_slack (p r x y t : ℝ) (xy : x ≤ y)
    (h : t ≤ (1-r)*p*(y-x)) :
    r*p*|y-x| ≤ p*(y-x)-t := by
  rw [abs_of_nonneg (sub_nonneg.mpr xy)]
  linarith

theorem falling_slack (p r x y t : ℝ) (xy : y ≤ x)
    (h : (1+r)*p*(x-y) ≤ -t) :
    r*p*|y-x| ≤ p*(y-x)-t := by
  rw [abs_of_nonpos (sub_nonpos.mpr xy)]
  linarith

theorem threshold (p q r : ℝ) (h : (1+r)*q=(1-r)*p)
    (hr : 0 < r) :
    (1-r^2)/(2*r)*(p-q)=(1-r)*p := by
  field_simp
  nlinarith only [h,congrArg (fun k => (1-r)*k) h]

section Finite
variable {ι : Type*} [Fintype ι]

def flow (A cost : ι → ι → ℝ) : ℝ := ∑ i, ∑ j, A i j * cost i j

theorem potential_cancels (A : ι → ι → ℝ) (g : ι → ℝ)
    (row : ∀ i, ∑ j, A i j=1) (col : ∀ j, ∑ i, A i j=1) :
    flow A (fun i j => g j-g i)=0 := by
  unfold flow
  simp only [mul_sub,sum_sub_distrib]
  have a : (∑ i, ∑ j, A i j*g j)=∑ j, g j := by
    rw [sum_comm]
    simp only [← sum_mul,col,one_mul]
  rw [a]
  simp only [← sum_mul,row,one_mul,sub_self]

theorem transport_bound (A : ι → ι → ℝ) (p n g : ι → ℝ) (r : ℝ)
    (nn : ∀ i j, 0 ≤ A i j)
    (row : ∀ i, ∑ j, A i j=1) (col : ∀ j, ∑ i, A i j=1)
    (slack : ∀ i j, r*p i*|n j-n i| ≤ p i*(n j-n i)-(g j-g i)) :
    r*flow A (fun i j => p i*|n j-n i|) ≤
    flow A (fun i j => p i*(n j-n i)) := by
  have a := potential_cancels A g row col
  rw [← sub_zero (flow A (fun i j => p i*(n j-n i))),← a]
  unfold flow
  simp only [mul_sum,← sum_sub_distrib]
  apply sum_le_sum
  intro i _
  apply sum_le_sum
  intro j _
  have w := mul_le_mul_of_nonneg_left (slack i j) (nn i j)
  linarith only [w]

theorem probability_budget (p a t : ι → ℝ) (w : ℝ)
    (h : ∀ i, 0 ≤ p i) (bounds : ∀ i, a i ≤ t i)
    (cap : ∑ i, p i*t i ≤ w) : ∑ i, p i*a i ≤ w :=
  (sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (bounds i) (h i))).trans cap

theorem variance_split (p v m : ι → ℝ) (μ : ℝ)
    (norm : ∑ i, p i=1) (mean : ∑ i, p i*m i=μ) :
    (∑ i, p i*v i)-μ^2 =
      (∑ i, p i*(v i-(m i)^2)) + ∑ i, p i*(m i-μ)^2 := by
  have eq : ∀ i, p i*(v i-(m i)^2)+p i*(m i-μ)^2 =
      p i*v i-2*μ*(p i*m i)+μ^2*p i := by intro i; ring
  rw [← sum_add_distrib]
  simp only [eq,sum_add_distrib,sum_sub_distrib,← mul_sum,mean,norm]
  ring

end Finite

theorem meter_bound (d x y : ℝ) (h : x^2+y^2+d^2 ≤ 1) :
    x ≤ √(1-d^2) := by
  have u : x^2 ≤ 1-d^2 := by nlinarith [sq_nonneg y]
  exact (le_abs_self x).trans (by rw [← sqrt_sq_eq_abs]; exact sqrt_le_sqrt u)

theorem read_success (r x : ℝ) :
    ((1+r)/2+(1+r*x)/2)/2 = 1/2+r*(1+x)/4 := by ring

theorem read_bound (r d x y : ℝ) (hr : 0 ≤ r) (h : x^2+y^2+d^2 ≤ 1) :
    ((1+r)/2+(1+r*x)/2)/2 ≤ 1/2+r*(1+√(1-d^2))/4 := by
  rw [read_success]
  have a := mul_le_mul_of_nonneg_left (meter_bound d x y h) hr
  linarith

theorem exact_action (w : ℝ) (hw : 0 ≤ w) :
    (π/2*√w)^2 = π^2*w/4 := by
  rw [mul_pow,sq_sqrt hw]
  ring

#print axioms square_load
#print axioms linear_root
#print axioms excess
#print axioms density_bound
#print axioms pressure_bounds
#print axioms spectral_weights
#print axioms common_process
#print axioms pulse_variance
#print axioms density_variance
#print axioms step_bounds
#print axioms rising_slack
#print axioms falling_slack
#print axioms threshold
#print axioms potential_cancels
#print axioms transport_bound
#print axioms probability_budget
#print axioms variance_split
#print axioms meter_bound
#print axioms read_success
#print axioms read_bound
#print axioms exact_action
end
end Root
