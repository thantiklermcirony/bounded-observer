import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

/- R121. Real scalar and finite algebra of the positive completion, exact
   energy and phase, and numerical error margin. The analytic arguments,
   representation, measurement and field dynamics are written mathematics. -/
namespace Copies

theorem spread {ι : Type} [Fintype ι] (f : ι → ℝ) (z : ℝ)
    (h : ∑ i, f i = (Fintype.card ι : ℝ)*z) :
    ∑ i, (f i-z)^2 = ∑ i, (f i)^2 - (Fintype.card ι : ℝ)*z^2 := by
  simp only [sub_sq,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.sum_mul,
    ← Finset.mul_sum, h, Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
  ring

theorem positive_step (b a k w : ℝ) (hb : b^2 < 1) (ha : 2*a=1-b^2)
    (hk : k=1-a) (hw : 2*k*w=a^2) : 0 < a ∧ 0 < k ∧ 0 < w := by
  have ap : 0 < a := by linarith
  have kp : 0 < k := by nlinarith [sq_nonneg b]
  refine ⟨ap,kp,?_⟩
  by_contra h
  have hn := le_of_not_gt h
  nlinarith only [hw,mul_nonpos_of_nonneg_of_nonpos kp.le hn,mul_pos ap ap]

theorem square_form (b a k w r z t v : ℝ) (ha : 2*a=1-b^2)
    (hk : k=1-a) (hw : 2*k*w=a^2) :
    k*((r+b*z)^2-(a+w)*r^2+a*z^2+t*v) =
       (k*z+b*r)^2 + k*w*r^2 + k*t*v := by
  subst k
  linear_combination ((1-a)*z^2 - r^2)*ha - r^2*hw

theorem positive_form (b a k w r z t v : ℝ) (hb : b^2 < 1) (ha : 2*a=1-b^2)
    (hk : k=1-a) (hw : 2*k*w=a^2) (ht : 0 < t) (hv : 0 ≤ v)
    (nz : r ≠ 0 ∨ z ≠ 0 ∨ 0 < v) :
    0 < (r+b*z)^2-(a+w)*r^2+a*z^2+t*v := by
  obtain ⟨_,kp,wp⟩ := positive_step b a k w hb ha hk hw
  apply pos_of_mul_pos_right _ kp.le
  rw [square_form b a k w r z t v ha hk hw]
  have all := sq_nonneg (k*z+b*r)
  have rr := mul_nonneg (mul_pos kp wp).le (sq_nonneg r)
  have vv := mul_nonneg (mul_pos kp ht).le hv
  rcases nz with nr | nz | vp
  · linarith only [all,vv,mul_pos (mul_pos kp wp) (sq_pos_of_ne_zero nr)]
  · by_cases hr : r = 0
    · subst r
      simp only [mul_zero, add_zero] at *
      linarith only [vv,rr,sq_pos_of_ne_zero (mul_ne_zero kp.ne' nz)]
    · linarith only [all,vv,mul_pos (mul_pos kp wp) (sq_pos_of_ne_zero hr)]
  · linarith only [rr,all,mul_pos (mul_pos kp ht) vp]

theorem sector_square (s b z a w : ℝ) (hs : s^2=1) :
    (s+b*z)^2-(a+w)*s^2+a+w=(1+s*b*z)^2 := by
  linear_combination (1-a-w-b^2*z^2)*hs

theorem positive_root (s b z : ℝ) (hs : s^2=1)
    (hb : b^2 < 1) (hz : z^2 ≤ 1) : 0 < 1+s*b*z := by
  have h : (s*b*z)^2 < 1 := by
    rw [mul_pow,mul_pow,hs,one_mul]
    nlinarith only [hb,mul_le_mul_of_nonneg_left hz (sq_nonneg b)]
  nlinarith only [h,sq_nonneg (1+s*b*z)]

theorem quarter_turn (s b z x Ω p : ℝ) (h : 4*x*Ω*b=p) :
    x*Ω*(1+s*b*z) - x*Ω = p*s*z/4 := by
  linear_combination s*z/4*h

theorem attained (m b x Ω p : ℝ) (hm : m ≠ 0) (h : 4*x*Ω*b=p*m) :
    4*(Ω*b)^2/m*x^2=m*(p/2)^2 := by
  have e := congrArg (fun y : ℝ => y^2) h
  rw [div_mul_eq_mul_div,div_eq_iff hm]
  linear_combination e/4

theorem risk (q er dl : ℝ) (hq : q ≤ 5967/100000) (he : er ≤ 246/10000)
    (hd : dl ≤ 17/1000000) (nn : 0 ≤ q+er+dl) :
    (q+er+dl)^2 < 711/100000 := by
  have hh : q+er+dl < 843/10000 := by linarith
  nlinarith only [mul_nonneg nn (sub_nonneg.mpr hh.le),hh]

#print axioms spread
#print axioms positive_step
#print axioms square_form
#print axioms positive_form
#print axioms sector_square
#print axioms positive_root
#print axioms quarter_turn
#print axioms attained
#print axioms risk
end Copies
