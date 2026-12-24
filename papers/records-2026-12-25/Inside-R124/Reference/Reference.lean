import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- R124. Matched spectral loads and two uses of the path certificate.
   Quantum decision, averaging and the convex roof are written arguments. -/
namespace Reference
open Real Finset

theorem same_load (r h b n m : ℝ) :
    √(r+h*b*(1+2*n-(m-1))) = √(r+h*b*(-1+2*(n+1)-(m-1))) := by
  congr 1
  ring

theorem only_match (r z b n k : ℝ) (hz : 0 < z) (hb : 0 < b)
    (x : 0 ≤ r+z*b*(1+2*n)) (y : 0 ≤ r+z*b*(-1+2*k))
    (e : √(r+z*b*(1+2*n)) = √(r+z*b*(-1+2*k))) :
    k=n+1 := by
  have t := congrArg (fun q : ℝ => q^2) e
  rw [sq_sqrt x,sq_sqrt y] at t
  have h := mul_left_cancel₀ (mul_pos hz hb).ne' (add_left_cancel t)
  linarith

theorem mistuning (x y : ℝ) (lo : 1 ≤ x) (hi : x ≤ y) :
    2*(√y-√x) ≤ y-x := by
  have a : 1 ≤ √x := by simpa using Real.sqrt_le_sqrt lo
  have b : √x ≤ √y := Real.sqrt_le_sqrt hi
  nlinarith [Real.sq_sqrt (show 0 ≤ x by linarith),
    Real.sq_sqrt (show 0 ≤ y by linarith),
    mul_nonneg (sub_nonneg.mpr b) (show 0 ≤ √y+√x-2 by linarith)]

theorem joint_budget (m b z : ℝ) (hb : 0 ≤ b)
    (h : b*m ≤ 1/256) (hz : |z| ≤ m) :
    |b*z| ≤ 1/256 := by
  rw [abs_mul,abs_of_nonneg hb]
  exact (mul_le_mul_of_nonneg_left hz hb).trans h

theorem edge (x y u v : ℝ) (hu : 0 < u) (pair : 4*u*v=1) :
    x*y ≤ u*x^2 + v*y^2 := by
  apply le_of_mul_le_mul_left _ (show 0 < 4*u by positivity)
  nlinarith only [sq_nonneg (2*u*x-y),congrArg (fun k => k*y^2) pair]

theorem telescoping (x v : ℕ → ℝ) (d : ℝ) (n : ℕ) (start : v 0=0) :
    ∑ i ∈ range n, ((d-v i)*(x i)^2+v (i+1)*(x (i+1))^2) =
      d * (∑ i ∈ range n, (x i)^2)+v n*(x n)^2 := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [sum_range_succ,sum_range_succ,ih]
    ring

theorem path (x v : ℕ → ℝ) (d : ℝ) (n : ℕ)
    (start : v 0=0) (last : v n ≤ d)
    (split : ∀ i < n, v i < d ∧ 4*(d-v i)*v (i+1)=1) :
    ∑ i ∈ range n, x i*x (i+1) ≤ d * ∑ i ∈ range (n+1), (x i)^2 := by
  have a : ∑ i ∈ range n, x i*x (i+1) ≤
      ∑ i ∈ range n, ((d-v i)*(x i)^2+v (i+1)*(x (i+1))^2) := by
    apply sum_le_sum
    intro i hi
    obtain ⟨h,k⟩ := split i (mem_range.mp hi)
    exact edge _ _ _ _ (sub_pos.mpr h) k
  rw [telescoping x v d n start] at a
  rw [sum_range_succ]
  nlinarith only [a,mul_le_mul_of_nonneg_right last (sq_nonneg (x n))]

theorem sine_split (x y z d : ℝ) (hy : 0 < y) (hz : 0 < z)
    (recurrence : x+z=2*d*y) :
    x/(2*y)<d ∧ 4*(d-x/(2*y))*(y/(2*z))=1 := by
  constructor
  · rw [div_lt_iff₀ (by positivity)]
    linarith
  · field_simp
    linarith

theorem product_limit (a b t c : ℝ) (norm : a^2+b^2=1)
    (t0 : 0 ≤ t) (ht : t ≤ c) :
    2*a*b*t ≤ c := by
  have h : 2*a*b ≤ 1 := by nlinarith [sq_nonneg (a-b)]
  exact (mul_le_mul_of_nonneg_right h t0).trans (by simpa using ht)

theorem visibility_defect (x y : ℕ → ℝ) (n : ℕ)
    (norm : (∑ i ∈ range (n+1), (x i)^2)+
            (∑ i ∈ range (n+1), (y i)^2)=1) :
    1-2*(∑ i ∈ range n, x i*y (i+1)) =
    (x n)^2+(y 0)^2+∑ i ∈ range n, (x i-y (i+1))^2 := by
  rw [sum_range_succ,sum_range_succ' (fun i => (y i)^2)] at norm
  simp_rw [sub_sq, mul_assoc]
  rw [sum_add_distrib,sum_sub_distrib,← mul_sum]
  linarith

theorem full_cost (c t e : ℝ) (h : t^2+e^2=1)
    (bound : |t| ≤ c) : 1-c^2 ≤ e^2 := by
  have k := sq_le_sq.mpr (bound.trans (le_abs_self c))
  linarith

theorem two_level (a b c d : ℝ) (norm : a^2+b^2+c^2+d^2=1) :
    2*(2*a*d)-1 ≤ 2*|a*d-b*c| := by
  nlinarith [le_abs_self (a*d-b*c),sq_nonneg (a-d),sq_nonneg (b-c)]

theorem mixture (p x y u v : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1)
    (a : 2*x-1 ≤ u) (b : 2*y-1 ≤ v) :
    2*(p*x+(1-p)*y)-1 ≤ p*u+(1-p)*v := by
  nlinarith only [mul_le_mul_of_nonneg_left a lo,
    mul_le_mul_of_nonneg_left b (sub_nonneg.mpr hi)]

theorem complementary (p q y : ℝ) (zero : p+q=1) :
    p*(1+y)/2+q*(1-y)/2=(1+(p-q)*y)/2 := by
  linarith

theorem charged_cost (a b c d : ℝ) :
    2*a*d-(b^2+c^2) ≤ 2*|a*d-b*c| := by
  nlinarith [le_abs_self (a*d-b*c),sq_nonneg (b-c)]

theorem charged_attainment (x s : ℝ) (hx : 0 ≤ x) (hs : 0 ≤ s)
    (bound : x+s ≤ 1) :
    let p := 2*min x s
    let q := max (x-s) 0
    let r := max (s-x) 0
    let t := 1-x-s
    0 ≤ p ∧ 0 ≤ q ∧ 0 ≤ r ∧ 0 ≤ t ∧
    p+q+r+t=1 ∧ p/2+q=x ∧ p/2+r=s := by
  dsimp
  rcases le_total x s with h|h
  · rw [min_eq_left h,max_eq_right (sub_nonpos.mpr h),
      max_eq_left (sub_nonneg.mpr h)]
    refine ⟨by linarith,le_rfl,by linarith,by linarith,?_,?_,?_⟩ <;> ring
  · rw [min_eq_right h,max_eq_left (sub_nonneg.mpr h),
      max_eq_right (sub_nonpos.mpr h)]
    refine ⟨by linarith,by linarith,le_rfl,by linarith,?_,?_,?_⟩ <;> ring

theorem pulse_ratio (u v : ℝ) (hu : 1 ≤ u) (hv : 1 ≤ v) :
    2*|√u/√v-1| ≤ |u-v| := by
  have a : 1 ≤ √u := by simpa using Real.sqrt_le_sqrt hu
  have b : 1 ≤ √v := by simpa using Real.sqrt_le_sqrt hv
  have e : 0 < √v := by linarith
  rw [div_sub_one e.ne',abs_div,abs_of_pos e,← mul_div_assoc,div_le_iff₀ e]
  have h : 2*|√u-√v| ≤ |u-v| := by
    rcases le_total v u with l|l
    · rw [abs_of_nonneg (sub_nonneg.mpr (Real.sqrt_le_sqrt l)),
        abs_of_nonneg (sub_nonneg.mpr l)]
      exact mistuning v u hv l
    · rw [abs_sub_comm,abs_sub_comm u,
        abs_of_nonneg (sub_nonneg.mpr (Real.sqrt_le_sqrt l)),
        abs_of_nonneg (sub_nonneg.mpr l)]
      exact mistuning u v hu l
  exact h.trans (le_mul_of_one_le_right (abs_nonneg _) b)

#print axioms same_load
#print axioms only_match
#print axioms mistuning
#print axioms joint_budget
#print axioms edge
#print axioms telescoping
#print axioms path
#print axioms sine_split
#print axioms product_limit
#print axioms visibility_defect
#print axioms full_cost
#print axioms two_level
#print axioms mixture
#print axioms complementary
#print axioms charged_cost
#print axioms charged_attainment
#print axioms pulse_ratio
end Reference
