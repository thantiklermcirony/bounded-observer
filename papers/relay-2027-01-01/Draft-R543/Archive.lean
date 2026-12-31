import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Inside543
set_option maxRecDepth 4500
set_option maxHeartbeats 2000000

open Finset

theorem real_square (u a b : ℝ) : 2*u*(a*b) ≤ a^2+u^2*b^2 := by
  nlinarith [sq_nonneg (a-u*b)]

theorem hs_rows {I : Type*} [Fintype I] (u : ℝ) (a b : I → ℝ) :
    2*u*(∑ i, a i*b i) ≤ (∑ i, (a i)^2) + u^2 * ∑ i, (b i)^2 := by
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  exact sum_le_sum (fun i _ => real_square _ _ _)

theorem chain_telescope {I : Type*} [Fintype I] (loss error drop : I → ℝ)
    (x s : ℝ)
    (step : ∀ i a, 2*a*loss i ≤ a^2*error i+drop i)
    (start : ∑ i, loss i = 1-x) (rate : ∑ i, error i = s)
    (spent : ∑ i, drop i ≤ 1-x^2) (a : ℝ) :
    2*a*(1-x) ≤ a^2*s + (1-x^2) := by
  rw [← start, ← rate, mul_sum, mul_sum]
  apply le_trans _ (add_le_add_right spent _)
  rw [← sum_add_distrib]
  exact sum_le_sum fun i _ => step i a

theorem fraction_identity (s : ℝ) (hs : 0 ≤ s) :
    (1+(1-s)/(1+s))^2*s = 1-((1-s)/(1+s))^2 := by
  have ne : 1+s ≠ 0 := by linarith
  field_simp
  ring

theorem overlap (s x : ℝ) (hs : 0 ≤ s)
    (chain : ∀ a : ℝ, 2*a*(1-x) ≤ a^2*s + (1-x^2)) :
    (1-s)/(1+s) ≤ x := by
  let u := (1-s)/(1+s)
  have h := chain (1+u)
  have e : (1+u)^2*s = 1-u^2 := fraction_identity s hs
  change u ≤ x
  nlinarith [sq_nonneg (x-u)]

theorem archive_bound (s x p b : ℝ) (hs : 0 ≤ s) (cap : s ≤ 1)
    (chain : ∀ a : ℝ, 2*a*(1-x) ≤ a^2*s + (1-x^2))
    (hs_trace : ∀ u : ℝ, 2*u*x ≤ p + u^2*b)
    (budget : b ≤ 1) : ((1-s)/(1+s))^2 ≤ p := by
  let u := (1-s)/(1+s)
  have ha : u ≤ x := overlap s x hs chain
  have pos : 0 ≤ u := div_nonneg (by linarith) (by linarith)
  have h := hs_trace u
  have h1 := mul_le_mul_of_nonneg_left budget (sq_nonneg u)
  change u^2 ≤ p
  nlinarith [mul_le_mul_of_nonneg_left ha pos]

theorem exact_record (x p b : ℝ)
    (chain : ∀ a : ℝ, 2*a*(1-x) ≤ a^2*0 + (1-x^2))
    (hs_trace : ∀ u : ℝ, 2*u*x ≤ p + u^2*b)
    (budget : b ≤ 1) (purity : p ≤ 1) : p = 1 := by
  have k := archive_bound 0 x p b (by norm_num) (by norm_num) chain hs_trace budget
  norm_num at k
  exact le_antisymm purity k

theorem tree_step {I J : Type*} [Fintype I] [Fintype J]
    (z : I → J → ℝ) (before : I → ℝ)
    (perRow : ∀ i, ∑ j, z i j ≤ before i) (b : ℝ) (prior : ∑ i, before i ≤ b) :
    ∑ i, ∑ j, z i j ≤ b := by
  exact (sum_le_sum fun i _ => perRow i).trans prior

theorem mean_spread (s p r : ℝ) (hs : 0 ≤ s) (clean : r ≤ 1)
    (tested : ((1-s)/(1+s))^2 ≤ p) :
    2*(r-p) ≤ 8*s/(1+s)^2 := by
  have ne : 1+s ≠ 0 := by linarith
  have e : 2*(1-((1-s)/(1+s))^2) = 8*s/(1+s)^2 := by
    field_simp
    ring
  linarith

theorem finite_wait (p q k δ : ℝ) (hr : k < 1)
    (mix : p ≤ q + k*(1-q)) (test : 1-δ ≤ p) :
    1-q ≤ δ/(1-k) := by
  rw [le_div_iff₀ (by linarith : 0 < 1-k)]
  nlinarith

theorem alphabet_budget (d k M : ℝ) (pos : 0 < M)
    (extreme : k*M ≤ 2*(d-k)*M) : 3*k ≤ 2*d := by
  have h := (mul_le_mul_iff_left₀ pos).mp extreme
  linarith

theorem saturated_dimension (d k : ℕ) (full : 3*k=2*d) (one : d=k+1) :
    d=3 ∧ k=2 := by
  omega

theorem matched_spectra (a b c : Fin 3 → ℝ) (b0 : b 0+b 1+b 2=0)
    (c0 : c 0+c 1+c 2=0)
    (one : ∀ i, a i+b i+c i=0) (two : ∀ i, a i+b (i+1)+c (i+2)=0) :
    c 0=b 1 ∧ c 1=b 2 ∧ c 2=b 0 ∧ a 0=b 2 ∧ a 1=b 0 ∧ a 2=b 1 := by
  have h0 : a 0+b 1+c 2=0 := two 0
  have h1 : a 1+b 2+c 0=0 := two 1
  have h2 : a 2+b 0+c 1=0 := two 2
  have u := one 0
  have v := one 1
  have w := one 2
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

theorem three_gaps (x y z D : ℝ) (pos : 0 < D)
    (a : x=D ∨ x= -D) (b : y=D ∨ y= -D) (c : z=D ∨ z= -D) : x+y+z ≠ 0 := by
  rcases a with h|h <;> rcases b with g|g <;> rcases c with f|f <;> linarith

theorem clock_ratio (x y z : ℝ) (center : x+y+z=0) :
    (y-x)^2 + (z-y)^2 + (x-z)^2 = 3*(x^2+y^2+z^2) := by
  linear_combination -(x+y+z)*center

theorem comparison_cost (M n a b c : ℕ) (length : a+b+c=n+M)
    (x : M ≤ a) (y : M ≤ b) (z : M ≤ c) : 2*M ≤ n := by
  omega

theorem centered_cost (m n h l a b c : ℝ) (sum : a+b+c=0)
    (aa : a+m*l ≤ n*h) (bb : b+m*l ≤ n*h) (cc : c+m*l ≤ n*h) :
    m*l ≤ n*h := by
  linarith

theorem streaming_price (m : ℕ) : (m+1)*(m+2) = m*(m+1)+2*(m+1) := by
  ring

theorem consume (m a b c : ℕ) (count : a+b+c=m) (used : 0 < a) :
    (a-1)+b+c = m-1 ∧ m-a = (m-1)-(a-1) ∧
      m-b = (m-1-b)+1 ∧ m-c = (m-1-c)+1 := by
  omega

theorem no_return (lo hi x y lower upper shift : ℝ)
    (spread : x < y) (left : lo+y ≤ lower) (right : upper ≤ hi+x)
    (retain_lo : lower ≤ lo+shift) (retain_hi : hi+shift ≤ upper) : False := by
  linarith

theorem conditional_budget (declared correct bad r : ℝ)
    (risky : correct ≤ declared-bad/3)
    (accurate : r*declared ≤ correct) :
    bad ≤ 3*(1-r)*declared := by
  linarith

theorem record_from_squares {I J K : Type*} [Fintype I] [Fintype J] [Fintype K]
    (a b : I → J → ℝ) (u v : K → ℝ)
    (x s : ℝ) (hs : 0 ≤ s) (cap : s ≤ 1)
    (loss : ∑ i, ∑ j, a i j*b i j = 1-x)
    (err : ∑ i, ∑ j, (a i j)^2 = s)
    (drop : ∑ i, ∑ j, (b i j)^2 ≤ 1-x^2)
    (over : ∑ k, u k*v k = x)
    (budget : ∑ k, (v k)^2 ≤ 1) :
    ((1-s)/(1+s))^2 ≤ ∑ k, (u k)^2 := by
  apply archive_bound s x _ _ hs cap _ _ budget
  · apply chain_telescope _ _ _ x s _ loss err drop
    intro i t
    have h := hs_rows t (b i) (a i)
    simpa only [mul_comm (b i _) (a i _), add_comm] using h
  · intro t
    rw [← over]
    exact hs_rows t u v

theorem clock_independent (D n u : ℝ) (dim : D=n)
    (purity : u ≤ 1) (weight : n ≤ u*D) (pos : 0<n) : u=1 := by
  rw [dim] at weight
  nlinarith

theorem interval_spread (u v t : ℝ) (a : 0 ≤ t)
    (c : 0 ≤ v) (d : v ≤ 1) (e : u = (1-t)*v+t) :
    0 ≤ u-v ∧ u-v ≤ t := by
  constructor <;> nlinarith

theorem pinched_record (p w s : ℝ) (budget : p ≤ w)
    (test : ((1-s)/(1+s))^2 ≤ p) (hs : 0 ≤ s) :
    1-w ≤ 4*s/(1+s)^2 := by
  have h := mean_spread s p 1 hs (le_refl _) test
  rw [show (8:ℝ)*s/(1+s)^2 = 2*(4*s/(1+s)^2) by ring] at h
  linarith

theorem minimal_cell (a b c n m : ℕ) (same : a+b+c=n+m)
    (boundary : n=2*m) (x : m≤a) (y : m≤b) (z : m≤c) :
    a=m ∧ b=m ∧ c=m := by
  omega

theorem observable_cap (s x p b : ℝ) (hs : 0 ≤ s) (cap : s ≤ 1)
    (pos : 0 < b)
    (chain : ∀ a : ℝ, 2*a*(1-x) ≤ a^2*s + (1-x^2))
    (control : ∀ u : ℝ, 2*u*x ≤ p + u^2*b) :
    ((1-s)/(1+s))^2 ≤ p*b := by
  let u := (1-s)/(1+s)
  have ha : u ≤ x := overlap s x hs chain
  have h0 : 0 ≤ u := div_nonneg (by linarith) (by linarith)
  have hh := control (u/b)
  field_simp at hh
  change u^2 ≤ p*b
  nlinarith [mul_le_mul_of_nonneg_left ha h0]

theorem eigen_mass {I : Type*} [Fintype I] (w : I → ℝ) (nn : ∀ i, 0 ≤ w i)
    (total : ∑ i, w i=1) (j : I) (maximal : ∀ i, w i ≤ w j) :
    ∑ i, (w i)^2 ≤ w j := by
  calc
    _ ≤ ∑ i, w j*w i := by
      apply sum_le_sum
      intro i _
      rw [pow_two]
      exact mul_le_mul_of_nonneg_right (maximal i) (nn i)
    _ = w j := by rw [← mul_sum, total, mul_one]

theorem energy_pin {I : Type*} [Fintype I] (w : I → ℝ) (nn : ∀ i, 0 ≤ w i)
    (total : ∑ i, w i=1) (j : I) (maximal : ∀ i, w i ≤ w j)
    (pure : ∑ i, (w i)^2 = 1) : w j = 1 := by
  have low := eigen_mass w nn total j maximal
  have high : w j ≤ ∑ i, w i := single_le_sum (f := w) (fun i _ => nn i) (mem_univ j)
  linarith

def shift (i : Fin 3) : Fin 7 := if i=0 then 0 else if i=1 then 1 else 3

theorem different_slots : ∀ i j : Fin 3, shift i = shift j → i=j := by
  decide

theorem directed_pair : ∀ i j k l : Fin 3, i ≠ j → k ≠ l →
    shift i - shift j = shift k - shift l → i=k ∧ j=l := by
  decide

theorem translate_diff : ∀ a x y : Fin 7, (a+x)-(a+y)=x-y := by
  decide

theorem cancel_fin : ∀ a b c : Fin 7, a+c=b+c → a=b := by
  decide

theorem cell_intersection (a b : Fin 7) (i j k l : Fin 3)
    (i1 : i ≠ j) (k1 : k ≠ l)
    (x : a+shift i=b+shift k) (y : a+shift j=b+shift l) :
    a=b ∧ i=k ∧ j=l := by
  have h : shift i - shift j = shift k - shift l := by
    calc
      _ = (a+shift i)-(a+shift j) := by rw [translate_diff]
      _ = (b+shift k)-(b+shift l) := by rw [x,y]
      _ = _ := by rw [translate_diff]
  have t := directed_pair i j k l i1 k1 h
  rw [t.1] at x
  exact ⟨cancel_fin a b (shift k) x,t⟩

theorem seven_minimal (n : ℕ) (pos : 0<n) (unique : 6*n ≤ n*(n-1)) :
    7 ≤ n := by
  by_contra! h
  have small : n-1 < 6 := by omega
  have hh := Nat.mul_lt_mul_of_pos_left small pos
  rw [Nat.mul_comm n 6] at hh
  omega

theorem crossed_variance {I : Type*} [Fintype I] [DecidableEq I]
    (gram : I → I → ℝ) (variance : I → ℝ)
    (orthogonal : ∀ i j, i ≠ j → gram i j=0)
    (diagonal : ∀ i, gram i i=variance i) :
    ∑ i, ∑ j, gram i j = ∑ i, variance i := by
  apply sum_congr rfl
  intro i _
  rw [sum_eq_single i]
  · exact diagonal i
  · exact fun j _ h => orthogonal i j h.symm
  · simp

theorem individual_bound {I : Type*} [Fintype I] (variance : I → ℝ)
    (nn : ∀ i, 0 ≤ variance i) (s : ℝ) (limit : ∑ i, variance i ≤ s) (i : I) :
    variance i ≤ s := by
  exact (single_le_sum (f := variance) (fun j _ => nn j) (mem_univ i)).trans limit

theorem no_hidden_cancellation {I : Type*} [Fintype I] (variance : I → ℝ)
    (nn : ∀ i, 0 ≤ variance i) (zero : ∑ i, variance i=0) (i : I) :
    variance i=0 := by
  exact le_antisymm (individual_bound variance nn 0 zero.le i) (nn i)

theorem swap_pair_weight (p q : ℝ) :
    2 * (1 + p*q - 2 * ((1+p)/2) * ((1+q)/2)) = (1-p)*(1-q) := by
  ring

theorem swap_growth (x y q : ℝ) (order : x ≤ y) (small : q ≤ 1) :
    2*(1+x-2*y) ≤ 2*(1+x*q-2*y*((1+q)/2)) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr order) (sub_nonneg.mpr small)]

theorem swap_floor (p q : ℝ) (a : p ≤ 1/3) (b : q ≤ 1/3) :
    4/9 ≤ (1-p)*(1-q) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]

theorem swap_mismatch {I : Type*} [Fintype I] (u v : I → ℝ) :
    (2:ℝ)*(∑ i, u i*v i) ≤ (∑ i, (u i)^2) + ∑ i, (v i)^2 := by
  rw [mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  nlinarith [sq_nonneg (u i-v i)]

theorem swap_exclusion {I : Type*} [Fintype I] (coef weight : I → ℝ)
    (floor : ∀ i, 4/9 ≤ coef i) (nonneg : ∀ i, 0 ≤ weight i)
    (W failure : ℝ) (spectral : ∑ i, coef i*weight i ≤ 2*W^2*failure) :
    ∑ i, weight i ≤ 9/2*W^2*failure := by
  have h : (4:ℝ)/9 * ∑ i, weight i ≤ 2*W^2*failure := by
    rw [mul_sum]
    exact le_trans (sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (floor i) (nonneg i)) spectral
  linarith

end Inside543

#print axioms Inside543.real_square
#print axioms Inside543.hs_rows
#print axioms Inside543.chain_telescope
#print axioms Inside543.fraction_identity
#print axioms Inside543.overlap
#print axioms Inside543.archive_bound
#print axioms Inside543.exact_record
#print axioms Inside543.tree_step
#print axioms Inside543.mean_spread
#print axioms Inside543.finite_wait
#print axioms Inside543.alphabet_budget
#print axioms Inside543.saturated_dimension
#print axioms Inside543.matched_spectra
#print axioms Inside543.three_gaps
#print axioms Inside543.clock_ratio
#print axioms Inside543.comparison_cost
#print axioms Inside543.centered_cost
#print axioms Inside543.streaming_price
#print axioms Inside543.consume
#print axioms Inside543.no_return
#print axioms Inside543.conditional_budget
#print axioms Inside543.record_from_squares
#print axioms Inside543.clock_independent
#print axioms Inside543.interval_spread
#print axioms Inside543.pinched_record
#print axioms Inside543.minimal_cell
#print axioms Inside543.observable_cap
#print axioms Inside543.eigen_mass
#print axioms Inside543.energy_pin
#print axioms Inside543.different_slots
#print axioms Inside543.directed_pair
#print axioms Inside543.translate_diff
#print axioms Inside543.cancel_fin
#print axioms Inside543.cell_intersection
#print axioms Inside543.seven_minimal
#print axioms Inside543.crossed_variance
#print axioms Inside543.individual_bound
#print axioms Inside543.no_hidden_cancellation
#print axioms Inside543.swap_pair_weight
#print axioms Inside543.swap_growth
#print axioms Inside543.swap_floor
#print axioms Inside543.swap_mismatch
#print axioms Inside543.swap_exclusion
