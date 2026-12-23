import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace Arrival

theorem nullLaw (t w a b ab : ℝ) (ht : 0<t)
    (eq : 4*t*ab= -w*(a+b)) :
    ab+w*a/(4*t)= -w*b/(4*t) := by
  field_simp
  linarith

theorem shearIdentity (a b c t : ℝ) (ht : 0<t) :
    2*(1/(4*t)+t*(a+b)/2-1/(4*t)+t*c)/t=a+b+2*c ∧
    2*(1/(4*t)+t*(a+b)/2-1/(4*t)-t*c)/t=a+b-2*c := by
  constructor <;> field_simp <;> ring

theorem mixedTide (a b t : ℝ) :
    -2*(-1/(4*t^2)+(b-a)/2+1/(4*t^2))=a-b := by
  ring

theorem determinant (a b c d : ℝ) :
    (a*d-b*c)^2+(a*c+b*d)^2=(a^2+b^2)*(c^2+d^2) := by ring

theorem rotateNorm (a b c s : ℝ) (h : c^2+s^2=1) :
    (a*c+b*s)^2+(b*c-a*s)^2=a^2+b^2 := by
  linear_combination (a^2+b^2) * h

theorem frameConnection (a b c d k : ℝ) :
    k*(c*b-a*d)= -k*(a*d-b*c) := by ring

theorem constantLine (a b c d : ℝ) (h : a*d-b*c=0) (k l : ℝ) :
    k*(a*d-b*c)=l*(a*d-b*c) := by rw [h]; ring

theorem twoSamples (q δ a b : ℝ) :
    (q*b-δ)-(q*a-δ)=q*(b-a) := by ring

theorem firstThreshold (r t z : ℝ)
    (ht : t≤r*85/100) (hz : z≤t+15/100000)
    (h : 228/1000≤z) : 1/4<r := by linarith

theorem lastThreshold (r t z : ℝ)
    (ht : 75/100*(r-1/4)≤t) (hz : t-15/100000≤z)
    (h : z≤362/1000) : r<3/4 := by linarith

theorem riseTime (d : ℝ)
    (h : 358/1000-232/1000≤(85/100+11/100000)*d) :
    11/100≤(75/100-11/100000)*d := by linarith

theorem productGap (a b c d : ℝ)
    (ha : 228/1000≤a) (hb : a≤232/1000)
    (hc : 358/1000≤c) (hd : 358/1000≤d) (hu : 11/100≤d-b) :
    (358/1000-232/1000)*(358/1000)+(11/100)*(228/1000) ≤ c*d-a*b := by
  have h₁ : 358/1000-232/1000 ≤ c-a := by linarith
  have h₂ : 0≤d := by linarith
  have h₃ : 0≤a := by linarith
  nlinarith [mul_le_mul_of_nonneg_right h₁ h₂, mul_le_mul_of_nonneg_right hu h₃]

theorem timeCorrection (a b t u : ℝ) (ht : 0<t) (hu : 0<u) :
    b/u-a/t=(b-a)/u - a*(u-t)/(t*u) := by
  field_simp
  ring

theorem nestedError (f j : ℝ) (h : |j-f|≤1/1000) : j≤f+1/1000 := by
  rw [abs_le] at h
  linarith

theorem cosineDefect (x : ℝ) (h : |x|≤48/100) : x^2/2 ≤ 12/100 := by
  rw [abs_le] at h
  nlinarith

theorem cosineBudget (q f j γ : ℝ) (hq : |q|≤2)
    (h : |j-f|≤1/1000)
    (hz : |γ-q*j|≤2*(12/100)*j) :
    |γ-q*f|≤2*(1/1000+12/100*(f+1/1000)) := by
  have hb := nestedError f j h
  have ha : |q*(j-f)|≤2*(1/1000) := by
    rw [abs_mul]
    exact mul_le_mul hq h (abs_nonneg _) (by norm_num)
  rw [abs_le] at ha hz ⊢
  constructor <;> linarith

theorem classMargin (f h θ γ q : ℝ)
    (hf : 43/1000≤f) (hm : |h-f|≤2/10000) (hq : |q|≤2)
    (hθ : |θ-γ|≤26/10000)
    (hγ : |γ-q*f|≤2*(1/1000+12/100*(f+1/1000))) :
    |θ/h-q|<37/100 := by
  have hr : |q*(h-f)|≤2*(2/10000) := by
    rw [abs_mul]
    exact mul_le_mul hq hm (abs_nonneg _) (by norm_num)
  rw [abs_le] at hr hm hθ hγ
  have hp : 0<h := by linarith
  rw [abs_lt]
  constructor
  · rw [lt_sub_iff_add_lt,lt_div_iff₀ hp]
    linarith
  · rw [sub_lt_iff_lt_add,div_lt_iff₀ hp]
    linarith

theorem remoteInference (f h θ γ q j : ℝ)
    (hf : 43/1000≤f) (hm : |h-f|≤2/10000) (hq : |q|≤2)
    (hθ : |θ-γ|≤26/10000)
    (hj : |j-f|≤1/1000) (hz : |γ-q*j|≤2*(12/100)*j) :
    |θ/h-q|<37/100 := by
  exact classMargin f h θ γ q hf hm hq hθ (cosineBudget q f j γ hq hj hz)

theorem disjoint (p q x : ℝ) (h : 1≤|p-q|)
    (a : |x-p|<37/100) : 63/100 < |x-q| := by
  have hb := abs_add_le (p-x) (x-q)
  rw [sub_add_sub_cancel,abs_sub_comm p x] at hb
  linarith

end Arrival

#print axioms Arrival.nullLaw
#print axioms Arrival.shearIdentity
#print axioms Arrival.mixedTide
#print axioms Arrival.determinant
#print axioms Arrival.rotateNorm
#print axioms Arrival.frameConnection
#print axioms Arrival.constantLine
#print axioms Arrival.twoSamples
#print axioms Arrival.firstThreshold
#print axioms Arrival.lastThreshold
#print axioms Arrival.riseTime
#print axioms Arrival.productGap
#print axioms Arrival.timeCorrection
#print axioms Arrival.nestedError
#print axioms Arrival.cosineDefect
#print axioms Arrival.cosineBudget
#print axioms Arrival.classMargin
#print axioms Arrival.remoteInference
#print axioms Arrival.disjoint
