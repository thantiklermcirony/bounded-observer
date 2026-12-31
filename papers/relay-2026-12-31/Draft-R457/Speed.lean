import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Speed457

open Finset

-- Projector rank times launch norm, with any number u of input port words.
theorem rankCancel (u m r x : ℝ) (hu : 0 < u) (hx : 0 < x) :
    (r/x * (u*m)) * (1/u) = r*m/x := by field_simp

-- Sufficient memory for a union of intervals is charged multiplicatively.
theorem unionCap {ι : Type} (s : Finset ι) (event cap : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ event i) (b : ∀ i ∈ s, event i ≤ cap i) :
    ∏ i ∈ s, event i ≤ ∏ i ∈ s, cap i :=
  by
    classical
    induction s using Finset.induction_on with
    | empty => simp
    | @insert i s hi ih =>
      have h₀ : ∀ j ∈ s, 0 ≤ event j := fun j hj => h j (mem_insert_of_mem hj)
      have h₁ : ∀ j ∈ s, event j ≤ cap j := fun j hj => b j (mem_insert_of_mem hj)
      have h₂ : 0 ≤ ∏ j ∈ s, event j := by
        clear h b hi h₁ ih
        induction s using Finset.induction_on with
        | empty => simp
        | @insert k t hk ht =>
          rw [prod_insert hk]
          exact mul_nonneg (h₀ k (by simp)) (ht fun j hj => h₀ j (mem_insert_of_mem hj))
      rw [prod_insert hi, prod_insert hi]
      exact mul_le_mul (b i (by simp)) (ih h₀ h₁) h₂ (le_trans (h i (by simp)) (b i (by simp)))

-- Count the number of disjoint intervals which can each exceed the threshold.
theorem cheap (K M b R T : ℝ) (hb : 0 < b) (hR : 0 < R)
    (total : (K-M)*(b*R) ≤ T) :
    K-T/(b*R) ≤ M := by
  have aux := (le_div_iff₀ (mul_pos hb hR)).mpr total
  linarith

-- Feasible block scaling by the midpoint in reciprocal coordinates.
theorem chooseScale (L R I a : ℝ) (hi : 0 ≤ I) (ha : 0 < a)
    (gap : R < L-a*I) :
    ∃ c : ℝ, 0 < c ∧ c*I < 1 ∧ a < c*(L-R) := by
  have h : 0 < L-R+a*I := by nlinarith
  refine ⟨(2*a)/(L-R+a*I), by positivity, ?_, ?_⟩
  · rw [div_mul_eq_mul_div, div_lt_iff₀ h]
    nlinarith
  · rw [div_mul_eq_mul_div, lt_div_iff₀ h]
    nlinarith

theorem zeroScale (L R I : ℝ) (hi : 0 ≤ I) (gap : R < L) :
    ∃ c : ℝ, 0 < c ∧ c*I < 1 ∧ 0 < c*(L-R) := by
  refine ⟨1/(I+1), by positivity, ?_, mul_pos (by positivity) (by linarith)⟩
  rw [div_mul_eq_mul_div, div_lt_iff₀ (show 0 < I+1 by linarith)]
  linarith

-- Log weights for the tilted law, assuming the log formula pointwise.
theorem tiltDual {ι : Type} (s : Finset ι) (w p v u : ι → ℝ) (a z d : ℝ)
    (mass : ∑ i ∈ s, w i = 1)
    (tilt : ∀ i ∈ s, a * u i = (a+1) * p i - a*z) :
    d + (∑ i ∈ s, w i*p i) - a * (∑ i ∈ s, w i*(v i-p i))
      = d+a*z-a*(∑ i ∈ s, w i*(v i-u i)) := by
  have eq : (∑ i ∈ s, (w i*p i - a*(w i*(v i-p i)))) =
      ∑ i ∈ s, (w i*(a*z) - a*(w i*(v i-u i))) := by
    apply Finset.sum_congr rfl
    intro i h
    nlinarith [congrArg (fun x => w i * x) (tilt i h)]
  rw [sum_sub_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← sum_mul, mass] at eq
  linarith

-- One fixed empirical class: cap and ideal probability have common multiplicity.
theorem typeRatio (words unif actual ideal : ℝ)
    (hw : 0 < words) (hu : 0 < unif) (hi : 0 < ideal) :
    (words*unif*actual)/(words*unif*ideal) = actual/ideal := by field_simp

theorem hitSeparation (M s r p q tv : ℝ) (hm : 0 < M) (hs : 0 < s)
    (cheb : (1-q)*(M*s) ≤ 4) (markov : p*(M*s) ≤ 2*M*r)
    (test : q-p ≤ tv) : 1 - 4/(M*s) - 2*r/s ≤ tv := by
  have a := (le_div_iff₀ (mul_pos hm hs)).mpr cheb
  have b : p ≤ 2*r/s := by
    apply (le_div_iff₀ hs).mpr
    apply (mul_le_mul_iff_right₀ hm).mp
    nlinarith
  linarith

theorem countTest (target device tv : ℝ)
    (ideal : 94913293 / 100000000 ≤ target)
    (actual : device ≤ 6922981 / 100000000)
    (test : target - device ≤ tv) :
    87990312 / 100000000 ≤ tv := by linarith

theorem affinity (a b c d : ℝ) (h : a^2+b^2=1) (k : c^2+d^2=1) :
    a*c + b*d ≤ 1 - (a-c)^2 / 2 := by
  nlinarith [sq_nonneg (b-d)]

-- The squared off-diagonal norm and the Bell compression estimate.
theorem offDiag (l total diag : ℝ) (hl : 0 < l)
    (ht : total ≤ l) (hd : 1 ≤ l*diag) :
    total - diag ≤ l-1/l := by
  have aux : 1/l ≤ diag := (div_le_iff₀ hl).mpr (by nlinarith)
  linarith

theorem bondSquare (x y l : ℝ) (hl : 0 < l)
    (hx : x^2 ≤ l) (hy : y^2 ≤ l-1/l) :
    (2*x*y)^2 ≤ 4*(l^2-1) := by
  have s := mul_le_mul_of_nonneg_right hx (sq_nonneg y)
  have t := mul_le_mul_of_nonneg_left hy hl.le
  have e : l*(l-1/l) = l^2-1 := by field_simp
  nlinarith

theorem bellTrace (u v : ℝ) (tr : u+v=1/2) :
    u+v-(u^2+v^2) ≤ 3/8 := by
  nlinarith [sq_nonneg (u-v),congrArg (fun x : ℝ => x^2) tr]

theorem qubitBound (x y : ℝ) (hx : x^2 ≤ 3/8) (hy : y^2 ≤ 3/2) :
    4*x*y ≤ 3 := by
  nlinarith [mul_le_mul_of_nonneg_right hx (sq_nonneg y)]

theorem swapSlope : (2:ℝ)*(2-1/2) = 3 := by norm_num

theorem fourPieces (a b c d : ℝ) (ha : 0 < a) (hb : 1/2 ≤ b)
    (hc : 1/2 ≤ c) (hd : 0 < d) : 1 < a+b+c+d := by linarith

theorem rowPieces (n w : ℝ) (inside : (n-2)/2 ≤ w) :
    n ≤ 2*w+2 := by linarith

theorem colourCost (W x y K D : ℝ) (hw : 1 ≤ W)
    (hx : x ≤ 4) (hy : y ≤ 2*W+2)
    (hg : K ≤ x+y-1) (pow : D ≤ 2*K) :
    D ≤ 14*W := by linarith

-- Each block has conditional hit probability x at most r. u,v denote its
-- two affinity terms. Two tangent lines yield a rational upper bound.
theorem tangent (x r s u v a b loss : ℝ)
    (hx : x ≤ r) (hu : u^2 = s*x) (hv : v^2 = (1-s)*(1-x))
    (ha : 0 < a) (hb : 0 < b)
    (au : s*r ≤ a^2) (bv : (1-s)*(1-r) ≤ b^2)
    (slope : a*(1-s) ≤ b*s) (budget : a+b ≤ 1-loss) :
    loss ≤ 1-(u+v) := by
  have e : 2*a*u ≤ 2*a^2 + s*(x-r) := by nlinarith [sq_nonneg (u-a)]
  have f : 2*b*v ≤ 2*b^2 + (1-s)*(r-x) := by nlinarith [sq_nonneg (v-b)]
  have k := mul_nonneg (sub_nonneg.mpr slope) (sub_nonneg.mpr hx)
  have l : u+v ≤ a+b := by
    apply (mul_le_mul_iff_right₀ (show 0 < 2*a*b by positivity)).mp
    nlinarith only [mul_le_mul_of_nonneg_left e hb.le, mul_le_mul_of_nonneg_left f ha.le, k]
  linarith

theorem block0 (x u v : ℝ) (hx : x ≤ 1093/8192)
    (hu : u^2 = (53281881/67108864)*x) (hv : v^2 = (1-53281881/67108864)*(1-x)) :
    53/400 - 113/4000*0 ≤ 1-(u+v) := by
  apply tangent x (1093/8192) (53281881/67108864) u v (3254729796/10000000000)
    (4225493005/10000000000) _ hx hu hv <;> norm_num

theorem block1 (x u v : ℝ) (hx : x ≤ 189/2048)
    (hu : u^2 = (4901067/8388608)*x) (hv : v^2 = (1-4901067/8388608)*(1-x)) :
    53/400 - 113/4000*1 ≤ 1-(u+v) := by
  apply tangent x (189/2048) (4901067/8388608) u v (2322021816/10000000000)
    (6143126092/10000000000) _ hx hu hv <;> norm_num

theorem block2 (x u v : ℝ) (hx : x ≤ 189/1024)
    (hu : u^2 = (4901067/8388608)*x) (hv : v^2 = (1-4901067/8388608)*(1-x)) :
    53/400 - 113/4000*2 ≤ 1-(u+v) := by
  apply tangent x (189/1024) (4901067/8388608) u v (3283834744/10000000000)
    (5822479529/10000000000) _ hx hu hv <;> norm_num

theorem block3 (x u v : ℝ) (hx : x ≤ 23/256)
    (hu : u^2 = (11160261/33554432)*x) (hv : v^2 = (1-11160261/33554432)*(1-x)) :
    53/400 - 113/4000*3 ≤ 1-(u+v) := by
  apply tangent x (23/256) (11160261/33554432) u v (1728646397/10000000000)
    (7793822794/10000000000) _ hx hu hv <;> norm_num

theorem block4 (x u v : ℝ) (hx : x ≤ 7/256)
    (hu : u^2 = (531441/4194304)*x) (hv : v^2 = (1-531441/4194304)*(1-x)) :
    53/400 - 113/4000*4 ≤ 1-(u+v) := by
  apply tangent x (7/256) (531441/4194304) u v (588608614/10000000000)
    (9216373707/10000000000) _ hx hu hv <;> norm_num

theorem blockMany (m affinityValue : ℝ) (hm : 5 ≤ m) (hv : affinityValue ≤ 1) :
    53/400 - 113/4000*m ≤ 1-affinityValue := by linarith

theorem lossCertificate {ι : Type} (s : Finset ι) (cost loss : ι → ℝ)
    (count : s.card = 5882) (total : ∑ i ∈ s, cost i ≤ 20000)
    (localCap : ∀ i ∈ s, 53/400 - 113/4000 * cost i ≤ loss i) :
    42873/200 ≤ ∑ i ∈ s, loss i := by
  have h := Finset.sum_le_sum localCap
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_const, count, nsmul_eq_mul] at h
  norm_num at h
  linarith

end Speed457

#print axioms Speed457.rankCancel
#print axioms Speed457.unionCap
#print axioms Speed457.cheap
#print axioms Speed457.chooseScale
#print axioms Speed457.zeroScale
#print axioms Speed457.tiltDual
#print axioms Speed457.typeRatio
#print axioms Speed457.hitSeparation
#print axioms Speed457.countTest
#print axioms Speed457.affinity
#print axioms Speed457.offDiag
#print axioms Speed457.bondSquare
#print axioms Speed457.bellTrace
#print axioms Speed457.qubitBound
#print axioms Speed457.swapSlope
#print axioms Speed457.fourPieces
#print axioms Speed457.rowPieces
#print axioms Speed457.colourCost
#print axioms Speed457.tangent
#print axioms Speed457.block0
#print axioms Speed457.block1
#print axioms Speed457.block2
#print axioms Speed457.block3
#print axioms Speed457.block4
#print axioms Speed457.blockMany
#print axioms Speed457.lossCertificate
