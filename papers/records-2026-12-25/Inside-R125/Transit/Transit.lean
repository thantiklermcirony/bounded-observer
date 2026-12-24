import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Bounded Observer R125. Selected algebraic consequences.
   Operators and differential estimates are specified in the papers. -/
namespace Transit
open Real Finset

theorem cancel_edge {A : Type*} [Monoid A] (u v w : A)
    (h : w*(u*v)=1) : w*u*v=1 := by rw [mul_assoc,h]

theorem common_products {A : Type*} [Monoid A] (v w x y : A)
    (h : w*v=1) : (v*x*w)*(v*y*w)=v*(x*y)*w := by
  simp only [mul_assoc]
  rw [← mul_assoc w v, h, one_mul]

theorem common_dynamics {A : Type*} [Monoid A] (u v s : A)
    (h : u*v=v*u) (g : u*s=s*u) : u*(v*s)=(v*s)*u := by
  rw [← mul_assoc,h,mul_assoc,g,← mul_assoc]

theorem bond_positive (x y : ℝ) : 0 ≤ x^2+y^2-2*x*y := by
  nlinarith [sq_nonneg (x-y)]

theorem bond_upper (x y : ℝ) : x^2+y^2-2*x*y ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x+y)]

theorem disk_speed (u v J E V : ℝ) (h : u^2+v^2 ≤ 1)
    (he : E=2*J*(1-u)) (hv : V=2*J*v) : V^2 ≤ E*(4*J-E) := by
  rw [he,hv]
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg J)]

theorem speed_limit (E V J : ℝ) (hj : 0 ≤ J)
    (h : V^2 ≤ E*(4*J-E)) : |V| ≤ 2*J := by
  apply abs_le.mpr
  constructor <;> nlinarith [sq_nonneg (E-2*J)]

theorem energy_floor (E J v : ℝ) (h : v^2 ≤ E*(4*J-E)) :
    2*J-√(4*J^2-v^2) ≤ E := by
  have h1 : (2*J-E)^2 ≤ 4*J^2-v^2 := by nlinarith
  have h2 := Real.sqrt_le_sqrt h1
  rw [Real.sqrt_sq_eq_abs] at h2
  linarith [le_abs_self (2*J-E)]

theorem position_bound {ι : Type*} (s : Finset ι) (x p : ι → ℝ)
    (d : ℝ) (hn : ∀ i ∈ s, 0 ≤ p i) (hx : ∀ i ∈ s, d ≤ x i) :
    d*(∑ i ∈ s, p i) ≤ ∑ i ∈ s, x i*p i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hx i hi) (hn i hi)

theorem delivery_speed (x z position J E t d p : ℝ)
    (hp : d*p ≤ position) (hx : x ≤ z)
    (h : position-x ≤ t*√(E*(4*J-E))) :
    d*p-z ≤ t*√(E*(4*J-E)) := by linarith

theorem axis_probability (j h : ℝ) : (1-j*h)/2 + (1+j*h)/2=1 := by ring

theorem local_mean (q r h j : ℝ) :
    (1-q)*r+q*((1+j*h)/2*r+(1-j*h)/2*(-r)) = r*(1-q+q*j*h) := by ring

theorem local_contrast (q r h : ℝ) :
    (r*(1-q+q*1*h)-r*(1-q+q*(-1)*h))/2 = q*r*h := by ring

theorem common_flavor (p z h : ℝ) :
    ((1+h)/2*p+(1-h)/2*z)-((1-h)/2*p+(1+h)/2*z)=h*(p-z) := by ring

theorem prefix_error (p x a b : ℝ) (hp : 0 ≤ p)
    (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1) (hx : x=(1-p)*a+p*b) :
    |x-a| ≤ p := by
  rw [hx,abs_le]
  constructor <;> nlinarith [ha.1,ha.2,hb.1,hb.2]

theorem orbital_contrast {ι : Type*} (s : Finset ι) (p : ι → ℝ)
    (M : ℝ) (h : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ M)
    (hm : ∑ i ∈ s, p i=1) : 1-M ≤ 1-∑ i ∈ s, (p i)^2 := by
  have h1 : ∀ i ∈ s, (p i)^2 ≤ M * p i := by
    intro i hi
    nlinarith [(h i hi).1, (h i hi).2]
  have t := Finset.sum_le_sum h1
  rw [← Finset.mul_sum,hm,mul_one] at t
  linarith

theorem snapshot_margin (z a b : ℝ)
    (h : 1-4/35 ≤ z) (ha : a ≤ 0.00006) (hb : b ≤ 0.00006) :
    0.885 < z-a-b := by linarith

theorem velocity_channel (j u c : ℝ) :
    j*u - j*(1-c)*u = j*c*u := by ring

theorem mirror_estimate (x y : ℝ) : (x-y)^2 ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x+y)]

theorem mode_spacing (a b c n : ℝ) (ha : c ≤ a) (hb : c ≤ b)
    (hc : 0 ≤ c) (hn : 0 ≤ n) : 4*n*c^2 ≤ 4*n*a*b := by
  have h : c*c ≤ a*b := mul_le_mul ha hb hc (hc.trans ha)
  nlinarith [mul_le_mul_of_nonneg_left h hn]

theorem row_budget {ι : Type*} (s : Finset ι) (p : ι → ℝ)
    (m : ι → ι → ℝ) (b : ℝ) (hs : ∀ i ∈ s, ∀ j ∈ s, m i j=m j i)
    (hm : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ m i j)
    (hr : ∀ i ∈ s, ∑ j ∈ s, m i j ≤ b)
    (hp : ∑ i ∈ s, (p i)^2=1) :
    (∑ i ∈ s, ∑ j ∈ s, m i j*p i*p j) ≤ b := by
  have h : (∑ i ∈ s, ∑ j ∈ s, m i j*(p i)^2) ≤ b := by
    calc
      _ ≤ ∑ i ∈ s, b*(p i)^2 := by
        apply Finset.sum_le_sum
        intro i hi
        rw [← Finset.sum_mul]
        exact mul_le_mul_of_nonneg_right (hr i hi) (sq_nonneg _)
      _ = b := by rw [← Finset.mul_sum,hp,mul_one]
  have aux : (∑ i ∈ s, ∑ j ∈ s, m j i*(p j)^2) ≤ b := by
    rw [Finset.sum_comm]
    exact h
  have combine : (∑ i ∈ s, ∑ j ∈ s, m i j*p i*p j) ≤
      ∑ i ∈ s, ∑ j ∈ s, (m i j*(p i)^2+m j i*(p j)^2)/2 := by
    apply Finset.sum_le_sum
    intro i hi
    apply Finset.sum_le_sum
    intro j hj
    rw [hs j hj i hi]
    nlinarith [mul_nonneg (hm i hi j hj) (sq_nonneg (p i-p j))]
  simp_rw [← Finset.sum_div,Finset.sum_add_distrib] at combine
  linarith

theorem finite_hold (T b a e : ℝ) (ht : 0 < T)
    (h : 1-e ≤ 1-a+b/T) : T*(a-e) ≤ b := by
  have z : a-e ≤ b/T := by linarith
  rw [mul_comm]
  exact (le_div_iff₀ ht).mp z

theorem moving_margin (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ha : x ≤ 0.00058) (hb : y ≤ 4*27648/10^9) :
    (x+y)^2 < 4.8/10^7 := by
  have h := pow_le_pow_left₀ (show 0 ≤ x+y by linarith)
    (show x+y ≤ 0.00058+4*27648/10^9 by linarith) 2
  linarith

theorem current_factor (x y u v : ℝ) :
    2*(x*v-y*u)=(x-u)*(y+v)-(y-v)*(x+u) := by ring

theorem current_disk (x y u v : ℝ) :
    (2*(x*v-y*u))^2 ≤ ((x-u)^2+(y-v)^2)*((x+u)^2+(y+v)^2) := by
  nlinarith [sq_nonneg (x^2+y^2-u^2-v^2)]

theorem current_sum {ι : Type*} (s : Finset ι) (f g : ι → ℝ) :
    (∑ i ∈ s, f i*g i)^2 ≤ (∑ i ∈ s, (f i)^2)*(∑ i ∈ s, (g i)^2) := by
  have h : (∑ i ∈ s, ∑ j ∈ s, 2*(f i*g i)*(f j*g j)) ≤
      ∑ i ∈ s, ∑ j ∈ s, ((f i)^2*(g j)^2+(g i)^2*(f j)^2) := by
    apply Finset.sum_le_sum
    intro i _
    apply Finset.sum_le_sum
    intro j _
    nlinarith [sq_nonneg (f i*g j-f j*g i)]
  simp_rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul] at h
  rw [← Finset.mul_sum] at h
  nlinarith

theorem direct_impulse (A Q R J : ℝ) (hr : 0 < R) (hj : 0 < J)
    (hq : 0 ≤ Q) (ha : 0 ≤ A) (h : A ≤ J*√(Q*R)) :
    A^2/(J^2*R) ≤ Q := by
  have v := pow_le_pow_left₀ ha h 2
  rw [mul_pow,Real.sq_sqrt (mul_nonneg hq hr.le)] at v
  apply (div_le_iff₀ (by positivity : 0 < J^2*R)).mpr
  linarith

theorem gap_risk (D U a k p : ℝ) (ha : 0 < a) (hk : 0 < k)
    (h : p*(a/2)^2 ≤ D) (b : k*D ≤ 2*U) : p ≤ 8*U/(k*a^2) := by
  apply (le_div_iff₀ (by positivity : 0 < k*a^2)).mpr
  linarith [mul_le_mul_of_nonneg_left h hk.le]

theorem closed_frame {A : Type*} [Group A] (v w : A) :
    w*v=v ↔ w=1 := by
  constructor
  · intro h
    exact mul_right_cancel (h.trans (one_mul v).symm)
  · intro h
    rw [h,one_mul]

theorem fourth_projector {A : Type*} [Ring A] (w : A) (h : w^4=1) :
    w*(1+w+w^2+w^3) = 1+w+w^2+w^3 := by
  rw [mul_add,mul_add,mul_add,mul_one,← pow_succ',← pow_succ',h,← sq]
  ac_rfl

theorem loop_contrast (m : ℝ) (hm : 0 < m) :
    1/m-((1+0+0+0)/4)/m = 3/(4*m) := by
  field_simp
  ring

theorem weighted_speed (T E A J : ℝ) (ht : 0 < T)
    (h : A^2 ≤ E*(4*J*T-E)) :
    2*J-√(4*J^2-(A/T)^2) ≤ E/T := by
  apply energy_floor
  field_simp
  linarith

#print axioms cancel_edge
#print axioms common_products
#print axioms common_dynamics
#print axioms bond_positive
#print axioms bond_upper
#print axioms disk_speed
#print axioms speed_limit
#print axioms energy_floor
#print axioms position_bound
#print axioms delivery_speed
#print axioms axis_probability
#print axioms local_mean
#print axioms local_contrast
#print axioms common_flavor
#print axioms prefix_error
#print axioms orbital_contrast
#print axioms snapshot_margin
#print axioms velocity_channel
#print axioms mirror_estimate
#print axioms mode_spacing
#print axioms row_budget
#print axioms finite_hold
#print axioms moving_margin
#print axioms current_factor
#print axioms current_disk
#print axioms current_sum
#print axioms direct_impulse
#print axioms gap_risk
#print axioms closed_frame
#print axioms fourth_projector
#print axioms loop_contrast
#print axioms weighted_speed
end Transit
