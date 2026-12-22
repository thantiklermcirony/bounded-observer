import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Contrapose

namespace Resolution

theorem bound {p q x y c s : ℝ} (unit : p^2+q^2=1)
    (prior : x^2+y^2=1) (step : c^2+s^2=1)
    (px : 0 ≤ x) (py : 0 ≤ y) (positive : 0 < c) (ps : 0 ≤ s)
    (early : x*s ≤ y*c) (angle : c ≤ x*p+y*q) :
    p ≤ x*c+y*s := by
  let a := x*c+y*s
  let b := y*c-x*s
  have h : a^2+b^2=1 := by
    calc
      _ = (x^2+y^2)*(c^2+s^2) := by unfold a b; ring
      _ = 1 := by rw [prior,step]; norm_num
  have pa : 0 ≤ a := add_nonneg (mul_nonneg px positive.le) (mul_nonneg py ps)
  have pb : 0 ≤ b := sub_nonneg.mpr early
  by_contra! bad
  have hp : a < p := bad
  have hq : q < b := by
    by_contra! contra
    nlinarith [mul_pos (sub_pos.mpr hp) (show 0 < p+a by linarith),
      mul_nonneg (sub_nonneg.mpr contra) (show 0 ≤ q+b by linarith)]
  have v : a*p+b*q < 1 := by nlinarith [sq_pos_of_pos (sub_pos.mpr hp), sq_nonneg (b-q)]
  have w : a*q-b*p ≤ 0 := by
    nlinarith [mul_nonneg pa (sub_pos.mpr hq).le,mul_nonneg pb (sub_pos.mpr hp).le]
  have id : c*(a*p+b*q)+s*(a*q-b*p)=x*p+y*q := by
    calc
      _ = (x*p+y*q)*(c^2+s^2) := by unfold a b; ring
      _ = _ := by rw [step,mul_one]
  linarith [mul_lt_mul_of_pos_left v positive,mul_nonpos_of_nonneg_of_nonpos ps w]

theorem witness {x y c s : ℝ} (h : x^2+y^2=1) (g : c^2+s^2=1) :
    (x*c+y*s)^2+(y*c-x*s)^2=1 ∧ x*(x*c+y*s)+y*(y*c-x*s)=c := by
  constructor
  · calc
      _ = (x^2+y^2)*(c^2+s^2) := by ring
      _ = 1 := by rw [h,g]; norm_num
  · calc
      _ = (x^2+y^2)*c := by ring
      _ = c := by rw [h,one_mul]

theorem attained {p q x y c s : ℝ} (unit : p^2+q^2=1)
    (prior : x^2+y^2=1) (step : c^2+s^2=1) (pp : 0 ≤ p)
    (px : 0 ≤ x) (py : 0 ≤ y) (positive : 0 < c) (ps : 0 ≤ s)
    (early : x*s ≤ y*c) (angle : c ≤ x*p+y*q) :
    p^2 ≤ (x*c+y*s)^2 := by
  have h := bound unit prior step px py positive ps early angle
  nlinarith

theorem overlap {M k : ℝ} (hk : (M-1)*k = -1) :
    1 + (M-1)*k = 0 := by linarith

theorem speed {p q x y c : ℝ} (unit : p^2+q^2=1)
    (angle : c ≤ x*p+y*q) (h : p=1) : c ≤ x := by
  have z : q=0 := by rw [h] at unit; nlinarith
  simpa [h,z] using angle

end Resolution

#print axioms Resolution.bound
#print axioms Resolution.witness
#print axioms Resolution.attained
#print axioms Resolution.overlap
#print axioms Resolution.speed
