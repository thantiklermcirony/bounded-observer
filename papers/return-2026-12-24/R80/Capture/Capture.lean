import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Capture
noncomputable section

-- Terminal couplings in the truncated chain eigenbasis.
theorem crossing (d b a : ℝ) (h : 2*d*a=b^2) (hd : d≠0) :
    a=b^2/(2*d) := by
  field_simp
  linarith

theorem dwell (d b a k t : ℝ) (h : 2*d*a=b^2)
    (diag : d*(t-1/k)=k*a/2) (hd : d ≠ 0) :
    t=1/k+k*b^2/(4*d^2) := by
  have e : t-1/k=k*b^2/(4*d^2) := by
    apply (eq_div_iff (show (4:ℝ)*d^2≠0 by positivity)).mpr
    linarith only [congrArg (fun v => v*(4*d)) diag,congrArg (fun v => v*k) h]
  linarith only [e]

theorem lowerBound (n b k : ℝ) (hn : 0 < n) (hb : 0 < b) (hk : 0 < k) :
    2*Real.sqrt (n*b) ≤ n/k+k*b := by
  apply le_of_mul_le_mul_right _ hk
  rw [add_mul,div_mul_cancel₀ _ hk.ne']
  have e := Real.sq_sqrt (le_of_lt (mul_pos hn hb))
  apply le_of_mul_le_mul_left _ hb
  linarith only [e, sq_nonneg (Real.sqrt (n*b)-k*b)]

theorem tight (n b k : ℝ) (hn : 0 < n) (hb : 0 < b) (hk : 0 < k) :
    2*Real.sqrt (n*b) = n/k+k*b ↔ k*b=Real.sqrt (n*b) := by
  have e := Real.sq_sqrt (le_of_lt (mul_pos hn hb))
  constructor
  · intro h
    have z : (k*b-Real.sqrt (n*b))^2=0 := by
      have g := congrArg (fun w => w*k) h
      simp only [add_mul,div_mul_cancel₀ _ hk.ne'] at g
      linarith only [e,congrArg (fun w => w*b) g]
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp z)
  intro h
  apply mul_right_cancel₀ hk.ne'
  rw [add_mul,div_mul_cancel₀ _ hk.ne']
  apply mul_left_cancel₀ hb.ne'
  linarith only [e, sq_nonneg (k*b-Real.sqrt (n*b)),
    show (k*b-Real.sqrt (n*b))^2=0 by rw [h,sub_self]; norm_num]

theorem rate (k : ℝ) (hk : 0 < k) :
    2*Real.sqrt (9*(134/735)) ≤ 9/k+k*(134/735) :=
  lowerBound 9 (134/735) k (by norm_num) (by norm_num) hk


theorem traceFromReady (p q H : ℝ) (h : H=q/4) : p*H=p*q/4 := by rw [h]; ring

end
end Capture

#print axioms Capture.crossing
#print axioms Capture.dwell
#print axioms Capture.lowerBound
#print axioms Capture.tight
#print axioms Capture.rate
#print axioms Capture.traceFromReady
