import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- Scalar and discrete lemmas for the return bounds. -/
namespace LadderReturn
open Finset Real
noncomputable section

theorem energy (p q r x y : ℝ)
    (h0 : x^2=p*(1-q)) (h1 : y^2=q*(1-p))
    (pp : 0 ≤ p) (pq : p ≤ 1) (qp : 0 ≤ q) (qq : q ≤ 1)
    (nonneg : 0≤r) (hi : r≤x+y) :
    r^2 ≤ (p+q)*(2-p-q) := by
  have h : r^2 ≤ (x+y)^2 := by nlinarith only [hi,nonneg]
  have hxy : 2*x*y ≤ p*(1-p)+q*(1-q) := by
    have heq : (x*y)^2 = (p*(1-p))*(q*(1-q)) := by
      rw [mul_pow,h0,h1]
      ring
    have hpq : p*(1-p)+q*(1-q) ≥ 0 := by
      exact add_nonneg (mul_nonneg pp (sub_nonneg.mpr pq)) (mul_nonneg qp (sub_nonneg.mpr qq))
    by_contra! bad
    have aux := pow_lt_pow_left₀ bad hpq (show 2≠0 by decide)
    linarith only [sq_nonneg (p*(1-p)-q*(1-q)),heq,aux]
  linarith only [hxy,h,h0,h1]

theorem drift (d r : ℝ) (cap : r^2 ≤ 4*d*(1-d)) :
    (1-sqrt (1-r^2))/2 ≤ d := by
  have h : (1-2*d)^2 ≤ 1-r^2 := by linarith only [cap]
  have hb := Real.sqrt_le_sqrt h
  rw [Real.sqrt_sq_eq_abs] at hb
  linarith only [hb,le_abs_self (1-2*d)]

theorem halfDrift (d : ℝ) (cap : (1:ℝ)/2 ≤ 4*d*(1-d)) :
    0.1464 < d := by
  by_contra! h
  nlinarith only [h,cap,sq_nonneg (d-0.1464)]

theorem fullDrift (d : ℝ) (cap : (2:ℝ)/3 ≤ 4*d*(1-d)) :
    0.2113 < d := by
  by_contra! h
  nlinarith only [h,cap,sq_nonneg (d-0.2113)]

theorem intervalLocal (a b outer inner : ℝ) (h : outer ≤ a)
    (k : outer ≤ b) (both : inner ≤ a ∨ inner ≤ b) :
    outer + inner ≤ a + b := by
  rcases both with h|h <;> linarith

-- M records sums of minima for the unsplit packet. H records the sums
-- for the packet plus a shifted copy. The gap telescopes over lengths.
theorem intervalGain (M H : ℕ → ℝ)
    (single : H 0 = 2*M 0)
    (step : ∀ i, M i+M (i+2) ≤ H (i+1)) (n : ℕ) :
    M 0 - M 1 + M (n+1) - M n ≤
      ∑ i ∈ range (n+1), (H i - 2*M i) := by
  induction n with
  | zero => simp [single]
  | succ n ih =>
    rw [sum_range_succ]
    linarith only [step n, ih]

theorem packet (M H : ℕ → ℝ) (single : H 0 = 2*M 0)
    (step : ∀ i, M i+M (i+2) ≤ H (i+1)) (n : ℕ) (stop : M n = 0)
    (stop' : M (n+1)=0) :
    M 0 - M 1 ≤ ∑ i ∈ range (n+1), (H i - 2*M i) := by
  simpa [stop,stop'] using intervalGain M H single step n

theorem splitVariation (a b c d : ℝ) :
    2*|min a b - min c d| + |max (a-b) 0-max (c-d) 0| +
      |max (b-a) 0-max (d-c) 0| ≤ 3*(|a-c|+|b-d|) := by
  have ha := le_abs_self (a-c)
  have hb := le_abs_self (b-d)
  have hc := neg_le_abs (a-c)
  have hd := neg_le_abs (b-d)
  rcases le_total a b with h|h <;> rcases le_total c d with k|k
  · rw [min_eq_left h,min_eq_left k,max_eq_right (sub_nonpos.mpr h),
        max_eq_right (sub_nonpos.mpr k),max_eq_left (sub_nonneg.mpr h),
        max_eq_left (sub_nonneg.mpr k),sub_self,abs_zero]
    rcases le_total 0 (b-a-(d-c)) with t|t
    · rw [abs_of_nonneg t]; linarith
    · rw [abs_of_nonpos t]; linarith
  · rw [min_eq_left h,min_eq_right k,max_eq_right (sub_nonpos.mpr h),
        max_eq_left (sub_nonneg.mpr k),max_eq_left (sub_nonneg.mpr h),
        max_eq_right (sub_nonpos.mpr k),abs_of_nonpos (show 0-(c-d)≤0 by linarith),
        abs_of_nonneg (show 0≤b-a-0 by linarith)]
    rcases le_total 0 (a-d) with t|t
    · rw [abs_of_nonneg t]; linarith
    · rw [abs_of_nonpos t]; linarith
  · rw [min_eq_right h,min_eq_left k,max_eq_left (sub_nonneg.mpr h),
        max_eq_right (sub_nonpos.mpr k),max_eq_right (sub_nonpos.mpr h),
        max_eq_left (sub_nonneg.mpr k),abs_of_nonneg (show 0≤a-b-0 by linarith),
        abs_of_nonpos (show 0-(d-c)≤0 by linarith)]
    rcases le_total 0 (b-c) with t|t
    · rw [abs_of_nonneg t]; linarith
    · rw [abs_of_nonpos t]; linarith
  · rw [min_eq_right h,min_eq_right k,max_eq_left (sub_nonneg.mpr h),
        max_eq_left (sub_nonneg.mpr k),max_eq_right (sub_nonpos.mpr h),
        max_eq_right (sub_nonpos.mpr k),sub_self,abs_zero]
    rcases le_total 0 (a-b-(c-d)) with t|t
    · rw [abs_of_nonneg t]; linarith
    · rw [abs_of_nonpos t]; linarith

-- M is the total common packet weight, B the sum over packets of
-- their maximum entries, T the coherence envelope after translation.
theorem oneStep (r n k h loss lam F G T M B : ℝ)
    (hn : 0≤n) (overlap : r^2/4-h≤M) (mass : M≤n*B)
    (split : F+B-k*(lam+3*h)≤T) (out : T≤G+k*(loss-lam)) :
    r^2 ≤ 4*n*(G-F+k*loss) + 4*(3*n*k+1)*h := by
  have hi : B≤G-F+k*loss+3*k*h := by linarith only [split,out]
  have aux := mul_le_mul_of_nonneg_left hi hn
  linarith only [overlap,mass,aux]

theorem nearReturn (r n k e loss F G : ℝ)
    (hn : 0≤n) (hk : 0≤k) (low : loss ≤ e) (change : G-F≤k*(e-loss))
    (prev : r^2 ≤ 4*n*(G-F+k*loss) + 4*(3*n*k+1)*sqrt (2*loss)) :
    r^2 ≤ 4*n*k*e + 4*(3*n*k+1)*sqrt (2*e) := by
  have a := mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt
    (show 2*loss≤2*e by linarith only [low]))
    (show 0≤4*(3*n*k+1) by nlinarith [mul_nonneg hn hk])
  linarith only [a,prev,mul_le_mul_of_nonneg_left change hn]

theorem exactReturn (r n k : ℝ)
    (bound : r^2 ≤ 4*n*k*0 + 4*(3*n*k+1)*sqrt (2*0)) :
    r=0 := by
  simp only [mul_zero, Real.sqrt_zero,add_zero] at bound
  nlinarith [sq_nonneg r]

theorem repeated (r loss F : ℕ → ℝ) (n k : ℝ)
    (step : ∀ i, (r i)^2 ≤ 4*n*(F (i+1)-F i+k*loss i)
         + 4*(3*n*k+1)*sqrt (2*loss i)) (m : ℕ) :
    ∑ i ∈ range m, (r i)^2 ≤
      4*n*(F m-F 0+k*∑ i ∈ range m, loss i) +
      4*(3*n*k+1)*∑ i ∈ range m, sqrt (2*loss i) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ,sum_range_succ,sum_range_succ]
    linarith only [ih,step m]

theorem lifetime (n k S C D F G m : ℝ)
    (hn : 0≤n) (hk : 0≤k) (hF : 0≤F) (hG : G≤k*(1-C))
    (cs : D^2 ≤ 2*m) (h : S≤4*n*(G-F+k*C)+4*(3*n*k+1)*D) :
    S ≤ 4*n*k + 4*(3*n*k+1)*sqrt (2*m) := by
  have hb := Real.sqrt_le_sqrt cs
  rw [Real.sqrt_sq_eq_abs] at hb
  have hi := mul_le_mul_of_nonneg_left ((le_abs_self D).trans hb)
    (show 0≤4*(3*n*k+1) by nlinarith [mul_nonneg hn hk])
  have h1 := mul_le_mul_of_nonneg_left hG hn
  linarith only [h,hi,h1,mul_nonneg hn hF]

def price (n i : ℝ) := 2*i*(n-1-i)+n*(2+sqrt 2)

theorem interior (n i : ℝ) :
    price n i - (price n (i-1)+2*price n i+price n (i+1))/4 = 1 := by
  unfold price
  ring

theorem reflect (n i : ℝ) :
    price n (n-1-i)=price n i := by
  unfold price
  ring

theorem boundary (n : ℝ) :
    price n 0 - ((1+sqrt 2)*price n 0+price n 1)/4 = 1 := by
  unfold price
  have h : (sqrt 2)^2=2 := Real.sq_sqrt (by norm_num)
  linear_combination -n/4*h

theorem point :
    price 1 0 - 2*(sqrt 2)*price 1 0/4=1 := by
  unfold price
  have h : (sqrt 2)^2=2 := Real.sq_sqrt (by norm_num)
  linear_combination -1/2*h

theorem priceTotal (n : ℝ) (m : ℕ) :
    ∑ i ∈ range m, price n i =
    (m:ℝ)*(n*(2+sqrt 2)+(m-1)*(n-1)-(m-1)*(2*m-1)/3) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ,ih]
    push_cast
    unfold price
    ring

theorem equalInitial (n : ℕ) :
    ∑ i ∈ range n, price n i =
    (n:ℝ)*((n-1)*(n-2)/3+n*(2+sqrt 2)) := by
  rw [priceTotal]
  ring

theorem balance (C P : ℕ → ℝ)
    (step : ∀ j, P j - P (j+1) = C j) (m : ℕ) :
    ∑ j ∈ range m, C j = P 0 - P m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ,ih,←step m]
    ring

end
end LadderReturn

#print axioms LadderReturn.energy
#print axioms LadderReturn.drift
#print axioms LadderReturn.halfDrift
#print axioms LadderReturn.fullDrift
#print axioms LadderReturn.intervalLocal
#print axioms LadderReturn.intervalGain
#print axioms LadderReturn.packet
#print axioms LadderReturn.splitVariation
#print axioms LadderReturn.oneStep
#print axioms LadderReturn.nearReturn
#print axioms LadderReturn.exactReturn
#print axioms LadderReturn.repeated
#print axioms LadderReturn.lifetime
#print axioms LadderReturn.interior
#print axioms LadderReturn.reflect
#print axioms LadderReturn.boundary
#print axioms LadderReturn.point
#print axioms LadderReturn.priceTotal
#print axioms LadderReturn.equalInitial
#print axioms LadderReturn.balance
