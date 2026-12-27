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
namespace Record306
noncomputable section
set_option maxHeartbeats 1200000

variable {I J : Type} [Fintype I] [Fintype J]

-- Combinatorics and a decision averaged over fragments.
theorem fragment_total (m n k : ℕ) (h : m ≤ n) :
    ∑ ij ∈ antidiagonal k, m.choose ij.1 * (n-m).choose ij.2 = n.choose k := by
  rw [← Nat.add_choose_eq, Nat.add_sub_of_le h]

theorem fragment_norm (m n k : ℕ) (h : m ≤ n) (g : k ≤ n) :
    ∑ ij ∈ antidiagonal k,
       ((m.choose ij.1 * (n-m).choose ij.2 : ℕ) : ℝ) / (n.choose k : ℝ) = 1 := by
  rw [← Finset.sum_div, ← Nat.cast_sum, fragment_total m n k h]
  exact div_self (by exact_mod_cast (Nat.choose_pos g).ne')

theorem sector_average (p : I → ℝ) (u : J → I → ℝ)
    (score : ℝ) (h : ∀ i, ∑ j, u j i = score)
    (hp : ∑ i, p i = 1) : (∑ j, ∑ i, p i*u j i) = score := by
  rw [Finset.sum_comm]
  simp only [← Finset.mul_sum, h, ← Finset.sum_mul, hp, one_mul]

theorem decision_witness [Nonempty I] (p u : I → ℝ) (v : ℝ)
    (hp : ∑ i, p i = 1) (hn : ∀ i, 0 < p i) (hu : ∑ i, p i*u i = v) :
    ∃ i, v ≤ u i := by
  by_contra! h
  have hl : ∑ i, p i*u i < ∑ i, p i*v := Finset.sum_lt_sum_of_nonempty
    univ_nonempty (fun i _ => mul_lt_mul_of_pos_left (h i) (hn i))
  rw [hu, ← Finset.sum_mul, hp, one_mul] at hl
  exact lt_irrefl _ hl

theorem challenge_witness [Nonempty I] (p u : I → ℝ) (v : ℝ)
    (hp : ∑ i, p i = 1) (hn : ∀ i, 0 < p i) (hu : ∑ i, p i*u i = v) :
    ∃ i, u i ≤ v := by
  obtain ⟨i, hi⟩ := decision_witness p (fun i => -u i) (-v) hp hn (by
    simp only [mul_neg, Finset.sum_neg_distrib, hu])
  exact ⟨i, by linarith⟩

theorem no_better_processing (p u : I → ℝ) (v : ℝ) (hp : ∑ i, p i = 1)
    (hn : ∀ i, 0 ≤ p i) (hu : ∀ i, u i ≤ v) : ∑ i, p i*u i ≤ v := by
  calc
    _ ≤ ∑ i, p i*v := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hu i) (hn i)
    _ = v := by rw [← Finset.sum_mul, hp, one_mul]

theorem payoff_order (p : I → ℝ) (q : I → J → ℝ) (u : I → J → ℝ) :
    (∑ i, p i * ∑ j, q i j * u i j) = ∑ j, ∑ i, p i*q i j*u i j := by
  simp only [Finset.mul_sum, mul_assoc]
  rw [Finset.sum_comm]

theorem no_hit_one (n m : ℕ) (hn : 0 < n) (hm : m ≤ n) :
    1 - (((n-m).choose 1 : ℕ) : ℝ) / (n.choose 1 : ℝ) = (m : ℝ) / n := by
  simp only [Nat.choose_one_right, Nat.cast_sub hm]
  have np : (0 : ℝ) < n := by exact_mod_cast hn
  field_simp
  ring

theorem exposure_bound (q f y : ℝ) (hf : f ≤ 1) (hq : q ≤ 1) :
    q*y+(1-q)*f ≤ 1-q*(1-y) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr hf)]

theorem switch_test (q f a b : ℝ) (h : a < f) :
    b < q*f+(1-q)*a ↔ (b-a)/(f-a) < q := by
  rw [div_lt_iff₀ (sub_pos.mpr h)]
  constructor <;> intro g <;> nlinarith

theorem slope_identity (q f a b : ℝ) :
    q*f+(1-q)*a-b = (f-b)-(1-q)*(f-a) := by ring

theorem no_gain (p : I → ℝ) (h : ∑ i, p i = 1) (hn : ∀ i, 0 ≤ p i)
    (H F : I → J → ℝ) (v : ℝ) (hu : ∀ i, ∑ j, H i j*F i j ≤ v) :
    ∑ j, ∑ i, p i*H i j*F i j ≤ v := by
  rw [← payoff_order]
  exact no_better_processing p _ v h hn hu

-- Quantitative endpoint stability and a strictly positive finite gain.
theorem rotated_trace (r t s a : ℝ) (h : 0 ≤ t) (hs : 0 ≤ s)
    (ht : t^2 = r^2 + a^2) :
    (s+r)^2+a^2 ≤ (s+t)^2 := by
  have le : r ≤ t := by nlinarith [sq_nonneg a]
  nlinarith [mul_le_mul_of_nonneg_left le hs]

theorem norm_stable (x y a b c d : ℝ) (u : a^2+b^2=1) (v : c^2+d^2=1)
    (h : x=1-((a+c)/2)^2-((b+d)/2)^2) (k : y=(a-c)^2+(b-d)^2) :
    y=4*x := by nlinarith

theorem support_loss (x y u e : ℝ) (hx : 0.95 ≤ x)
    (hu : 0 ≤ u) (hy : x+0.0011*u ≤ y) (he : y^2-x^2 ≤ e) :
    0.002*u ≤ e := by
  have : (x+0.0011*u)^2 ≤ y^2 := pow_le_pow_left₀ (by linarith) hy 2
  nlinarith [mul_le_mul_of_nonneg_right hx hu, sq_nonneg u]

theorem endpoint_constant (e s r a : ℝ) (he : 0 ≤ e) (hs : s^2 ≤ 500*e^2)
    (hr : 0.28*r ≤ e) (ha : a ≤ 3*s+r) : a ≤ 80*e := by
  have h : s ≤ 23*e := by nlinarith [sq_nonneg e]
  linarith

theorem combined_risk (w q x f g l r : ℝ)
    (hw : 0 ≤ w) (hq : 0 ≤ q)
    (hf : l+x^2 ≤ f) (hg : r-160*x ≤ g) :
    w*l+q*r+(w*x^2-160*q*x) ≤ w*f+q*g := by
  nlinarith [mul_le_mul_of_nonneg_left hf hw, mul_le_mul_of_nonneg_left hg hq]

theorem square_penalty (w q x : ℝ) (hw : 0 < w) :
    -(6400*q^2/w) ≤ w*x^2-160*q*x := by
  rw [neg_le, le_div_iff₀ hw]
  nlinarith [sq_nonneg (w*x-80*q)]

theorem uniform_lift (s a b e f g r l : ℝ)
    (hs : 0 ≤ s) (ht : s < 1) (ha : 0 ≤ a) (hb : 0 < b)
    (hf : l+e^2 ≤ f) (hg : r-160*e ≤ g) :
    (1-s)*b*l+s*a*r-6400*(s*a)^2/((1-s)*b) ≤ (1-s)*b*f+s*a*g := by
  have hw := mul_pos (sub_pos.mpr ht) hb
  have hu := combined_risk _ _ _ _ _ _ _ hw.le (mul_nonneg hs ha) hf hg
  linarith [square_penalty _ (s*a) e hw]

theorem active_cross (a b f u v : ℝ) (hf : a < f) (hu : u+v=1)
    (h : b=u*f+v*a) : (b-a)/(f-a)=u := by
  rw [div_eq_iff (sub_ne_zero.mpr hf.ne')]
  nlinarith [congrArg (fun x => x*a) hu]

theorem cancel_exposure (s x y d k : ℝ) (h : (1-s)*x+s*y=0) :
    (1-s)*(d+k*x)^2+s*(d+k*y)^2 =
    d^2+k^2*((1-s)*x^2+s*y^2) := by
  linear_combination 2*d*k*h

theorem pair_cauchy (a b x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a*x+b*y)^2 ≤ (a+b)*(a*x^2+b*y^2) := by
  nlinarith [mul_nonneg (mul_nonneg ha hb) (sq_nonneg (x-y))]

theorem near_threshold : (0.35714223:ℝ) < 5/14 ∧ (9:ℝ)/14 < 0.64285777 := by norm_num

theorem slope_five (x y z : ℝ) (h : 0.99484150566 ≤ x)
    (g : 0.87438455265 ≤ y) (k : z ≤ 0.91740481667) :
    (7.6:ℝ)/10^8 < (5*x+9*y)/14-z := by linarith

theorem finite_five :
    let s : ℝ := 3/10^11
    let a : ℝ := 5/14
    let b : ℝ := 10/14
    1/10^18 < s*(7.6/10^8)-6400*(s*a)^2/((1-s)*b)-2*165*(1/500)^8 := by
  norm_num

theorem thin_test (r : ℝ) (g : r ≤ 1)
    (hn : 9/14 ≤ (1-r)^9) : r < 1/20 := by
  by_contra! k
  have hm : (1-r)^9 ≤ (19/20:ℝ)^9 :=
    pow_le_pow_left₀ (by linarith) (by linarith) 9
  linarith

theorem distinct_receipts (x y : ℝ) (h : x ≤ 0.62943) (g : 0.64285 ≤ y) :
    x < 0.635 ∧ 0.635 < y := by constructor <;> linarith

theorem gain_from_cover (x y : ℝ) (hx : 0.9245 < x) (hy : y < 0.917405) :
    0.007095 < x-y := by linarith

theorem deficit_from_access (x y : ℝ) (hx : x < 0.9250) (hy : 0.950612 ≤ y) :
    0.025612 < y-x := by linarith

theorem two_outcomes (x y : ℝ) (h : x+y=1) :
    (x^2+y^2+2*x*y)=1 := by nlinarith [congrArg (fun t => t^2) h]

-- A permutation preserving all multiplicities can cancel an amplitude sum.
theorem shifted_sum {K : Type} [Field K] (p : Equiv.Perm I) (v : I → K) (w : K)
    (shift : ∀ i, v (p i) = w * v i) (hw : w ≠ 1) : ∑ i, v i = 0 := by
  have h : (∑ i, v i) = w * ∑ i, v i := by
    calc
      _ = ∑ i, v (p i) := (Equiv.sum_comp p v).symm
      _ = w * ∑ i, v i := by simp only [shift, Finset.mul_sum]
  have prod : (w-1)*(∑ i, v i) = 0 := by
    rw [sub_mul, one_mul, ← h, sub_self]
  exact (mul_eq_zero.mp prod).resolve_left (sub_ne_zero.mpr hw)

theorem pair_penalty (n r q : ℝ) (hn : 0 < n)
    (gap : n/2 * q ≤ (n*(n-1)/2)*r) : q ≤ (n-1)*r := by
  apply le_of_mul_le_mul_left _ hn
  linarith

theorem four_site_success :
    ((1/4:ℝ)+3/4+1/2)/2=3/4 ∧ ((1/4:ℝ)+3/4+1/2+1/2)/2=1 := by norm_num

theorem pair_frequency : (5:ℝ)/6*(3/8)=5/16 := by norm_num

theorem independent_trials :
    (11/16:ℝ)^13 < 1/100 ∧ (1:ℝ)/100 < (11/16:ℝ)^12 := by norm_num

theorem phase_ambiguity (v : ℝ) (hv : v ≤ 0.512) :
    1/14+(13/14)*v < 0.547 := by linarith

end

#print axioms fragment_total
#print axioms fragment_norm
#print axioms sector_average
#print axioms decision_witness
#print axioms challenge_witness
#print axioms no_better_processing
#print axioms payoff_order
#print axioms no_hit_one
#print axioms exposure_bound
#print axioms switch_test
#print axioms slope_identity
#print axioms no_gain
#print axioms rotated_trace
#print axioms norm_stable
#print axioms support_loss
#print axioms endpoint_constant
#print axioms combined_risk
#print axioms square_penalty
#print axioms uniform_lift
#print axioms active_cross
#print axioms cancel_exposure
#print axioms pair_cauchy
#print axioms near_threshold
#print axioms slope_five
#print axioms finite_five
#print axioms thin_test
#print axioms distinct_receipts
#print axioms gain_from_cover
#print axioms deficit_from_access
#print axioms two_outcomes
#print axioms shifted_sum
#print axioms pair_penalty
#print axioms four_site_success
#print axioms pair_frequency
#print axioms independent_trials
#print axioms phase_ambiguity
end Record306
