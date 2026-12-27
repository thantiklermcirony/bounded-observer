import Mathlib.Tactic.Module
import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Tactic.Abel
import Mathlib.Tactic.GCongr
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record308
noncomputable section
set_option maxHeartbeats 1200000

section Access
variable {A : Type*} [Ring A]

/-- The inaccessible mode drops out of the double bracket. -/
theorem odd_cancel (b c d e E : A)
    (hc : E*e=e*E)
    (ha : c*(E*d-d*E)+(E*d-d*E)*c=0) :
    (b+c)*(E*(d+e)-(d+e)*E)+(E*(d+e)-(d+e)*E)*(b+c)
      = b*(E*d-d*E)+(E*d-d*E)*b := by
  rw [mul_add E d e, add_mul d e, hc, add_sub_add_right_eq_sub, add_mul, mul_add]
  calc
    _ = b*(E*d-d*E)+(E*d-d*E)*b+(c*(E*d-d*E)+(E*d-d*E)*c) := by abel
    _ = _ := by rw [ha, add_zero]

theorem double_bracket (a b E : A) (car : a*b+b*a=1) :
    a*(E*b-b*E)+(E*b-b*E)*a =
    a*E*b-E-b*E*a+b*a*E+E*b*a := by
  calc
    _ = a*E*b-(a*b+b*a)*E-b*E*a+b*a*E+E*b*a := by noncomm_ring
    _ = _ := by rw [car, one_mul]

theorem invisible_repeated (K U P : A) (h : K*P=P) (g : U*P=P)
    (n : ℕ) : (K*U)^n*P=P := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, mul_assoc, mul_assoc K U P, g, h, ih]

theorem erase_three (a b c : A) (h : a+b+c=1)
    (ab : a*b=0) (ac : a*c=0) (bc : b*c=0) :
    (1-a)*(1-b)*(1-c)=0 := by
  calc
    _ = 1-(a+b+c) + a*b + a*c + b*c - (a*b)*c := by noncomm_ring
    _ = 0 := by rw [h,ab,ac,bc]; simp

theorem rotate_product (P P₁ P₂ D : A) (h : D*P=P₁*D) (g : D*P₁=P₂*D) :
    P*D*P*D*P=P*P₁*P₂*D*D := by
  calc
    _ = P*(D*P)*D*P := by simp only [mul_assoc]
    _ = P*P₁*D*D*P := by rw [h]; simp only [mul_assoc]
    _ = P*P₁*D*(D*P) := by simp only [mul_assoc]
    _ = P*P₁*(D*P₁)*D := by rw [h]; simp only [mul_assoc]
    _ = _ := by rw [g]; simp only [mul_assoc]
end Access

theorem stream_norm (r p : ℕ → ℝ) (h : ∀ j, r (j+1) + p j = r j) (n : ℕ) :
    r n + ∑ j ∈ range n, p j = r 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    linarith [h n]

theorem stream_order (r p : ℕ → ℝ) (h : ∀ j, r (j+1) + p j = r j)
    (k : ∀ j, 0 ≤ p j) : Antitone r := by
  apply antitone_nat_of_succ_le
  intro n
  linarith [k n,h n]

theorem matched_gap (c p q a : ℝ) :
    (c+a*p)-(c+a*q)=a*(p-q) := by ring

theorem effect_contrast (x y : ℝ) (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1) :
    |x-y| ≤ 1 := by rw [abs_le]; constructor <;> linarith [hx.1,hx.2,hy.1,hy.2]

theorem pauli_bound (s e x y z : ℝ) (h : e=s^2)
    (u : x ≤ s) (v : y ≤ s) (w : z ≤ e) :
    (1+x+y+z)/4 ≤ (1+s)^2/4 := by nlinarith

theorem matched_equal (s e : ℝ) (h : e=s^2) :
    (1+s+s+e)/4=(1+s)^2/4 := by rw [h]; ring

theorem monotone_bell (a b : ℝ) (ha : 0 ≤ a) (h : a ≤ b) :
    (1+a)^2/4 ≤ (1+b)^2/4 := by nlinarith

theorem residual_cut (a r f : ℝ) (ha : 0 ≤ a) (hf : 1/2 ≤ f)
    (h : a^2+r=1) : f^2 ≤ (1+a)^2/4 ↔ r ≤ 4*(f-f^2) := by
  have eq : r ≤ 4*(f-f^2) ↔ (2*f-1)^2 ≤ a^2 := by constructor <;> intro z <;> nlinarith
  rw [eq]
  have L : f^2 ≤ (1+a)^2/4 ↔ 2*f ≤ 1+a := by
    constructor
    · intro u
      by_contra! v
      nlinarith
    · intro u; nlinarith
  rw [L]
  constructor
  · intro u
    nlinarith
  · intro u
    by_contra! v
    nlinarith

theorem twin_limit (a : ℝ) (h : 2*a^2 ≤ 1) :
    (1+a)^2/4 < 729/1000 := by nlinarith

theorem triple_limit (a : ℝ) (h : 3*a^2 ≤ 1) :
    (1+a)^2/4 < 623/1000 := by nlinarith

/-- Triangle-inequality part of a controlled reference comparison. -/
theorem accumulated (D : ℕ → ℝ) (h : D 0 = 0) (a : ℝ)
    (step : ∀ n, D (n+1) ≤ D n+a) (n : ℕ) : D n ≤ n*a := by
  induction n with
  | zero => simp [h]
  | succ n ih =>
    rw [Nat.cast_succ, add_mul, one_mul]
    linarith [step n]

theorem minimum_ticks (D : ℕ → ℝ) (h : D 0 = 0) (a : ℝ)
    (step : ∀ n, D (n+1) ≤ D n+a) (n : ℕ) (x y : ℝ)
    (test : x ≤ y+D n) : x-y ≤ n*a := by
  linarith [accumulated D h a step n]

theorem three_pole_numerator (s : ℂ) :
    (s-Complex.I)*(s+Complex.I)+s*(s+Complex.I)+s*(s-Complex.I)=3*s^2+1 := by
  linear_combination -Complex.I_sq

theorem simple_root (s : ℂ) (h : 3*s^2+1=0) :
    6*s=9*s*(s^2+1) := by
  linear_combination -3*s*h

theorem decay_constant (t N : ℝ) (h : 9*t+N/2=0) :
    2*t = -N/9 := by linarith

theorem control_product {A : Type*} [Ring A] (X Y : A) (n : ℕ) :
    X^(n+1)-Y^(n+1)=X^n*(X-Y)+(X^n-Y^n)*Y := by
  rw [pow_succ, pow_succ]
  noncomm_ring

theorem product_error (x y t : ℝ) :
    1+x+y+x*y+t ≤ (1+x)*(1+y)*(1+t) ↔ 0 ≤ (x+y+x*y)*t := by
  constructor <;> intro h <;> linarith

theorem joint_cost {ι : Type*} (S : Finset ι) (x h : ι → ℝ)
    (N B E : ℝ) (budget : E ≤ N-∑ i ∈ S, x i)
    (conditional : B-E ≤ ∑ i ∈ S, (h i-x i)) :
    ∑ i ∈ S, (2*x i-h i) ≤ N-B := by
  rw [sum_sub_distrib, ← mul_sum]
  rw [sum_sub_distrib] at conditional
  linarith

theorem threshold_fill {ι : Type*} (S : Finset ι) (w b : ι → ℝ)
    (c U : ℝ) (norm : ∑ i ∈ S, b i = 1)
    (cap : ∀ i ∈ S, 0 ≤ b i ∧ b i ≤ U) :
    c-U*(∑ i ∈ S, max (c-w i) 0) ≤ ∑ i ∈ S, w i*b i := by
  have a : ∑ i ∈ S, (c*b i-U*max (c-w i) 0) ≤ ∑ i ∈ S, w i*b i := by
    apply sum_le_sum
    intro i hi
    obtain ⟨u,v⟩ := cap i hi
    rcases le_total (w i) c with g|g
    · rw [max_eq_left (sub_nonneg.mpr g)]
      nlinarith
    · rw [max_eq_right (sub_nonpos.mpr g)]
      nlinarith
  rwa [sum_sub_distrib, ← mul_sum, ← mul_sum, norm, mul_one] at a

theorem drift_three (r d : ℝ) (hr : 0 ≤ r) (h : 92786/100000 ≤ r^2)
    (e : d ≤ 403070*(2*3/100000000:ℝ)+30000*(1/10000000:ℝ)) :
    9/10 < (r-d/2)^2 := by
  have a : 963/1000 ≤ r := by by_contra! k; nlinarith
  nlinarith

theorem drift_every (r d : ℝ) (hr : 0 ≤ r) (h : r^2 ≤ 623/1000)
    (hd : 0 ≤ d) (e : d ≤ 403070*(2*3/100000000+1/10000000:ℝ)) :
    (r+d/2)^2 < 68/100 := by
  have a : r ≤ 79/100 := by nlinarith
  nlinarith

theorem frequency_band (u v k t w : ℝ) (hv : 0 < v)
    (hk : 0 < k) (hw : 0 < w)
    (lag : t < v*k) (h : w=t-v*k*u) : u < 1 := by
  by_contra! big
  have e := mul_le_mul_of_nonneg_left big (mul_pos hv hk).le
  nlinarith

theorem passes_reader (u v c : ℝ) (hu : 0 < u) (hv : u < 1)
    (hc : 0 < c) (h : c < v) : -v < u*c-v ∧ u*c-v < 0 := by
  constructor <;> nlinarith

theorem common_pair (p q : ℝ) (h : p+q ≤ 5/4) : min p q ≤ 5/8 := by
  rcases le_total p q with k|k
  · rw [min_eq_left k]; linarith
  · rw [min_eq_right k]; linarith

theorem independent_pair (p q : ℝ) (h : 4*(p+q) ≤ 6) : min p q ≤ 3/4 := by
  rcases le_total p q with k|k
  · rw [min_eq_left k]; linarith
  · rw [min_eq_right k]; linarith

theorem positive_feedback_root (m t f z : ℝ) (h₁ : 0 < t) (h₂ : 0 < z)
    (h₃ : 0 < f) (p : m*t=1-f)
    (key : f/(f+z)+m*t/(t+z)=1) :
    z^2-(m-1)*t*z=f*(1-f) := by
  field_simp at key
  linear_combination -key + f*p

end

#print axioms odd_cancel
#print axioms double_bracket
#print axioms invisible_repeated
#print axioms erase_three
#print axioms rotate_product
#print axioms stream_norm
#print axioms stream_order
#print axioms matched_gap
#print axioms effect_contrast
#print axioms pauli_bound
#print axioms matched_equal
#print axioms monotone_bell
#print axioms residual_cut
#print axioms twin_limit
#print axioms triple_limit
#print axioms accumulated
#print axioms minimum_ticks
#print axioms three_pole_numerator
#print axioms simple_root
#print axioms decay_constant
#print axioms control_product
#print axioms product_error
#print axioms joint_cost
#print axioms threshold_fill
#print axioms drift_three
#print axioms drift_every
#print axioms frequency_band
#print axioms passes_reader
#print axioms common_pair
#print axioms independent_pair
#print axioms positive_feedback_root
end Record308
