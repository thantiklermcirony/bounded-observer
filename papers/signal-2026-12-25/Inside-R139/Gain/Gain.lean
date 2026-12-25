import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Gain
noncomputable section

-- Two independent cubic vertices have equal normalized strength.
theorem carriers (w k a g : ℝ) (energy : k+a=w) (shell : a^2=k^2+4)
    (mass : w^2=8) :
    w*k=2 ∧ 8*g/(w*k)=4*g ∧ 16*g/(w*(w/2))=4*g := by
  have t : w*k=2 := by
    rw [← energy] at mass ⊢
    nlinarith
  have z : w*(w/2)=4 := by nlinarith
  rw [t,z]
  exact ⟨rfl, by ring, by ring⟩

-- X derivatives of rotated spatial vector (f,b), Y=T F + p F + q J F.
def left (t f b p q : ℝ) := (t+p)*f+q*b
def right (t f b p q : ℝ) := (t+p)*b-q*f

theorem secular (t f b p q c : ℝ) (unit : f^2+b^2=1)
    (df db dp dq : ℝ) (a : df=c*b) (d : db= -c*f)
    (e : dp= -f^2+3*b^2) (h : dq= -4*f*b) :
    f+(dp*f+(t+p)*df+dq*b+q*db)=c*right t f b p q ∧
    3*b-(dp*b+(t+p)*db-dq*f-q*df)=c*left t f b p q := by
  rw [a,d,e,h]
  unfold left right
  constructor
  · linear_combination -f*unit
  · linear_combination -3*b*unit

theorem upper (t f b : ℝ) (hf : 0≤f) (hb : 0≤b) (lf : f≤1) (lb : b≤1) :
    f+t*(f*b*b) ≥ f*b*(1+t*b) ∧ 3*b-t*(-f*b*f) ≥ f*b*(1+t*f) := by
  constructor
  · nlinarith [mul_nonneg hf (sub_nonneg.mpr lb)]
  · nlinarith [mul_nonneg hb (sub_nonneg.mpr lf)]

theorem initial (p q f b m : ℝ) (hp : p≤0) (hq : q≤0) (hh : -m≤q)
    (hf : 0≤f) (lf : f≤1) (hb : 0≤b) :
    left 0 f b p q ≤ 0 ∧ right 0 f b p q ≤ m := by
  unfold left right
  constructor
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg hp hf,mul_nonpos_of_nonpos_of_nonneg hq hb]
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg hp hb,
      mul_nonpos_of_nonpos_of_nonneg hq (sub_nonneg.mpr lf)]

-- f,b and p,q satisfy these elementary exponential-tail inequalities on [0,T].
theorem pointwise (t x f b p q z m : ℝ) (hm : 0≤m) (hx : 0≤x) (ht : x≤t)
    (hf : 0≤f) (lf : f≤1) (hb : 0≤b) (h : b≤z)
    (a : 1-z^2/2 ≤ f) (e : -x-2*z^2 ≤ p) (l : -m≤q) :
    t-x-(t/2+2)*z^2-m*z ≤ left t f b p q := by
  unfold left
  nlinarith only [mul_le_mul_of_nonneg_right e hf,
    mul_le_mul_of_nonneg_left a (sub_nonneg.mpr ht),
    mul_le_mul_of_nonneg_right l hb,mul_le_mul_of_nonneg_left h hm,
    mul_le_mul_of_nonneg_left lf (sq_nonneg z),mul_nonneg hx (sq_nonneg z)]

theorem integrated (t m e h : ℝ) (ht : 0≤t) (hm : 0≤m) (he : 0≤e) (hh : 0≤h) :
    t^2/2-t/4-1-m ≤ t^2/2-(t/2+2)*((1-h)/2)-m*(1-e) := by
  nlinarith [mul_nonneg hm he,mul_nonneg ht hh]

-- Exact exponential solution for the envelope above threshold.
theorem growth (rho d s th z a b : ℝ) (ha : z*b=(1-th)*a)
    (hb : z*a=(1+th)*b)
    (sd : d+s=rho-1/2) (ds : 3*s-d=rho-1/2) :
    s*a+(d+1/2-rho*th)*a=rho*z*b ∧
    3*s*b-(d-1/2-rho*th)*b=rho*z*a := by
  constructor
  · linear_combination a*sd-rho*ha
  · linear_combination b*ds-rho*hb

-- Uniform lower slope after twelve slow units for m=2π.
theorem simple (t m : ℝ) (ht : 12≤t) (u : m≤7) :
    t/40*(m*(2*t+5)) ≤ t^2/2-t/4-1-m := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr ht),
    mul_le_mul_of_nonneg_right u (show 0≤t^2 by positivity),
    mul_le_mul_of_nonneg_right u (show 0≤t by linarith)]

theorem rootBound (t : ℝ) (h : 0≤t) :
    Real.sqrt ((t+2)*(4*t+9)) ≤ 2*t+5 := by
  have n : 0 ≤ (t+2)*(4*t+9) := by positivity
  nlinarith [Real.sq_sqrt n]

-- From the projected field and normalization estimates to spontaneous occupation.
theorem cost (t m beta n : ℝ) (ht : 12≤t) (hm : 0<m) (u : m≤7)
    (proj : t^2/2-t/4-1-m ≤ beta*(m*Real.sqrt ((t+2)*(4*t+9))))
    (noise : beta^2 ≤ n) : t/40 ≤ beta ∧ (t/40)^2 ≤ n := by
  have tn : 0≤t := by linarith
  have a := simple t m ht u
  have b := mul_le_mul_of_nonneg_left (rootBound t tn) hm.le
  have c := mul_le_mul_of_nonneg_left b (show 0≤t/40 by positivity)
  have d : t/40 ≤ beta := by
    apply le_of_mul_le_mul_right (le_trans c (le_trans a proj))
    positivity
  exact ⟨d, by nlinarith [mul_nonneg (sub_nonneg.mpr d) (show 0≤beta+t/40 by linarith)]⟩

-- Joint budget version. The real overlap is the in-phase part of the conjugating
-- derivative. The energy budget includes all the other degrees of freedom.
theorem recordBudget {ι : Type} (s : Finset ι) (x y : ι → ℝ) (t m price E : ℝ)
    (ht : 12≤t) (hm : 0<m) (u : m≤7)
    (norm : ∑ i ∈ s, x i ^ 2 = 1)
    (response : t^2/2-t/4-1-m ≤
      (∑ i ∈ s, x i*y i)*(m*Real.sqrt ((t+2)*(4*t+9))))
    (positive : 0≤price) (available : price*(∑ i ∈ s, y i^2) ≤ E) :
    price*(t/40)^2 ≤ E := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq s x y
  rw [norm,one_mul] at h
  have limit := (cost t m _ _ ht hm u response h).2
  exact le_trans (mul_le_mul_of_nonneg_left limit positive) available

end
end Gain

#print axioms Gain.carriers
#print axioms Gain.secular
#print axioms Gain.upper
#print axioms Gain.initial
#print axioms Gain.pointwise
#print axioms Gain.integrated
#print axioms Gain.growth
#print axioms Gain.simple
#print axioms Gain.rootBound
#print axioms Gain.cost
#print axioms Gain.recordBudget
