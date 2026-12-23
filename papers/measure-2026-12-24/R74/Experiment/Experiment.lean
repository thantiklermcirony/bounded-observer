import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace Experiment
noncomputable def price (d x : ℝ) := d*(x-x^2/2)

theorem signedBalance (k h s l r n d f u v : ℝ)
    (charge : k*(l+r-2*s)+f=h*(2*n-l-r)+u+v) :
    k*((l-s)^2-(r-s)^2)/2+h*((n-l)^2-(n-r)^2)/2+
     price d u-price d v-price d f =
    price d u-price d v-price d f+(l-r)*(u+v-f)/2 := by
  linear_combination (l-r)/2*charge

theorem priceFloor (d t v : ℝ) (hd : 0 < d) (ht : t ≤ d/4)
    (hv : 0 ≤ v) (hm : v ≤ 1/4) : 3*d*v/4 ≤ price d v - t*v/2 := by
  unfold price
  nlinarith [mul_le_mul_of_nonneg_right ht hv,
    mul_nonneg hd.le (mul_nonneg hv (sub_nonneg.mpr hm))]

theorem stepFloor (d t u f : ℝ) (hd : 0 < d) (ht : 0 ≤ t)
    (hu : u ≤ 1/4) (hf : f ≤ 1/4) (h : u ≤ f) :
    3*d*(f-u)/4 ≤ price d f+t*f/2-(price d u+t*u/2) := by
  unfold price
  nlinarith [mul_nonneg ht (sub_nonneg.mpr h),
    mul_nonneg (mul_nonneg hd.le (sub_nonneg.mpr h))
      (show 0 ≤ 1/2-f-u by linarith)]

theorem lossFloor (d t u v f : ℝ) (hd : 0 < d) (ht : 0 ≤ t)
    (he : t ≤ d/4) (hu : u ≤ 1/4) (hf : f ≤ 1/4) (h : u ≤ f)
    (hv : 0 ≤ v) (hm : v ≤ 1/4) :
    price d u-price d v-price d f+t*(u+v-f)/2 ≤ -(3*d*(f-u+v)/4) := by
  linarith [stepFloor d t u f hd ht hu hf h,priceFloor d t v hd he hv hm]

theorem noAbsorption (d t u v f : ℝ) (hd : 0 < d) (ht : 0 ≤ t)
    (he : t ≤ d/4) (hu : u ≤ 1/4) (hf : f ≤ 1/4)
    (hv : 0 ≤ v) (hm : v ≤ 1/4) (con : price d u-price d v-price d f+t*(u+v-f)/2=0) :
    f ≤ u := by
  by_cases h : f ≤ u
  · exact h
  have hl := lt_of_not_ge h
  have a := lossFloor d t u v f hd ht he hu hf hl.le hv hm
  linarith [mul_pos hd (show 0 < f-u+v by linarith)]

theorem noScattering (d t u v f : ℝ) (hd : 0 < d) (ht : 0 ≤ t)
    (he : t ≤ d/4) (hu : u ≤ 1/4) (hf : f ≤ 1/4)
    (hv : 0 ≤ v) (hm : v ≤ 1/4) (con : price d u-price d v-price d f+t*(u+v-f)/2=0)
    (hn : u+v ≤ f) : u=f ∧ v=0 := by
  have a := noAbsorption d t u v f hd ht he hu hf hv hm con
  constructor <;> linarith

def quadratic (a b j : ℤ) : ℤ :=
  a*(524288-a)-b*(524288-b)-j*(524288-j)

theorem latticeFactor (d c a b j : ℝ) :
    price d (a/262144)-price d (b/262144)-price d (j/262144)+
      d*c*(j/262144)*((a+b-j)/262144)/2 =
    d/(2*262144^2)*(a*(524288-a)-b*(524288-b)-j*(524288-j)+c*j*(a+b-j)) := by
  unfold price
  ring

theorem integerLock (x y : ℤ) (low : -6807669190977 < y) (high : y < 6807669190977)
    (bal : 6807669190977*x+6505915187200*y = 0) : y=0 := by
  let z := -1736332454410*x - 1659368481087*y
  have hz : y = 6807669190977*z := by
    unfold z
    linear_combination 1736332454410*bal
  rcases lt_trichotomy z 0 with h|h|h
  · linarith only [hz,low,show z ≤ -1 from Int.le_sub_one_of_lt h]
  · rw [hz, h,mul_zero]
  · linarith only [hz,high,show 1 ≤ z from Int.add_one_le_of_lt h]

theorem wordForced (a b j : ℤ) (ha : 0 ≤ a) (ha' : a < 65536)
    (hb : 0 ≤ b) (hb' : b < 65536) (hj : 0 < j) (hj' : j < 65536)
    (bal : 6807669190977*quadratic a b j+6505915187200*(j*(a+b-j))=0) :
    a=j ∧ b=0 := by
  have h1 : -65536 ≤ a+b-j := by linarith only [ha,hb,hj']
  have h2 : a+b-j ≤ 131072 := by linarith only [ha',hb',hj]
  have lo : -6807669190977 < j*(a+b-j) := by
    linarith only [hj',mul_le_mul_of_nonneg_left h1 hj.le]
  have hi : j*(a+b-j) < 6807669190977 := by
    linarith only [hj',mul_le_mul_of_nonneg_left h2 hj.le]
  have h0 := integerLock _ _ lo hi bal
  have he := (mul_eq_zero.mp h0).resolve_left hj.ne'
  rw [h0] at bal
  have e : quadratic a b j=0 := by linarith only [bal]
  unfold quadratic at e
  have z : (2*(524288-j))*b=0 := by
    linear_combination -e + (524288-a+b-j)*he
  have h := (mul_eq_zero.mp z).resolve_left (by linarith only [hj'])
  constructor <;> linarith only [h,he]

theorem zeroWord (a b : ℤ) (ha : a<65536) (hb : b<65536)
    (bal : quadratic a b 0=0) : a=b := by
  unfold quadratic at bal
  have h : (a-b)*(524288-a-b)=0 := by linear_combination bal
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (by omega))

theorem reportError (ready miss bad : ℝ) (h : ready+miss=1)
    (hb : 0 ≤ bad) (hm : 0 ≤ miss) :
    1-ready*(1-bad) ≤ miss+bad := by
  rw [show ready = 1-miss by linarith]
  nlinarith

#print axioms signedBalance
#print axioms priceFloor
#print axioms stepFloor
#print axioms lossFloor
#print axioms noAbsorption
#print axioms noScattering
#print axioms latticeFactor
#print axioms integerLock
#print axioms wordForced
#print axioms zeroWord
#print axioms reportError
end Experiment
