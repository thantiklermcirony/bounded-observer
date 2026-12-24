import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Delay
noncomputable section

theorem separate (a b S T : ℂ) (u v : ℝ) (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1)
    (p : ‖a*S - T‖ ≤ u) (q : ‖b*S - T‖ ≤ v) :
    ‖a-b‖*‖S‖ ≤ u+v ∧ ‖a-b‖*‖T‖ ≤ u+v := by
  constructor
  · rw [← norm_mul, show (a-b)*S = (a*S-T)-(b*S-T) by ring]
    exact (norm_sub_le _ _).trans (add_le_add p q)
  · rw [← norm_mul, show (a-b)*T = b*(a*S-T) - a*(b*S-T) by ring]
    apply (norm_sub_le _ _).trans
    rw [norm_mul,norm_mul]
    exact add_le_add ((mul_le_of_le_one_left (norm_nonneg _) hb).trans p)
      ((mul_le_of_le_one_left (norm_nonneg _) ha).trans q)

theorem crossed (a b S T : ℂ) (u v : ℝ) (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1)
    (p : ‖a*S - T‖ ≤ u) (q : ‖b*T - S‖ ≤ v) :
    ‖a*b-1‖*‖S‖ ≤ u+v ∧ ‖a*b-1‖*‖T‖ ≤ u+v := by
  constructor
  · rw [← norm_mul, show (a*b-1)*S = b*(a*S-T)+(b*T-S) by ring]
    apply (norm_add_le _ _).trans
    rw [norm_mul]
    exact add_le_add ((mul_le_of_le_one_left (norm_nonneg _) hb).trans p) q
  · rw [← norm_mul, show (a*b-1)*T = (a*S-T)+a*(b*T-S) by ring]
    apply (norm_add_le _ _).trans
    rw [norm_mul]
    exact add_le_add p ((mul_le_of_le_one_left (norm_nonneg _) ha).trans q)

theorem pairedMean (p q t : ℝ) :
    p*q*(1-t)^2 + (p*(1-q)+(1-p)*q)*(1-t)*(-t) + (1-p)*(1-q)*t^2 =
    (p-t)*(q-t) := by ring

theorem oneSetting (p t : ℝ) :
    p*p*(1-t)^2 + (p*(1-p)+(1-p)*p)*(1-t)*(-t) + (1-p)*(1-p)*t^2 =
    (p-t)^2 := by rw [pairedMean,sq]

theorem interiorZero (a b S T : ℂ) (hne : a ≠ b)
    (p : a*S = T) (q : b*S = T) : S = 0 ∧ T = 0 := by
  have h : (a-b)*S = 0 := by rw [sub_mul,p,q,sub_self]
  have hs := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hne)
  exact ⟨hs,by rw [← p,hs,mul_zero]⟩

-- A Julia inequality evaluated at height v gives the input hj.
theorem delayBound (r M K D : ℝ) (hr : 0 ≤ r) (hm : r ≤ M) (hM : M < 1)
    (hK : 0 < K) (hj : K*(1-r)^2 ≤ D*(1-r^2)) :
    K*(1-M)/(1+M) ≤ D := by
  have h : 0 < 1-r := by linarith
  have d : 0 ≤ D := by
    by_contra! bad
    have t := mul_neg_of_neg_of_pos bad (show 0 < 1-r^2 by nlinarith)
    nlinarith [mul_nonneg hK.le (sq_nonneg (1-r))]
  have q : K*(1-r) ≤ D*(1+r) := by
    apply (mul_le_mul_iff_left₀ h).mp
    nlinarith
  apply (div_le_iff₀ (by linarith : 0 < 1+M)).mpr
  nlinarith

theorem quantitative (a b S T : ℂ) (u v K L D E : ℝ)
    (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1) (sep : 0 < ‖a-b‖)
    (p : ‖a*S - T‖ ≤ u) (q : ‖b*S - T‖ ≤ v)
    (small : 2*(u+v) ≤ ‖a-b‖) (hK : 0 < K) (step : L ≤ K)
    (hs : K*(1-‖S‖)^2 ≤ D*(1-‖S‖^2))
    (ht : K*(1-‖T‖)^2 ≤ E*(1-‖T‖^2)) :
    L/3 ≤ min D E := by
  have sub (x d : ℝ) (hx : 0 ≤ x) (me : ‖a-b‖*x ≤ u+v)
      (hj : K*(1-x)^2 ≤ d*(1-x^2)) : L/3 ≤ d := by
    have h : x ≤ 1/2 := by
      apply (mul_le_mul_iff_right₀ sep).mp
      linarith
    have e := delayBound x (1/2) K d hx h (by norm_num) hK hj
    norm_num at e
    linarith only [e,step]
  obtain ⟨m,n⟩ := separate a b S T u v ha hb p q
  exact le_min (sub _ _ (norm_nonneg _) m hs) (sub _ _ (norm_nonneg _) n ht)

end
end Delay

#print axioms Delay.separate
#print axioms Delay.crossed
#print axioms Delay.pairedMean
#print axioms Delay.oneSetting
#print axioms Delay.interiorZero
#print axioms Delay.delayBound
#print axioms Delay.quantitative
