import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Selection

/- Linear reductions for two initially independent variables. -/
theorem trace_cancel (p v b d e : ℝ) :
    ((-1-d)*p+b*v)+((1+e)*p+(-b+d)*v)=d*(v-p)+e*p := by ring

theorem wronskian (p v x y b d e : ℝ) :
    ((-1-d)*p+b*v)*y+p*((1+e)*x+(-b+d)*y)
    -((1+e)*p+(-b+d)*v)*x-v*((-1-d)*x+b*y)=
    (-1-b)*(p*y-v*x) := by ring

theorem basis_amplitude (p v x y t : ℝ) (h : p*y-v*x=t) :
    p*(x+y)=x*(p+v)+t := by rw [← h]; ring

theorem phase_density (d k p f v m : ℝ) (h : m*d= -k*p-3*f*d*v) :
    (2*m+6*f*v)*d= -2*k*p := by linear_combination 2*h

theorem same_clock (dt dp dv k w : ℝ) (h : dt = -k*w+3*dp) :
    dt+3*dv= -k*w+3*(dp+dv) := by rw [h]; ring

theorem slip_decomposition (r p v a : ℝ) :
    r+(2*p/5-3*v/5)-2*a/5=r-v+2*((p+v)-a)/5 := by ring

theorem free_convolution (p h m b t a : ℝ) :
    (1-p)*a+h*(t-2*a/5)+(1-m)*h*b =
    (1-p)*a-m*h*b+h*(t+b-2*a/5) := by ring

theorem passive_difference (g c i j k r : ℝ)
    (h₁ : g=c+i-j*k) (h₂ : r=c+i) : g-r= -j*k := by rw [h₁,h₂]; ring

theorem match_ratio (v d i j s t q : ℝ)
    (h : v+j*t=q*(d+i+j*s)) :
    v-q*d=q*i+(q*s-t)*j := by linear_combination h

theorem split_slip (i j a b x y : ℝ)
    (u : i+a*j=x) (v : i+b*j=y) (h : a≠b) :
    j=(x-y)/(a-b) := by
  apply (eq_div_iff (sub_ne_zero.mpr h)).mpr
  linear_combination u-v

theorem angular_density (x y z : ℝ) :
    let m := x+2*y/3+z/5
    let q := 4*y/3+4*z/7
    let f := 8*z/35
    (m-q/2+3*f/8=x) ∧ (3*q/4-15*f/8=y) ∧ (35*f/8=z) := by
  dsimp
  constructor
  · ring
  constructor <;> ring

theorem determinant (d v a c e : ℝ) :
    (a*d^2+2*c*d+e)*(v^2*a)-(v*(a*d+c))^2=v^2*(a*e-c^2) := by ring

theorem passive_invariant (d a c e : ℝ) (ha : 0 < a) :
    (a*d^2+2*c*d+e)-(a*d+c)^2/a=e-c^2/a := by field_simp; ring

theorem ground_budget (x z d c : ℝ) (h : z ≥ 1+x^2) :
    2*(c+d*x)^2+2*d^2 ≤ 2*(c^2+2*c*d*x+d^2*z) := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg d)]

/- The Hilbert space calculation is reduced to inner products. -/
theorem equal_time (p s r : ℝ) (hr : r^2=p^2+s^2) (h : 0 < r) :
    r*(p/r)=p ∧ (p/r)^2+(s/r)^2=1 := by
  constructor
  · field_simp
  · field_simp
    nlinarith

theorem equal_multipoles (x y z d m : ℝ) :
    x+2*m*(y+d*x)+m^2*(z+2*d*y+d^2*x) =
    x*(1+m*d)^2+2*m*y*(1+m*d)+m^2*z := by ring

theorem projected_change (a b c q : ℝ) (ha : 0 < a) :
    c-2*q*b+q^2*a=(c-b^2/a)+a*(q-b/a)^2 := by field_simp; ring

theorem unique_clock (a b c q : ℝ) (ha : 0 < a)
    (hc : 0 ≤ c-b^2/a) (hq : c-2*q*b+q^2*a=0) : q=b/a := by
  rw [projected_change a b c q ha] at hq
  by_contra bad
  have h := mul_pos ha (sq_pos_of_ne_zero (sub_ne_zero.mpr bad))
  linarith

theorem frozen_derivative (g d v a q : ℝ)
    (hg : g=q*d) (hv : a=q*v) : g*v-d*a=0 := by rw [hg,hv]; ring

theorem growth_ratio (u v r q : ℝ) (hv : 0 < v)
    (h : u*r=q*v) : r*(u/v)=q := by field_simp; nlinarith

theorem dust_test (a q v d : ℝ)
    (ha : a+q*d=1) : a*v+d*(q*v)=v := by linear_combination v*ha

theorem passive_cancel (a b c q f i : ℝ)
    (h : b=(1-q)*a+q*c) :
    (1-q)*(i+a*f)-(i+b*f)+q*(i+c*f)=0 := by rw [h]; ring

theorem quadratic_witness (x y z r t : ℝ) :
    (r*x-y+t*z)^2 = r^2*x^2+y^2+t^2*z^2-2*r*x*y-2*t*y*z+2*r*t*x*z := by ring

theorem gram_noise (a b c d e f u v w : ℝ) (_hw : 0 ≤ w)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hs : u+v=1)
    (ha : |a| ≤ w) (hb : |b| ≤ w) (hc : |c| ≤ w) (hd : |d| ≤ w)
    (he : |e| ≤ w) (hf : |f| ≤ w) :
    |u^2*a+b+v^2*c-2*u*d-2*v*e+2*u*v*f| ≤ 4*w := by
  have aux (x k : ℝ) (hx : |x| ≤ w) (hk : 0 ≤ k) :
      -k*w ≤ k*x ∧ k*x ≤ k*w := by
    have low := mul_le_mul_of_nonneg_left (abs_le.mp hx).1 hk
    exact ⟨by linarith,mul_le_mul_of_nonneg_left (abs_le.mp hx).2 hk⟩
  obtain ⟨a1,a2⟩ := aux a (u^2) ha (sq_nonneg u)
  obtain ⟨b1,b2⟩ := abs_le.mp hb
  obtain ⟨c1,c2⟩ := aux c (v^2) hc (sq_nonneg v)
  obtain ⟨d1,d2⟩ := aux d (2*u) hd (by linarith)
  obtain ⟨e1,e2⟩ := aux e (2*v) he (by linarith)
  obtain ⟨f1,f2⟩ := aux f (2*u*v) hf (mul_nonneg (by linarith) hv)
  have total : u^2*w+w+v^2*w+2*u*w+2*v*w+2*u*v*w=4*w := by
    linear_combination (u+v+3)*w*hs
  apply abs_le.mpr
  constructor <;> linarith

theorem hidden_kernel (a b : ℝ) (ha : 0 < a) (hb : b < 0) :
    0 < -b/(a-b) ∧ -b/(a-b)<1 ∧ (-b/(a-b))*a+(1-(-b/(a-b)))*b=0 := by
  have hp : 0 < a-b := by linarith
  refine ⟨div_pos (by linarith) hp, (div_lt_iff₀ hp).mpr (by linarith), ?_⟩
  field_simp
  ring

theorem second_filter (z : ℝ) :
    1-(4*z/3-(2*z^2-1)/3)=(2-2*z)^2/6 := by ring

theorem third_filter (z : ℝ) :
    1-(3*z/2-3*(2*z^2-1)/5+(4*z^3-3*z)/10)=(2-2*z)^3/20 := by ring

theorem second_increment (a b c : ℝ) :
    (a-2*b+c)^2/6=(a^2+4*b^2+c^2)/6-2*(a*b+b*c)/3+a*c/3 := by ring

theorem third_increment (a b c d : ℝ) :
    (a-3*b+3*c-d)^2/20=(a^2+9*b^2+9*c^2+d^2)/20-
      (3*a*b+9*b*c+3*c*d)/10+(3*a*c+3*b*d)/10-a*d/10 := by ring

theorem diagonal_price (y m r e a b c : ℝ)
    (hr : y=m+r) (hl : 0 ≤ r) (hu : r ≤ (a+b+c)^2)
    (he : 0 ≤ e) : m-e ≤ y ∧ y ≤ m+e+(a+b+c)^2 := by constructor <;> linarith

theorem bounded_recovery (v r t w k b : ℝ)
    (hm : |t-r| ≤ w) (hj : r ≤ v) (hu : v ≤ r+b)
    (hk : k ≤ v) : max k (t-w) ≤ v ∧ v ≤ t+w+b := by
  have hs := abs_le.mp hm
  exact ⟨max_le hk (by linarith),by linarith⟩

theorem finite_positive_converse {α : Type} (s : Finset α) (a r : α → ℝ)
    (hp : ∀ i ∈ s, 0 < a i) (z : (∑ i ∈ s, a i * (r i)^2) = 0) :
    ∀ i ∈ s, r i=0 := by
  have h := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i hi => mul_nonneg (hp i hi).le (sq_nonneg (r i)))).mp z
  intro i hi
  exact sq_eq_zero_iff.mp ((mul_eq_zero.mp (h i hi)).resolve_left (hp i hi).ne')

/- Bounded selection. Pointwise signs imply the optimal conditional moments
   when the mean and first moment constraints hold. -/
theorem threshold (x t p : ℝ) (h : 0 ≤ p) (k : p ≤ 1) :
    (x-t)*(p-(if t ≤ x then 1 else 0)) ≤ 0 := by
  split
  · exact mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
  · exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)

theorem interval_select (x l u p : ℝ) (h : 0 ≤ p) (k : p ≤ 1) :
    (x-l)*(x-u)*(p-(if (x-l)*(x-u) ≤ 0 then 1 else 0)) ≥ 0 := by
  split
  · exact mul_nonneg_of_nonpos_of_nonpos (by assumption) (by linarith)
  · exact mul_nonneg (by linarith) (by linarith)

theorem interval_dual (x l u p q : ℝ) :
    (x-l)*(x-u)*(p-q) =
    (x^2-1)*(p-q)-(l+u)*x*(p-q)+(1+l*u)*(p-q) := by ring

theorem attainable_mixture (p x y z : ℝ) (h : x < y)
    (hz : x ≤ z) (hk : z ≤ y) (hp : p=(z-x)/(y-x)) :
    0 ≤ p ∧ p ≤ 1 ∧ (1-p)*x+p*y=z := by
  have hi : 0 < y-x := by linarith
  rw [hp]
  refine ⟨div_nonneg (by linarith) hi.le, (div_le_iff₀ hi).mpr (by linarith), ?_⟩
  field_simp
  ring

theorem record_budget (j b s a p : ℝ)
    (hd : 0 < a^2-(p*b*s)^2)
    (h : (p*b)^2*(1+j*s^2) ≤ a^2*j) :
    (p*b)^2/(a^2-(p*b*s)^2) ≤ j := by
  apply (div_le_iff₀ hd).mpr
  nlinarith

theorem threshold_ratio (t a p b s r : ℝ)
    (hb : p*b*s=r*a) :
    t*p*b^2*p*s^2=t*r^2*a^2 := by
  linear_combination t*(p*b*s+r*a)*hb

theorem gaussian_product (x p q c : ℝ) :
    (p*x)*(q*x)+(c-p*q)=c+p*q*(x^2-1) := by ring


/- A finite version of the second-moment selector dual. The index set may
   contain repeated scores. The selector s minimises the signed integrand. -/
theorem second_moment_minimum {α : Type} (U : Finset α)
    (w x p s : α → ℝ) (l u : ℝ)
    (mass : (∑ i ∈ U, w i*(p i-s i)) = 0)
    (mean : (∑ i ∈ U, w i*x i*(p i-s i)) = 0)
    (hw : ∀ i ∈ U, 0 ≤ w i) (hp : ∀ i ∈ U, 0 ≤ p i ∧ p i ≤ 1)
    (hs : ∀ i ∈ U, s i = if (x i-l)*(x i-u) ≤ 0 then 1 else 0) :
    (∑ i ∈ U, w i*((x i)^2-1)*s i) ≤ ∑ i ∈ U, w i*((x i)^2-1)*p i := by
  have h : 0 ≤ ∑ i ∈ U, w i*((x i-l)*(x i-u)*(p i-s i)) := by
    apply Finset.sum_nonneg
    intro i hi
    rw [hs i hi]
    exact mul_nonneg (hw i hi) (interval_select _ _ _ _ (hp i hi).1 (hp i hi).2)
  have e : (∑ i ∈ U, w i*((x i-l)*(x i-u)*(p i-s i))) =
      (∑ i ∈ U, w i*((x i)^2-1)*p i) - (∑ i ∈ U, w i*((x i)^2-1)*s i) -
      (l+u)*(∑ i ∈ U, w i*x i*(p i-s i)) + (1+l*u)*(∑ i ∈ U, w i*(p i-s i)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
        ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intros
    ring
  rw [e, mass, mean] at h
  linarith

/- A missing covariance whose entries satisfy the diagonal Gram bounds. -/
theorem matrix_budget {α : Type} (U : Finset α)
    (g : α → α → ℝ) (v b : α → ℝ)
    (hb : ∀ i ∈ U, ∀ j ∈ U, |g i j| ≤ b i * b j) :
    (∑ i ∈ U, ∑ j ∈ U, v i*v j*g i j) ≤ (∑ i ∈ U, |v i| * b i)^2 := by
  rw [pow_two, Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i hi
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro j hj
  calc
    _ ≤ |v i*v j*g i j| := le_abs_self _
    _ = |v i*v j| * |g i j| := abs_mul _ _
    _ ≤ |v i*v j| * (b i*b j) := mul_le_mul_of_nonneg_left (hb i hi j hj) (abs_nonneg _)
    _ = _ := by rw [abs_mul]; ring

end Selection

#print axioms Selection.trace_cancel
#print axioms Selection.wronskian
#print axioms Selection.basis_amplitude
#print axioms Selection.phase_density
#print axioms Selection.same_clock
#print axioms Selection.slip_decomposition
#print axioms Selection.free_convolution
#print axioms Selection.passive_difference
#print axioms Selection.match_ratio
#print axioms Selection.split_slip
#print axioms Selection.angular_density
#print axioms Selection.determinant
#print axioms Selection.passive_invariant
#print axioms Selection.ground_budget
#print axioms Selection.equal_time
#print axioms Selection.equal_multipoles
#print axioms Selection.projected_change
#print axioms Selection.unique_clock
#print axioms Selection.frozen_derivative
#print axioms Selection.growth_ratio
#print axioms Selection.dust_test
#print axioms Selection.passive_cancel
#print axioms Selection.quadratic_witness
#print axioms Selection.gram_noise
#print axioms Selection.hidden_kernel
#print axioms Selection.second_filter
#print axioms Selection.third_filter
#print axioms Selection.second_increment
#print axioms Selection.third_increment
#print axioms Selection.diagonal_price
#print axioms Selection.bounded_recovery
#print axioms Selection.finite_positive_converse
#print axioms Selection.threshold
#print axioms Selection.interval_select
#print axioms Selection.interval_dual
#print axioms Selection.attainable_mixture
#print axioms Selection.record_budget
#print axioms Selection.threshold_ratio
#print axioms Selection.gaussian_product
#print axioms Selection.second_moment_minimum
#print axioms Selection.matrix_budget
