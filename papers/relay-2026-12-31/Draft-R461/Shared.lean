import Mathlib

/-! R461. Selected finite inequalities and witnesses. See Formal.md. -/
noncomputable section
namespace Shared461
open Finset

/-- A comparison in which the same randomly chosen local filter is run
independently on both sides. p is double success and s is single success. -/
theorem dilution (b c p s x y z : ℝ) (hb : 0 ≤ b) (hp : 0 ≤ p) (hs : 0 < s)
    (both : x ≤ c*p) (cross : y ≤ c*s) (idle : z ≤ 1)
    (floor : ∀ t : ℝ, 0 ≤ t →
      b*(p+2*t*s+t^2) ≤ x+2*t*y+t^2*z) : b ≤ c := by
  by_contra! h
  let t := (b-c)*s
  have ht : 0 < t := mul_pos (sub_pos.mpr h) hs
  have h1 := mul_le_mul_of_nonneg_left cross (show 0 ≤ 2*t by positivity)
  have h2 := mul_le_mul_of_nonneg_left idle (sq_nonneg t)
  have h3 := mul_nonneg (sub_pos.mpr h).le hp
  have h4 := mul_nonneg hb (sq_nonneg t)
  have eq : b*(2*t*s)-c*(2*t*s)=2*t^2 := by unfold t; ring
  linarith [floor t ht.le, sq_pos_of_pos ht]

theorem budget (C b : ℝ) (hC : 0 < C) (h : b ≤ 1/C) :
    C*b ≤ 1 := by
  rw [mul_comm]
  exact (le_div_iff₀ hC).mp h

theorem combine {α : Type} (s : Finset α) (x y : α → ℝ)
    (cap : ∀ i ∈ s, x i ≤ y i) (total : ∑ i ∈ s, y i ≤ 1) :
    ∑ i ∈ s, x i ≤ 1 :=
  (Finset.sum_le_sum cap).trans total

theorem rowCost (a l : ℕ) :
    min a l = (if a ≤ l then a else 0) + (if a ≤ l then 0 else l) := by
  split <;> omega

theorem oneLong {α : Type} (s : Finset α) (r l : α → ℕ)
    (hr : ∀ i ∈ s, 0 < r i)
    (h : (∑ i ∈ s, min (r i) (l i)) < ∑ i ∈ s, l i) :
    1 ≤ ∑ i ∈ s, if r i ≤ l i then r i else 0 := by
  by_contra! g
  have h0 : ∀ i ∈ s, l i < r i := by
    intro i hi
    have c := Finset.single_le_sum (f:=fun j => if r j ≤ l j then r j else 0)
      (fun j _ => Nat.zero_le _) hi
    have rd := hr i hi
    split at c <;> omega
  have eq := Finset.sum_congr (s₁:=s) (s₂:=s) rfl
     (f:=fun i => min (r i) (l i)) (g:=l) (fun i hi => min_eq_right (h0 i hi).le)
  exact (ne_of_lt h) eq

theorem pairStep (m D : ℝ) (h : 2 ≤ D) (hm : D ≤ m) :
    (m-D+1)*(m-D) ≤ m*(m-1) - m*Real.sqrt (D^2-1)/2 := by
  have ht : 0 ≤ D^2-1 := by nlinarith
  have he := Real.sq_sqrt ht
  have hz := Real.sqrt_nonneg (D^2-1)
  have hu : Real.sqrt (D^2-1) ≤ 2*(D-1) := by nlinarith
  have a := mul_le_mul_of_nonneg_left hu (show 0 ≤ m by linarith)
  have b := mul_nonneg (show 0 ≤ D-1 by linarith) (sub_nonneg.mpr hm)
  linarith

theorem pairExact (N e d : ℝ) (h : 2 ≤ d-e) (hn : d ≤ N) :
    (N-d+1)*(N-d) ≤ (N-e)*(N-e-1) - (N-e)*Real.sqrt ((d-e)^2-1)/2 := by
  have g := pairStep (N-e) (d-e) h (by linarith)
  linarith

theorem allOrders (g d : ℝ) (hg : 1 ≤ g) (h : g ≤ d) :
    d-g+4*Real.sqrt (g^2-1) ≤ 4*Real.sqrt (d^2-1) := by
  have a := Real.sq_sqrt (show 0 ≤ g^2-1 by nlinarith)
  have b := Real.sq_sqrt (show 0 ≤ d^2-1 by nlinarith)
  have c := Real.sqrt_nonneg (g^2-1)
  have v := Real.sqrt_nonneg (d^2-1)
  have u : Real.sqrt (g^2-1) ≤ g := by nlinarith
  have m := mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr u)
  have l : d-g+Real.sqrt (g^2-1) ≤ Real.sqrt (d^2-1) := by nlinarith
  linarith

theorem meanVariance (N : ℕ) (v c : ℝ) (hN : 1 < N)
    (var : 0 ≤ N*v + (N:ℝ)*(N-1:ℝ)*c) :
    -v/((N:ℝ)-1) ≤ c := by
  have n : (1:ℝ) < N := by exact_mod_cast hN
  rw [div_le_iff₀ (by linarith)]
  apply le_of_mul_le_mul_left _ (show (0:ℝ) < N by linarith)
  linarith


theorem twoLevels (a d u v : ℝ) :
    (a+d)^2 ≤ 2*(a^2+d^2+2*(u^2+v^2)) := by
  nlinarith [sq_nonneg (a-d), sq_nonneg u, sq_nonneg v]

theorem wordWeights (j : ℕ) (hj : j ≤ 6) :
    0 ≤ 15 * (3:ℤ)^(6-j) + (-1:ℤ)^j * 5^(6-j) := by
  interval_cases j <;> norm_num

theorem mixtureSign (p : ℝ) (hp : 0 ≤ p) :
    0 ≤ p^3 - p^2/2 + p/16 := by
  convert mul_nonneg hp (sq_nonneg (p-1/4)) using 1
  ring

theorem sixMoment :
    (7:ℚ)/512 - (1/16)/2 + (7/32)/16 = -1/256 := by norm_num

theorem afterOne :
    (1 + ((49:ℚ)/16 - 28*(2/7) + 4)/25)/2 = 77/160 := by norm_num

theorem matchQuadratic (x y z : ℝ) :
    0 ≤ 77*x^2 + 3*y^2 + 6*z^2 + 6*x*y + 22*x*z + 8*y*z := by
  have h : 0 ≤ 6*(z+2/3*y+11/6*x)^2 + 1/3*(y-13*x)^2 + 1/2*x^2 := by positivity
  linarith

theorem thirdQuadratic (x y z : ℝ) :
    0 ≤ 11*x^2 + 11*y^2 + 5*z^2 + 8*x*y + 12*x*z + 12*y*z := by
  have h : 0 ≤ 5*(z+6/5*(x+y))^2 + 7/2*(x-y)^2 + 3/10*(x+y)^2 := by positivity
  linarith

theorem motzkin (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    0 ≤ x^2*y + x*y^2 + z^3 - 3*x*y*z := by
  let w := Real.sqrt (x*y)
  have hw : 0 ≤ w := Real.sqrt_nonneg _
  have h2 : w^2 = x*y := Real.sq_sqrt (by positivity)
  have h3 : 0 ≤ x+y-2*w := by
    by_contra! h
    have h4 := mul_neg_of_neg_of_pos h (show 0 < x+y+2*w by linarith)
    nlinarith [sq_nonneg (x-y)]
  have h5 := mul_nonneg (mul_nonneg hx hy) h3
  have h6 : 0 ≤ (z-w)^2*(z+2*w) := by positivity
  linarith [congrArg (fun a : ℝ => (2*w-3*z)*a) h2]

theorem violation (M : ℝ) (h : 0 < M) :
    (3+3+5-3*4)/M < 0 := by
  exact div_neg_of_neg_of_pos (by norm_num) h

theorem sixCubic (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ 12*b^3 -45*a*b^2+40*a^2*b+30*a^3 := by
  by_cases h : b ≤ 5*a
  · have u : 0 ≤ 12*b*(b-15/8*a)^2 := by positivity
    have v := mul_nonneg (sq_nonneg a) (show 0 ≤ 30*a-35/16*b by linarith)
    linarith
  · have u := mul_nonneg (sq_nonneg b) (show 0 ≤ 12*b-45*a by linarith)
    linarith [show 0 ≤ 40*a^2*b+30*a^3 by positivity]

theorem sixBound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    5*(15*a^2*b^4) ≤ 2*((a+b)^6-b^6) := by
  have u := mul_nonneg (show 0 ≤ a*b^2 by positivity) (sixCubic a b ha hb)
  linarith [show 0 ≤ 12*a^5*b+2*a^6 by positivity]

theorem sixScore : (1725:ℚ)/4096 - 2/5*(609/1024) = 3753/20480 := by norm_num

theorem decisionMargin :
    (89:ℚ)/1000 ≤ 9/100-1/1000 ∧ (89:ℚ)/1000 ≤ 3753/20480-1/1000-9/100 := by
  norm_num

theorem crossTolerance (a b p s e t : ℝ) (ht : 0 < t)
    (h : b*(p+2*t*s) ≤ a*p+2*t*(a*s-e)+t^2*(1-b)) :
    e ≤ (a-b)*s+((a-b)*p+(1-b)*t^2)/(2*t) := by
  rw [← sub_le_iff_le_add', le_div_iff₀ (by positivity)]
  linarith

theorem crossZero (a e : ℝ) (ha : 0 ≤ a) (he : 0 ≤ e)
    (h : ∀ t : ℝ, 0 < t → 2*t*e ≤ t^2*(1-a)) :
    e = 0 := by
  by_contra hn
  have hp := lt_of_le_of_ne he (Ne.symm hn)
  linarith [h e hp, mul_nonneg (sq_nonneg e) ha, sq_pos_of_pos hp]

theorem firstCrossing (cost width d : ℕ)
    (early : width > 1 → width ≤ cost) (prev : cost ≤ d)
    (hd : 0 < d) : width ≤ d := by
  by_cases h : width > 1
  · exact (early h).trans prev
  · omega

theorem perturbation (a b w p z : ℝ)
    (hgap : w*(1+b)*z < (1-w)*(a-b)*p) :
    b*((1-w)*p+w*z) < (1-w)*a*p-w*z := by
  linarith

end Shared461

#print axioms Shared461.dilution
#print axioms Shared461.budget
#print axioms Shared461.combine
#print axioms Shared461.rowCost
#print axioms Shared461.oneLong
#print axioms Shared461.pairStep
#print axioms Shared461.pairExact
#print axioms Shared461.allOrders
#print axioms Shared461.meanVariance
#print axioms Shared461.twoLevels
#print axioms Shared461.wordWeights
#print axioms Shared461.mixtureSign
#print axioms Shared461.sixMoment
#print axioms Shared461.afterOne
#print axioms Shared461.matchQuadratic
#print axioms Shared461.thirdQuadratic
#print axioms Shared461.motzkin
#print axioms Shared461.violation
#print axioms Shared461.sixCubic
#print axioms Shared461.sixBound
#print axioms Shared461.sixScore
#print axioms Shared461.decisionMargin
#print axioms Shared461.crossTolerance
#print axioms Shared461.crossZero
#print axioms Shared461.firstCrossing
#print axioms Shared461.perturbation
