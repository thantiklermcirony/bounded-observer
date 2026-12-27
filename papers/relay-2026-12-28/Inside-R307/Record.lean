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
namespace Record307
noncomputable section
set_option maxHeartbeats 1200000

section allocation
variable {ι : Type*} (s : Finset ι) (p b : ι → ℝ)

theorem cutoff (x y c : ℝ) (h : 0 ≤ y) (k : y ≤ 1) :
    x*y ≤ max (x-c) 0 + c*y := by
  rcases le_total x c with a|a
  · rw [max_eq_right (sub_nonpos.mpr a)]
    nlinarith
  · rw [max_eq_left (sub_nonneg.mpr a)]
    nlinarith

theorem spectrum (c B : ℝ) (hc : 0 ≤ c)
    (hb : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ 1) (budget : ∑ i ∈ s, b i ≤ B) :
    ∑ i ∈ s, p i*b i ≤ (∑ i ∈ s, max (p i-c) 0) + c*B := by
  calc
    _ ≤ ∑ i ∈ s, (max (p i-c) 0 + c*b i) :=
      sum_le_sum fun i hi => cutoff _ _ _ (hb i hi).1 (hb i hi).2
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left budget hc)

theorem flat (a B : ℝ) (ha : 0 ≤ a) (hp : ∀ i ∈ s, p i ≤ a)
    (hb : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ 1) (budget : ∑ i ∈ s, b i ≤ B) :
    ∑ i ∈ s, p i*b i ≤ a*B := by
  have e : (∑ i ∈ s, max (p i-a) 0) = 0 :=
    sum_eq_zero fun i hi => max_eq_right (sub_nonpos.mpr (hp i hi))
  simpa only [e, zero_add] using spectrum s p b a B ha hb budget

theorem realCS :
    (∑ i ∈ s, p i*b i)^2 ≤ (∑ i ∈ s, (p i)^2)*(∑ i ∈ s, (b i)^2) := by
  have h : 0 ≤ ∑ i ∈ s, ∑ j ∈ s, (p i*b j-p j*b i)^2 :=
    sum_nonneg fun _ _ => sum_nonneg fun _ _ => sq_nonneg _
  have key (i j : ι) : (p i*b j-p j*b i)^2 =
      (p i)^2*(b j)^2 + (b i)^2*(p j)^2 - 2*(p i*b i)*(p j*b j) := by ring
  simp_rw [key, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul, ← mul_sum] at h
  nlinarith

theorem purity (B : ℝ) (hb : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ 1)
    (budget : ∑ i ∈ s, b i ≤ B) :
    (∑ i ∈ s, p i*b i)^2 ≤ (∑ i ∈ s, (p i)^2)*B := by
  apply (realCS s p b).trans
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun _ _ => sq_nonneg _)
  apply le_trans _ budget
  exact sum_le_sum fun i hi => by
    obtain ⟨u,v⟩ := hb i hi
    nlinarith

theorem purity_ninety (d h : ℝ) (hd : 0 < d)
    (hb : ∀ i ∈ s, 0 ≤ b i ∧ b i ≤ 1)
    (budget : ∑ i ∈ s, b i ≤ h/d) (pass : 9/10 ≤ ∑ i ∈ s, p i*b i) :
    81*d ≤ 100*h*(∑ i ∈ s, (p i)^2) := by
  have key := purity s p b _ hb budget
  rw [← mul_div_assoc, le_div_iff₀ hd] at key
  have a : 81/100 ≤ (∑ i ∈ s, p i*b i)^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_right a hd.le]
end allocation

theorem purity_classical (p : ℝ) :
    (1-p)^2 + p^2 = 1-2*p*(1-p) := by ring

theorem occupation_limit (x p : ℝ) (hp : p ≤ 1931/10000)
    (h : x ≤ 1/2 + Real.sqrt (p*(1-p))) (hn : 0 ≤ p) : x < 9/10 := by
  have e := Real.sq_sqrt (show 0 ≤ p*(1-p) by nlinarith)
  nlinarith

theorem diagonal_loss (x p : ℝ) (hl : 544/10000 ≤ p) (hu : p ≤ 11/100)
    (h : x ≤ (1-p)^2+p^2) : x < 898/1000 := by nlinarith

theorem threshold_odd (n : ℕ) : 2*(n+1)+1=(2*n+1)+2 := by ring
theorem threshold_even (n : ℕ) : 2*(n+1)+1=2*n+3 := by ring

theorem even_excluded (p x : ℝ) (h : x^2 ≤ p) (g : p ≤ 79038/100000) :
    x < 9/10 := by nlinarith

theorem odd_included (a p : ℝ) (h : 93279946/100000000 ≤ a)
    (k : (1+3*a^2)/4 ≤ p) : 902586/1000000 < p := by nlinarith

theorem spherical_count (p q fail : ℝ) (h : p ≤ 79922/1000000000)
    (k : q ≤ 372/10000000000000000) (u : fail ≤ 462*p + 330*q) :
    fail < 37/1000 := by linarith

theorem incompatible_cap (v : ℝ) (h : v ≤ 87325110/100000000)
    (k : 8732998/10000000 ≤ v) : False := by linarith


theorem four_weight_identity (p q r s : ℝ) :
    p*(p-q)+q*(q-p)+r*(r-s)+s*(s-r)=(p-q)^2+(r-s)^2 := by ring

theorem unique_peak (a b c d p q r s gap : ℝ)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (tot : a+b+c+d=1) (hq : q ≤ p-gap) (hr : r ≤ p-gap) (hs : s ≤ p-gap) :
    gap*(1-a) ≤ p-(a*p+b*q+c*r+d*s) := by
  have balance : a=1-b-c-d := by linarith
  rw [balance]
  nlinarith [mul_le_mul_of_nonneg_left hq hb,
    mul_le_mul_of_nonneg_left hr hc, mul_le_mul_of_nonneg_left hs hd]

theorem exact_tags (a gap : ℝ) (ha : a ≤ 1) (hg : 0 < gap)
    (test : gap*(1-a) ≤ 0) : a=1 := by nlinarith

theorem three_tags (x y z : ℝ) : (x+y+z)^2 ≤ 3*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (x-y), sq_nonneg (y-z), sq_nonneg (z-x)]

theorem tag_budget (a : ℝ) (h : 14/15*(1-a) ≤ 1/100) :
    277/280 ≤ a := by linarith

theorem gram_overlap (a b : ℂ) (h : (1-a)*b=0) (k : b ≠ 0) : a=1 := by
  exact (sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right k)).symm

theorem bell_scalar_bound (f g : ℝ) (h : g ≤ 3/4-f/2 ∨ (g - (3/4-f/2))^2 ≤ 3/4*f*(1-f))
    (k : 95/100 ≤ f) : g < 464/1000 := by
  rcases h with h|h
  · linarith
  by_contra! m
  nlinarith [mul_nonneg (sub_nonneg.mpr k) (sub_nonneg.mpr m)]

theorem angle_shared (p q a b : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (x : 95/100 ≤ p^2) (y : 95/100 ≤ q^2)
    (h : a^2 ≤ 1-p^2) (k : b^2 ≤ 1-q^2) :
    9/10 ≤ p*q-a*b := by
  have g : 95/100 ≤ p*q := by
    rcases le_total p q with u|u <;> nlinarith
  nlinarith [sq_nonneg (a-b)]

theorem commutator_floor (c eps : ℝ) (h : 9/10 ≤ c)
    (g : c^2 ≤ 1/4 + 9/16*eps) : 224/225 ≤ eps := by nlinarith

theorem separated_crowd (n d f : ℝ) (hd : 0 < d)
    (h : n*f ≤ 1+(n-1)/d) : d*n*f ≤ d+n-1 := by
  have s : n*f-1 ≤ (n-1)/d := by linarith
  rw [le_div_iff₀ hd] at s
  linarith

theorem product_compression {R : Type*} [Ring R] (P V B : R)
    (zero : P*V*P=0) : P*(V*B)*P = P*V*(B*P-P*B) := by
  rw [mul_sub, ← mul_assoc (P*V) P, zero, zero_mul, sub_zero]
  simp only [mul_assoc]

theorem quarter_sandwich {R : Type*} [Ring R] (P Q : R)
    (hp : P*P=P) (h : 4*(P*Q*P)=P) : 4*(P*(1-Q)*P)=3*P := by
  have e : 4*(P*(1-Q)*P)=4*(P*P)-4*(P*Q*P) := by noncomm_ring
  rw [e,h]
  rw [hp]
  noncomm_ring

theorem bell_range_identity (a b x : ℝ) (ha : a^2=x) (hb : b^2=1-x) :
    ((a+Real.sqrt 3*b)/2)^2 = (3/4-x/2)+Real.sqrt 3*a*b/2 := by
  have hs : (Real.sqrt 3)^2=3 := Real.sq_sqrt (by norm_num)
  calc
    _ = a^2/4+(Real.sqrt 3)^2*b^2/4+Real.sqrt 3*a*b/2 := by ring
    _ = _ := by rw [ha,hb,hs]; ring

theorem weight_sum {ι : Type*} (s : Finset ι) (x : ι → ℝ) :
    (∑ i ∈ s, x i)^2 ≤ (s.card:ℝ)*(∑ i ∈ s, (x i)^2) := by
  simpa using realCS s (fun _ => 1) x

theorem projection_error (a b r : ℝ) (h : 0 ≤ b) (k : b ≤ a)
    (e : a^2-b^2 ≤ r) : (a-b)^2 ≤ r := by nlinarith

end

#print axioms cutoff
#print axioms spectrum
#print axioms flat
#print axioms realCS
#print axioms purity
#print axioms purity_ninety
#print axioms purity_classical
#print axioms occupation_limit
#print axioms diagonal_loss
#print axioms threshold_odd
#print axioms threshold_even
#print axioms even_excluded
#print axioms odd_included
#print axioms spherical_count
#print axioms incompatible_cap
#print axioms four_weight_identity
#print axioms unique_peak
#print axioms exact_tags
#print axioms three_tags
#print axioms tag_budget
#print axioms gram_overlap
#print axioms bell_scalar_bound
#print axioms angle_shared
#print axioms commutator_floor
#print axioms separated_crowd
#print axioms product_compression
#print axioms quarter_sandwich
#print axioms bell_range_identity
#print axioms weight_sum
#print axioms projection_error
end Record307
