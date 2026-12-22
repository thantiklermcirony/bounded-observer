import Mathlib
namespace ThreePairs
open Real
noncomputable def a : ℝ := (51/100)^2*(48/100)
noncomputable def b : ℝ := (49/100)^2*(52/100)
noncomputable def gap := log (b/a)
noncomputable def minus (c : ℝ) := (a+b)/2 - sqrt (a*b)*c

theorem values : a=31212/250000 ∧ b=31213/250000 ∧ b/a=31213/31212 := by
  norm_num [a,b]

theorem logbound : 0<gap ∧ gap≤1/31212 := by
  unfold gap
  rw [values.2.2]
  constructor
  · exact log_pos (by norm_num)
  · linarith [log_le_sub_one_of_pos (by norm_num : 0<(31213/31212:ℝ))]

theorem root : 12484999998/100000000000 ≤ sqrt (a*b) ∧ sqrt (a*b) ≤ 12485/100000 := by
  rw [values.1,values.2.1,le_sqrt (by norm_num) (by norm_num),
    sqrt_le_iff]
  norm_num

theorem aligned (t : ℝ) (ht : |t| ≤ 100) : minus (cos (t*gap)) < 641/1000000000 := by
  have z : |t*gap| ≤ 100/31212 := by
    rw [abs_mul,abs_of_pos logbound.1]
    nlinarith [logbound.1,logbound.2,abs_nonneg t]
  have c : 1-(100/31212:ℝ)^2/2 ≤ cos (t*gap) := by
    have d : (t*gap)^2 ≤ (100/31212:ℝ)^2 := sq_le_sq.mpr (by rwa [abs_of_pos (by norm_num : (0:ℝ)<100/31212)])
    rw [show t*gap=2*(t*gap/2) by ring,cos_two_mul_eq_one_sub]
    nlinarith [Real.sin_sq_le_sq (x:=t*gap/2)]
  have h := mul_le_mul root.1 c (by norm_num) (sqrt_nonneg _)
  unfold minus
  linarith [values.1,values.2.1]

theorem split : 24969/100000 < minus (-1) := by
  unfold minus
  linarith [values.1,values.2.1,root.1]

theorem missed : (1-minus (-1))^32 < 102/1000000 := by
  have p : 0 ≤ 1-minus (-1) := by
    unfold minus
    linarith [root.2,values.1,values.2.1]
  have z := pow_le_pow_left₀ p (show 1-minus (-1) ≤ 1-24969/100000 by linarith [split]) 32
  exact z.trans_lt (by norm_num)

theorem falseAlarm {r : ℝ} (h : r ≤ 641/1000000000) :
    1-(1-r)^32 < 21/1000000 := by
  have a := one_add_mul_le_pow (show -2 ≤ -r by linarith) 32
  rw [← sub_eq_add_neg] at a
  norm_num only [Nat.cast_ofNat] at a
  linarith

end ThreePairs

#print axioms ThreePairs.values
#print axioms ThreePairs.logbound
#print axioms ThreePairs.root
#print axioms ThreePairs.aligned
#print axioms ThreePairs.split
#print axioms ThreePairs.missed
#print axioms ThreePairs.falseAlarm
