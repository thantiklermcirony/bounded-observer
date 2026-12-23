import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

open Set

namespace SingleReading

theorem sourceComparison (s t a b : ℝ) (hs : t≤s) (hb : 0≤a) :
    t*(a-b)≤s*a-t*b := by nlinarith

theorem densityComparison (a b x y : ℝ) (h : b≤a) (hx : 0≤x) :
    b*(x-y) ≤ a*x-b*y := by nlinarith

theorem kernel (u R : ℝ) (hu : 0<u) (h : u<R) :
    0<16*(u/R)^4*(1-(u/R)^2)^2 := by
  have hR : 0<R := by linarith
  have ht : u/R<1 := (div_lt_one hR).2 h
  have hz : 0<u/R := by positivity
  have hw : 0<1-(u/R)^2 := by nlinarith
  positivity

theorem integralRigidity {w f : ℝ → ℝ} {R : ℝ} (hR : 0<R)
    (hw : ContinuousOn w (Icc 0 R)) (hf : ContinuousOn f (Icc 0 R))
    (hn : ∀ x ∈ Icc 0 R, 0≤w x)
    (hp : ∀ x ∈ Ioo 0 R, 0<w x)
    (gap : ∀ x ∈ Icc 0 R, 0≤f x)
    (hz : (∫ x in (0:ℝ)..R, w x*f x)=0) :
    ∀ x ∈ Ioo 0 R, f x=0 := by
  intro x hx
  have hx' : x ∈ Icc 0 R := ⟨hx.1.le,hx.2.le⟩
  by_contra h
  have hp' : 0<f x := lt_of_le_of_ne (gap x hx') (Ne.symm h)
  have ht : (∫ _ in (0:ℝ)..R, (0:ℝ)) < ∫ y in (0:ℝ)..R, w y*f y := by
    apply intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt hR
      continuousOn_const (hw.mul hf)
    · intro y hy
      have hm : y ∈ Icc 0 R := ⟨hy.1.le,hy.2⟩
      exact mul_nonneg (hn y hm) (gap y hm)
    · exact ⟨x,hx',mul_pos (hp x hx) hp'⟩
  simp [hz] at ht

theorem weightedCertificate {w K : ℝ → ℝ} {R c e : ℝ}
    (hR : 0<R) (hw : ContinuousOn w (Icc 0 R)) (hK : ContinuousOn K (Icc 0 R))
    (hn : ∀ x ∈ Icc 0 R, 0≤w x) (hp : ∀ x ∈ Ioo 0 R, 0<w x)
    (hc : 0<c) (budget : c*(∫ x in (0:ℝ)..R, w x*|K x+1|) ≤ |e|)
    (he : e=0) : ∀ x ∈ Ioo 0 R, K x= -1 := by
  have hf : ContinuousOn (fun x => |K x+1|) (Icc 0 R) :=
    (hK.add continuousOn_const).abs
  have hm : 0≤∫ x in (0:ℝ)..R, w x*|K x+1| :=
    intervalIntegral.integral_nonneg hR.le (fun x hx => mul_nonneg (hn x hx) (abs_nonneg _))
  rw [he,abs_zero] at budget
  have hz : (∫ x in (0:ℝ)..R, w x*|K x+1|)=0 := by nlinarith
  intro x hx
  have g : |K x+1|=0 := integralRigidity hR hw hf hn hp (fun _ _ => abs_nonneg _) hz x hx
  linarith [abs_eq_zero.mp g]

theorem finiteTolerance (d e : ℝ)
    (budget : 809047447/17031168000000*d≤e)
    (meter : e≤2/1000000) : d<422/10000 := by linarith

theorem feedbackBound (a b : ℝ) (h : 0≤a) (k : 0≤b)
    (ha : a≤272/1000000) (hb : b≤26/1000000) :
    (a+b)^2<9/100000000 := by
  have h' : a+b≤298/1000000 := by linarith
  nlinarith

end SingleReading

#print axioms SingleReading.sourceComparison
#print axioms SingleReading.densityComparison
#print axioms SingleReading.kernel
#print axioms SingleReading.integralRigidity
#print axioms SingleReading.weightedCertificate
#print axioms SingleReading.finiteTolerance
#print axioms SingleReading.feedbackBound
