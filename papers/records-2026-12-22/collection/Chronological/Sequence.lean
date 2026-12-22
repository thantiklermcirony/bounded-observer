import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Sequence

noncomputable def speed (x y a : ℝ) := 2*a^2 / ((x+a)*(y+a))^2
noncomputable def traceRate (x y b : ℝ) :=
  b*(x+y+2*b) / ((x+b)*(y+b))^2

theorem pairBound (x y a b K R : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (ha : 0 < a)
    (hb : 0 < b) (hd : (x+b)*(y+b) ≤ R*((x+a)*(y+a)))
    (hs : 2*a^2*R^2 ≤ K*(b*(x+y+2*b))) :
    speed x y a ≤ K*traceRate x y b := by
  unfold speed traceRate
  rw [← mul_div_assoc]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  have hh := pow_le_pow_left₀ (by positivity) hd 2
  calc
    _ ≤ 2*a^2*(R*((x+a)*(y+a)))^2 :=
      mul_le_mul_of_nonneg_left hh (by positivity)
    _ = (2*a^2*R^2)*((x+a)*(y+a))^2 := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right hs (sq_nonneg _)

theorem high (x y t : ℝ) (ht : 0 < t) (hx : 1 ≤ x) (hy : 1 ≤ y) :
    speed x y t ≤ 8*t^2*traceRate x y 1 := by
  apply pairBound x y t 1 (8*t^2) 4 (by linarith) (by linarith) ht (by norm_num)
  · calc
      _ ≤ (2*(x+t))*(2*(y+t)) :=
        mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)
      _ = _ := by ring
  · nlinarith [mul_nonneg (sq_nonneg t) (show 0 ≤ x+y-2 by linarith)]

theorem low (x y t : ℝ) (ht : 0 < t) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (lx : x ≤ t^2) (ly : y ≤ t^2) :
    speed x y t ≤ 16*t^2*traceRate x y (t^2) := by
  apply pairBound x y t (t^2) (16*t^2) (4*t^2) hx hy ht (by positivity)
  · calc
      _ ≤ (2*t*(x+t))*(2*t*(y+t)) :=
        mul_le_mul (by nlinarith) (by nlinarith) (by positivity) (by positivity)
      _ = _ := by ring
  · nlinarith [mul_nonneg (show 0 ≤ t^4 by positivity) (add_nonneg hx hy)]

theorem mixed (x y t : ℝ) (ht : 0 < t) (hu : t ≤ 1) (hx : 1 ≤ x)
    (hy : 0 ≤ y) (ly : y ≤ t^2) :
    speed x y t ≤ 8*t^2*traceRate x y (t^2) := by
  apply pairBound x y t (t^2) (8*t^2) (2*t) (by linarith) hy ht (by positivity)
  · calc
      _ ≤ (x+t)*(2*t*(y+t)) :=
        mul_le_mul (by nlinarith) (by nlinarith) (by positivity) (by linarith)
      _ = _ := by ring
  · nlinarith [mul_nonneg (show 0 ≤ t^4 by positivity)
                 (show 0 ≤ x+y+2*t^2-1 by nlinarith)]

theorem jump (x a b : ℝ) (hx : 0 ≤ x) (hb : 0 < b) (hab : b ≤ a) :
    x/(x+a) ≤ x/(x+b) :=
  div_le_div_of_nonneg_left hx (by positivity) (by linarith)

theorem stageGap (l d P r : ℝ)
    (hh : (1+d*r)*P ≤ l + d*(r*P)) : P ≤ l := by nlinarith

theorem lossFactor (s : ℝ) : (1+2*s)^2 ≤ 5*(1+s^2) := by
  nlinarith [sq_nonneg (s-2)]

theorem lossControl (s d r j v : ℝ) (hj : 0 ≤ j)
    (hcost : j ≤ 24*d*r) (hscale : 1024*d*(1+s^2)*r = 1)
    (hloss : v^2 ≤ j*(1+2*s)^2) : v < 3/8 := by
  have h : v^2 ≤ (24*d*r)*(5*(1+s^2)) :=
    hloss.trans (mul_le_mul hcost (lossFactor s) (sq_nonneg _) (hj.trans hcost))
  nlinarith

theorem separation (p a b overlap : ℝ)
    (h : p/8 ≤ overlap) (ho : overlap ≤ 2*(a+b)) :
    p/32 ≤ (a+b)/2 := by linarith

theorem rankLimit (p a b : ℝ) (hp : 0 ≤ p) (hb : 0 ≤ b) (ha : p ≤ a) :
    p/32 ≤ (a+b)/2 := by linarith

theorem stateBound (D S : ℝ) (hs : 0 ≤ S)
    (h : D^2 ≤ S*(1-D^2)) : D^2 ≤ S/(1+S) := by
  rw [le_div_iff₀ (by positivity)]
  nlinarith

theorem smearBudget (M a T : ℝ) (ha : 0 < a) (ht : 0 < T)
    (h : a < T) (hm : 0 ≤ M) : 4*M/T ≤ M*(1/a+1/(T-a)) := by
  have : 0 < T-a := by linarith
  rw [show 4*M/T = M*(4/T) by ring]
  apply mul_le_mul_of_nonneg_left _ hm
  field_simp
  nlinarith [sq_nonneg (T-2*a)]


theorem traceSum {n : ℕ} (A B J : Fin n → ℝ) (r d : ℝ)
    (hr : 0 ≤ r) (ha : ∑ i, A i ≤ d) (hb : ∑ i, B i ≤ d)
    (h : ∀ i, J i ≤ 8*r*A i+16*r*B i) :
    ∑ i, J i ≤ 24*d*r := by
  calc
    _ ≤ ∑ i, (8*r*A i+16*r*B i) := Finset.sum_le_sum (fun i _ => h i)
    _ = 8*r*(∑ i, A i)+16*r*(∑ i, B i) := by
        rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
    _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_left ha hr,
                              mul_le_mul_of_nonneg_left hb hr]

theorem readerError (s d r j v p a b o : ℝ)
    (hp : 0 ≤ p) (hb : 0 ≤ b)
    (hscale : 1024*d*(1+s^2)*r = 1)
    (h : p ≤ a ∨ (0 ≤ j ∧ j ≤ 24*d*r ∧ v^2 ≤ j*(1+2*s)^2 ∧
     p*(1/2-v) ≤ o ∧ o ≤ 2*(a+b))) :
    p/32 ≤ (a+b)/2 := by
  rcases h with reached | ⟨hj, hc, hv, ho, hu⟩
  · exact rankLimit p a b hp hb reached
  · have hsmall := lossControl s d r j v hj hc hscale hv
    apply separation p a b o _ hu
    nlinarith

theorem recoilMargin (A n : ℝ) (ha : 600 ≤ A) (hn : n ≤ A) (c : ℝ)
    (hc : c ≤ 10) (hn0 : 0 ≤ n) :
    5*(1/5:ℝ)^2 + 7*(c*n/(64*(1/5:ℝ)^2*A^2)) < 1/4 := by
  have hw : 0 < A := by linarith
  have hm : c*n ≤ 10*n := mul_le_mul_of_nonneg_right hc hn0
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left ha hw.le]

theorem intervalRate (a b : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1)
    (h : b = 2*a/(1+a^2)) : b ≤ 2*a ∧ a ≤ b := by
  rw [h]
  constructor
  · rw [div_le_iff₀ (by positivity)]
    nlinarith [show 0 ≤ a^3 by positivity]
  · rw [le_div_iff₀ (by positivity)]
    nlinarith [mul_le_mul_of_nonneg_left
      (show a^2 ≤ 1 by nlinarith) ha]

theorem crossRatio (x y : ℝ) 
    (hu : x < 1) (hv : y < 1) (hxy : y < x) :
    (x/(1-x)+y/(1-y))/(x/(1-x)-y/(1-y)) = (x+y-2*x*y)/(x-y) := by
  have h₁ : 0 < 1-x := by linarith
  have h₂ : 0 < 1-y := by linarith
  have h₃ : 0 < x-y := by linarith
  have h₄ : 0 < x/(1-x)-y/(1-y) := by
    rw [sub_pos,div_lt_div_iff₀ h₂ h₁]
    nlinarith
  rw [div_eq_div_iff h₄.ne' h₃.ne']
  field_simp
  ring

end Sequence

#print axioms Sequence.pairBound
#print axioms Sequence.high
#print axioms Sequence.low
#print axioms Sequence.mixed
#print axioms Sequence.jump
#print axioms Sequence.stageGap
#print axioms Sequence.lossFactor
#print axioms Sequence.lossControl
#print axioms Sequence.separation
#print axioms Sequence.rankLimit
#print axioms Sequence.stateBound
#print axioms Sequence.smearBudget
#print axioms Sequence.traceSum
#print axioms Sequence.readerError
#print axioms Sequence.recoilMargin
#print axioms Sequence.intervalRate
#print axioms Sequence.crossRatio
