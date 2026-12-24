import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ReturnMeter
open Real
noncomputable section

-- f,g are the two positive transmission amplitudes at this address.
def rate (h f a : ℝ) := h*f^2*a
def event (h f g a b p d : ℝ) :=
  p*rate h f a + (1-p)*rate h g b + 2*h*f*g*√(a*b)*d
def contrast (r m l k : ℝ) := (r-m)/(2*√(l*k))

theorem geometric (h f g a b : ℝ) (hh : 0<h) (hf : 0<f) (hg : 0<g) :
    √(rate h f a * rate h g b) = h*f*g*√(a*b) := by
  have w : rate h f a * rate h g b = (h*f*g)^2*(a*b) := by unfold rate; ring
  rw [w, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (by positivity)]

theorem normalized (h f g a b p d : ℝ) (hh : 0<h) (hf : 0<f) (hg : 0<g)
    (ha : 0<a) (hb : 0<b) :
    contrast (event h f g a b p d) (event h f g a b p 0)
      (rate h f a) (rate h g b) = d := by
  unfold contrast event
  rw [geometric h f g a b hh hf hg]
  apply (div_eq_iff (by positivity)).2
  ring

theorem scaleRatio (h k a b s : ℝ) (hh : 0<h) (hk : 0<k)
    (ha : 0<a) (hb : 0<b) :
    rate h 1 a * rate k 1 b / (rate h (exp (-s)) b * rate k (exp (-s)) a) =
      exp (4*s) := by
  have e : exp (4*s) = exp s ^ 4 := by
    simpa using Real.exp_natCast_mul 4 s
  unfold rate
  rw [e,Real.exp_neg]
  field_simp

theorem scaleUnique (s t : ℝ) (eq : exp (4*s)=exp (4*t)) : s=t := by
  linarith [Real.exp_injective eq]

-- u+i v is the normalized detector coefficient. x+i y is the launch coherence.
def realPart (u v x y : ℝ) := u*x-v*y
def imagPart (u v x y : ℝ) := u*y+v*x
def read (u v x y t : ℝ) := realPart u v x y*cos t + imagPart u v x y*sin t

theorem parked (u v x y : ℝ) : read u v x y 0 = realPart u v x y := by
  simp [read]

theorem recurrence (u v x y t : ℝ) :
    read u v x y t + read u v x y (-t) = 2*cos t*read u v x y 0 := by
  simp [read]
  ring

theorem area (u v x y l k : ℝ) :
    realPart u v x y * imagPart u v l k - realPart u v l k * imagPart u v x y =
      (u^2+v^2)*(x*k-y*l) := by
  unfold realPart imagPart
  ring

theorem nonblind (u v x y l k : ℝ) (detector : 0<u^2+v^2) (orientation : 0<x*k-y*l) :
    read u v x y 0 ≠ 0 ∨ read u v l k 0 ≠ 0 := by
  rw [parked,parked]
  by_contra! h
  have e := area u v x y l k
  rw [h.1,h.2,zero_mul,zero_mul,sub_zero] at e
  exact (mul_pos detector orientation).ne e

theorem signedArea (u v x y l k t : ℝ) :
    read u v x y 0 * read u v l k t - read u v l k 0 * read u v x y t =
      (u^2+v^2)*(x*k-y*l)*sin t := by
  rw [parked,parked,← area]
  unfold read
  ring

theorem exchangeSign (p c d : ℝ) (hp : 0<p) (hc : 0<c) (hd : 0<d) :
    0 < p*(c*d) - 0*0 := by simpa using (mul_pos hp (mul_pos hc hd))

theorem phaseUnique (t r d e : ℝ) (dt : 0<d) (dr : 0<e)
    (ht : |t|<π) (hr : |r|<π) (c : cos t=cos r) (s : d*sin t=e*sin r) :
    t=r := by
  have h : |t|=|r| := by
    apply Real.strictAntiOn_cos.injOn
      (show |t| ∈ Set.Icc 0 π from ⟨abs_nonneg _,ht.le⟩)
      (show |r| ∈ Set.Icc 0 π from ⟨abs_nonneg _,hr.le⟩)
    simpa [Real.cos_abs] using c
  rcases abs_eq_abs.mp h with eq|eq
  · exact eq
  subst t
  rw [Real.sin_neg] at s
  have hz : sin r = 0 := by
    apply mul_left_cancel₀ (show d+e≠0 by positivity)
    linarith
  rcases lt_trichotomy r 0 with neg|zero|pos
  · have bad := Real.sin_pos_of_pos_of_lt_pi (neg_pos.mpr neg) (by
      rw [abs_of_neg neg] at hr
      exact hr)
    rw [Real.sin_neg,hz] at bad
    linarith
  · rw [zero,neg_zero]
  · exact False.elim ((Real.sin_pos_of_pos_of_lt_pi pos
      (lt_of_le_of_lt (le_abs_self r) hr)).ne' hz)

-- Two models may have different detectors, launch coherences and efficiencies.
structure Fit (ratio x0 y0 xp yp xm ym : ℝ) where
  s : ℝ
  gain : ℝ
  weight : ℝ
  positive : 0<s
  orientation : 0<weight
  branch : |s*gain|<π
  labels : ratio=exp (4*s)
  xsum : xp+xm=2*cos (s*gain)*x0
  ysum : yp+ym=2*cos (s*gain)*y0
  sign : x0*yp-y0*xp=weight*sin (s*gain)

theorem identified {r a b c d e f : ℝ} (p q : Fit r a b c d e f)
    (visible : a≠0 ∨ b≠0) : p.s=q.s ∧ p.gain=q.gain := by
  have h := scaleUnique p.s q.s (p.labels.symm.trans q.labels)
  have co : cos (p.s*p.gain) = cos (q.s*q.gain) := by
    rcases visible with v|v
    · exact mul_left_cancel₀ (by norm_num : (2:ℝ)≠0)
        (mul_right_cancel₀ v (p.xsum.symm.trans q.xsum))
    · exact mul_left_cancel₀ (by norm_num : (2:ℝ)≠0)
        (mul_right_cancel₀ v (p.ysum.symm.trans q.ysum))
  have eq := phaseUnique _ _ _ _ p.orientation q.orientation p.branch q.branch co
    (p.sign.symm.trans q.sign)
  rw [h] at eq
  exact ⟨h,mul_left_cancel₀ q.positive.ne' eq⟩

theorem localGauge (g h a j s : ℝ) :
    j*s*((g+a)-(h+a))=j*s*(g-h) := by ring

theorem realRival (u v x y t : ℝ) : read u (-v) x (-y) (-t) = read u v x y t := by
  simp [read,realPart,imagPart]
  ring

theorem errorBound (n q u c b d : ℝ) (hb : 0≤b) (hd : 0<d)
    (lo : d≤|q|) (num : |n-2*c*u|≤2*b) (den : |q-u|≤b) (unit : |c|≤1) :
    |n/(2*q)-c| ≤ 2*b/d := by
  have nq : q≠0 := abs_pos.mp (lt_of_lt_of_le hd lo)
  have h : |n-2*q*c| ≤ 4*b := by
    calc
      _ = |(n-2*c*u)-(2*c)*(q-u)| := by congr 1; ring
      _ ≤ |n-2*c*u|+|(2*c)*(q-u)| := abs_sub _ _
      _ ≤ 2*b+2*b := by
        apply add_le_add num
        rw [abs_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
        exact (mul_le_mul (show 2*|c|≤2 by linarith) den (abs_nonneg _) (by norm_num))
      _ = _ := by ring
  rw [div_sub' (by positivity : (2:ℝ)*q≠0),abs_div,abs_mul,abs_of_pos
    (by norm_num : (0:ℝ)<2)]
  apply (div_le_div_iff₀ (by positivity) hd).2
  nlinarith [mul_le_mul_of_nonneg_right h hd.le, mul_le_mul_of_nonneg_left lo hb]

#print axioms geometric
#print axioms normalized
#print axioms scaleRatio
#print axioms scaleUnique
#print axioms parked
#print axioms recurrence
#print axioms area
#print axioms nonblind
#print axioms signedArea
#print axioms exchangeSign
#print axioms phaseUnique
#print axioms identified
#print axioms localGauge
#print axioms realRival
#print axioms errorBound

end
end ReturnMeter
