import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.TangentCone.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Set
namespace FieldRuler
noncomputable section

def B (s : ℝ) := Real.exp (2*s)

theorem dB (s : ℝ) : HasDerivAt B (2*B s) s := by
  apply (((hasDerivAt_id' s).const_mul 2).exp).congr_deriv
  unfold B
  ring

/-- A quiet helical patch. b is an unknown constant rate offset, as after subtraction
of a matched zero-twist patch. k is the nonnegative magnitude of spatial twist. -/
structure Leg (T : ℝ) where
  k : ℝ
  b : ℝ
  pos : 0<k
  S : ℝ → ℝ
  C : ℝ → ℝ
  A : ℝ → ℝ
  J : ℝ → ℝ
  H : ℝ → ℝ
  U : ℝ → ℝ
  V : ℝ → ℝ
  D : ℝ → ℝ
  pole : S 0=0
  axis : C 0=1
  even₂ : A 0=0
  even₄ : H 0=0
  start : U 0=0
  scale : ∀ x, HasDerivAt S (C x) x
  slope : ∀ x, HasDerivAt C (A x) x
  second : ∀ x, HasDerivAt A (J x) x
  third : ∀ x, HasDerivAt J (H x) x
  radius : ∀ s ∈ Icc 0 T, 0 ≤ S (U s)
  out : ∀ s ∈ Icc 0 T, 0<V s
  speed : ∀ s ∈ Icc 0 T, HasDerivAt U (V s) s
  motion : ∀ s ∈ Icc 0 T, HasDerivAt V
    (-(k^2)*B s*S (U s)*C (U s)) s
  rate : ∀ s ∈ Icc 0 T, HasDerivAt D
    (b+(V s^2+B s*(k*S (U s))^2)/2) s

variable {T : ℝ}

def Step (T : ℝ) (f g : ℝ → ℝ) := ∀ s ∈ Icc 0 T, HasDerivAt f (g s) s

theorem sameStep {f g a b : ℝ → ℝ} (hT : 0<T)
    (p : Step T f a) (q : Step T g b) (e : EqOn f g (Icc 0 T)) :
    EqOn a b (Icc 0 T) := by
  intro t ht
  have hu := uniqueDiffOn_Icc hT t ht
  exact ((p t ht).hasDerivWithinAt.derivWithin hu).symm.trans
    ((derivWithin_congr e (e ht)).trans ((q t ht).hasDerivWithinAt.derivWithin hu))

namespace Leg
variable (p : Leg T)

def f (s : ℝ) := p.S (p.U s)
def c (s : ℝ) := p.C (p.U s)
def z (s : ℝ) := p.A (p.U s)
def j (s : ℝ) := p.J (p.U s)
def a (s : ℝ) := -(p.k^2)*B s*p.f s*p.c s
def m (s : ℝ) := 2*p.f s*p.c s + p.c s*p.V s*p.c s + p.f s*(p.z s*p.V s)
def jerk (s : ℝ) := -(p.k^2)*B s*p.m s
def first (s : ℝ) := p.c s * p.V s
def sec (s : ℝ) := p.z s * p.V s^2 + p.c s * p.a s
def tri (s : ℝ) := p.j s * p.V s^3 + 3*p.z s*p.V s*p.a s + p.c s*p.jerk s
def energy (s : ℝ) := p.b+(p.V s^2+B s*(p.k*p.f s)^2)/2
def pulse (s : ℝ) := B s*(p.k*p.f s)^2

variable {s : ℝ}

theorem df (h : s ∈ Icc 0 T) : HasDerivAt p.f (p.first s) s :=
  (p.scale _).comp s (p.speed s h)

theorem dc (h : s ∈ Icc 0 T) : HasDerivAt p.c (p.z s*p.V s) s :=
  (p.slope _).comp s (p.speed s h)

theorem dz (h : s ∈ Icc 0 T) : HasDerivAt p.z (p.j s*p.V s) s :=
  (p.second _).comp s (p.speed s h)

theorem dj (h : s ∈ Icc 0 T) :
    HasDerivAt p.j (p.H (p.U s)*p.V s) s :=
  (p.third _).comp s (p.speed s h)

theorem dv (h : s ∈ Icc 0 T) : HasDerivAt p.V (p.a s) s := p.motion s h

theorem da (h : s ∈ Icc 0 T) : HasDerivAt p.a (p.jerk s) s := by
  apply ((((dB s).const_mul (-(p.k^2))).fun_mul (p.df h)).fun_mul (p.dc h)).congr_deriv
  unfold jerk m first
  ring

theorem dfirst (h : s ∈ Icc 0 T) : HasDerivAt p.first (p.sec s) s := by
  apply ((p.dc h).fun_mul (p.dv h)).congr_deriv
  unfold sec
  ring

theorem dsec (h : s ∈ Icc 0 T) : HasDerivAt p.sec (p.tri s) s := by
  apply (((p.dz h).fun_mul ((p.dv h).fun_pow 2)).fun_add
    ((p.dc h).fun_mul (p.da h))).congr_deriv
  unfold tri
  ring

theorem denergy (h : s ∈ Icc 0 T) : HasDerivAt p.energy (p.pulse s) s := by
  apply ((((p.dv h).fun_pow 2).fun_add
    ((dB s).fun_mul (((p.df h).const_mul p.k).fun_pow 2))).div_const 2 |>.const_add p.b).congr_deriv
  unfold pulse first a
  ring

theorem snap (h : (0:ℝ) ∈ Icc 0 T) :
    HasDerivAt p.jerk (-4*p.k^2*p.V 0) 0 := by
  have dm := ((((p.df h).const_mul 2).fun_mul (p.dc h)).fun_add
    (((p.dc h).fun_mul (p.dv h)).fun_mul (p.dc h))).fun_add
    ((p.df h).fun_mul ((p.dz h).fun_mul (p.dv h)))
  apply (((dB 0).const_mul (-(p.k^2))).fun_mul dm).congr_deriv
  simp [a,first,f,c,z,p.start,p.pole,p.axis,p.even₂,B]
  ring

theorem dtri (h : (0:ℝ) ∈ Icc 0 T) :
    HasDerivAt p.tri (-4*p.k^2*p.V 0) 0 := by
  have t := ((p.dj h).fun_mul ((p.dv h).fun_pow 3)).fun_add
    ((((p.dz h).const_mul 3).fun_mul (p.dv h)).fun_mul (p.da h))
  apply (t.fun_add ((p.dc h).fun_mul (p.snap h))).congr_deriv
  simp [a,f,c,z,p.start,p.pole,p.axis,p.even₂,p.even₄,B]

theorem scaledOrigin (h : (0:ℝ) ∈ Icc 0 T) :
    HasDerivAt (fun s => p.k*p.tri s) (-4*p.k^3*p.V 0) 0 := by
  apply ((p.dtri h).const_mul p.k).congr_deriv
  ring

theorem integrateSpeed (h : s ∈ Icc 0 T) :
    (∫ t in (0:ℝ)..s, p.V t)=p.U s := by
  have sub : Icc 0 s ⊆ Icc 0 T := Icc_subset_Icc_right h.2
  have hc : ContinuousOn p.V (Icc 0 s) :=
    fun x hx => (p.dv (sub hx)).continuousAt.continuousWithinAt
  have hd : ∀ t ∈ uIcc 0 s, HasDerivAt p.U (p.V t) t := by
    rw [uIcc_of_le h.1]
    exact fun t ht => p.speed t (sub ht)
  rw [← uIcc_of_le h.1] at hc
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hc.intervalIntegrable,p.start,sub_zero]

end Leg

variable {p q : Leg T}

theorem commonRates (hT : 0<T) (e : EqOn p.D q.D (Icc 0 T)) :
    EqOn p.energy q.energy (Icc 0 T) ∧ EqOn p.pulse q.pulse (Icc 0 T) := by
  have he := sameStep (a := p.energy) (b := q.energy) hT p.rate q.rate e
  exact ⟨he, sameStep hT (fun _ hx => p.denergy hx) (fun _ hx => q.denergy hx) he⟩

theorem pulseScale (hT : 0<T) (e : EqOn p.D q.D (Icc 0 T)) :
    EqOn (fun s => p.k*p.f s) (fun s => q.k*q.f s) (Icc 0 T) := by
  intro s hs
  have h := (commonRates hT e).2 hs
  have hb : 0<B s := Real.exp_pos _
  have hsq : (p.k*p.f s)^2=(q.k*q.f s)^2 := mul_left_cancel₀ hb.ne' h
  have hp : 0≤p.k*p.f s := mul_nonneg p.pos.le (p.radius _ hs)
  have hq : 0≤q.k*q.f s := mul_nonneg q.pos.le (q.radius _ hs)
  dsimp
  nlinarith

theorem recoverTwist (hT : 0<T) (e : EqOn p.D q.D (Icc 0 T)) :
    p.k=q.k ∧ p.V 0=q.V 0 := by
  have e₁ := sameStep hT (fun _ hx => (p.df hx).const_mul p.k)
    (fun _ hx => (q.df hx).const_mul q.k) (pulseScale hT e)
  have e₂ := sameStep hT (fun _ hx => (p.dfirst hx).const_mul p.k)
    (fun _ hx => (q.dfirst hx).const_mul q.k) e₁
  have e₃ := sameStep hT (fun _ hx => (p.dsec hx).const_mul p.k)
    (fun _ hx => (q.dsec hx).const_mul q.k) e₂
  have hz : (0:ℝ) ∈ Icc 0 T := ⟨le_rfl,hT.le⟩
  have hu := uniqueDiffOn_Icc hT 0 hz
  have prime := e₁ hz
  simp only [Leg.first,Leg.c,p.start,q.start,p.axis,q.axis,one_mul] at prime
  have four := ((p.scaledOrigin hz).hasDerivWithinAt.derivWithin hu).symm.trans
    ((derivWithin_congr e₃ (e₃ hz)).trans ((q.scaledOrigin hz).hasDerivWithinAt.derivWithin hu))
  have eq : (p.k*p.V 0)*p.k^2=(q.k*q.V 0)*q.k^2 := by
    linear_combination (-1/4) * four
  have ht : 0 < q.k*q.V 0 := mul_pos q.pos (q.out _ hz)
  rw [prime] at eq
  have equal := mul_left_cancel₀ ht.ne' eq
  have ek : p.k=q.k := by nlinarith [p.pos,q.pos]
  rw [ek] at prime
  exact ⟨ek,mul_left_cancel₀ q.pos.ne' prime⟩

theorem speedAndPosition (hT : 0<T) (e : EqOn p.D q.D (Icc 0 T)) :
    p.b=q.b ∧ EqOn p.V q.V (Icc 0 T) ∧ EqOn p.U q.U (Icc 0 T) := by
  have hz : (0:ℝ) ∈ Icc 0 T := ⟨le_rfl,hT.le⟩
  obtain ⟨_,v⟩ := recoverTwist hT e
  obtain ⟨r,h⟩ := commonRates hT e
  have c := r hz
  simp only [Leg.energy,Leg.f,p.start,q.start,p.pole,q.pole,v] at c
  have b : p.b=q.b := by linarith
  have eqv : EqOn p.V q.V (Icc 0 T) := by
    intro t ht
    have he := r ht
    have hp := h ht
    unfold Leg.energy at he
    unfold Leg.pulse at hp
    have sq : p.V t^2=q.V t^2 := by linarith
    nlinarith [p.out t ht,q.out t ht]
  refine ⟨b,eqv,?_⟩
  intro t ht
  rw [← p.integrateSpeed ht,← q.integrateSpeed ht]
  apply intervalIntegral.integral_congr
  rw [uIcc_of_le ht.1]
  intro x hx
  exact eqv (Icc_subset_Icc_right ht.2 hx)

theorem scales (hT : 0<T) (e : EqOn p.D q.D (Icc 0 T)) :
    EqOn p.f q.f (Icc 0 T) ∧ EqOn p.c q.c (Icc 0 T) ∧ EqOn p.z q.z (Icc 0 T) := by
  have he := (recoverTwist hT e).1
  have hv := (speedAndPosition hT e).2.1
  have ef : EqOn p.f q.f (Icc 0 T) := by
    intro t ht
    have h : p.k*p.f t = q.k*q.f t := pulseScale hT e ht
    rw [he] at h
    exact mul_left_cancel₀ q.pos.ne' h
  have ec : EqOn p.c q.c (Icc 0 T) := by
    intro t ht
    have h := sameStep hT (fun _ hx => p.df hx) (fun _ hx => q.df hx) ef ht
    dsimp [Leg.first] at h
    rw [hv ht] at h
    exact mul_right_cancel₀ (q.out _ ht).ne' h
  refine ⟨ef,ec,?_⟩
  intro t ht
  have h := sameStep hT (fun _ hx => p.dc hx) (fun _ hx => q.dc hx) ec ht
  dsimp at h
  rw [hv ht] at h
  exact mul_right_cancel₀ (q.out _ ht).ne' h

/-- Two admissible models with the same calibrated clock and uncalibrated
meter agree on the entire visited range, including the meter calibration. -/
theorem clockDeterminesRuler {g h : ℝ → ℝ} (hT : 0<T)
    (e : EqOn p.D q.D (Icc 0 T)) (sensor : EqOn (g ∘ p.U) (h ∘ q.U) (Icc 0 T)) :
    p.k=q.k ∧ p.b=q.b ∧ EqOn p.V q.V (Icc 0 T) ∧ EqOn p.U q.U (Icc 0 T) ∧
    EqOn p.S q.S (p.U '' Icc 0 T) ∧ EqOn p.C q.C (p.U '' Icc 0 T) ∧
    EqOn p.A q.A (p.U '' Icc 0 T) ∧ EqOn g h (p.U '' Icc 0 T) := by
  obtain ⟨b,v,u⟩ := speedAndPosition hT e
  obtain ⟨f,c,z⟩ := scales hT e
  have transfer : ∀ {a b : ℝ → ℝ}, EqOn (a ∘ p.U) (b ∘ q.U) (Icc 0 T) →
      EqOn a b (p.U '' Icc 0 T) := by
    rintro a₁ b₁ agree _ ⟨t,ht,rfl⟩
    exact (agree ht).trans (congrArg b₁ (u ht).symm)
  exact ⟨(recoverTwist hT e).1,b,v,u, transfer f,transfer c,transfer z,transfer sensor⟩

theorem matchedBackground {l r f : ℝ → ℝ}
    (e : EqOn (fun t => l t + f t) (fun t => r t + f t) (Icc 0 T)) :
    EqOn l r (Icc 0 T) := by
  intro t ht
  exact add_right_cancel (e ht)

theorem separation {a b c x y u v : ℝ}
    (h : x=a*u-b*c) (k : y=a*v-b*c) : x-y=a*(u-v) := by
  rw [h,k]
  ring

theorem twoTraces {a b a' b' u v : ℝ} (h : a*u-b=a'*u-b')
    (k : a*v-b=a'*v-b') (independent : u≠v) : a=a' ∧ b=b' := by
  have eq : a*(u-v)=a'*(u-v) := by linarith
  have ha := mul_right_cancel₀ (sub_ne_zero.mpr independent) eq
  exact ⟨ha,by rw [ha] at h; linarith⟩

theorem scaleAmbiguity (x z v k w c : ℝ) (h : 0<c) :
    (w/c^2)*((c*v)^2 + k^2*(c*x)^2)=w*(v^2+k^2*x^2) ∧
    -(z/c)/(c*x)=(-z/x)/c^2 := by
  constructor
  · field_simp
  · by_cases hx : x=0
    · simp [hx]
    · field_simp

/-- The algebraic weighting step after ordering a pair of clock times. -/
theorem pairBound (a b r s c : ℝ) (ha : b≤a) (hb : 0≤b) (hs : s≤c*r)
    (hc : 1≤c) (hr : 0≤r) (hp : 0≤s) :
    a*(s-c*r)+b*(r-c*s)≤0 := by
  have h₁ := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hs)
  have h₂ := mul_nonneg hb (mul_nonneg (sub_nonneg.mpr hc) (add_nonneg hr hp))
  linarith

theorem reversePair (a b r s c : ℝ) (ha : b≤a) (hb : 0≤b) (hs : c*r≤s)
    (hc : c≤1) (hr : 0≤r) (hp : 0≤s) :
    0≤a*(s-c*r)+b*(r-c*s) := by
  have h₁ := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hs)
  have h₂ := mul_nonneg hb (mul_nonneg (sub_nonneg.mpr hc) (add_nonneg hr hp))
  linarith

theorem adjacentTriangles (x y h : ℝ) (hh : 0<h) (ho : x≤y) :
    (x-h)*(2*h-y) ≤ (y-h)*(2*h-x) := by
  nlinarith

theorem secondDifference (a b x h : ℝ) :
    (a+b*(x+2*h))-2*(a+b*(x+h))+(a+b*x)=0 := by ring

theorem noiseBudget (x y z e : ℝ) (h : |x|≤e) (k : |y|≤e) (l : |z|≤e) :
    |z-2*y+x| ≤ 4*e := by
  rw [abs_le] at h k l ⊢
  constructor <;> linarith

theorem measuredGap (x y a b e p q c : ℝ) (h : |x-a|≤4*e) (k : |y-b|≤4*e)
    (hp : 0<p) (hq : 0<q) (hc : 0<c) (measured : (x+4*e)*q*c<(y-4*e)*p) :
    a*q*c<b*p := by
  rw [abs_le] at h k
  have hh : a*q*c ≤ (x+4*e)*q*c :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (by linarith) hq.le) hc.le
  exact lt_of_le_of_lt hh (lt_of_lt_of_le measured
    (mul_le_mul_of_nonneg_right (by linarith) hp.le))

theorem comparisonCurvature (s h k c : ℝ) (hs : 0≤s) (hh : 0≤h) (hk : -c≤k) :
    (-k*s)*h-s*(c*h)≤0 := by
  have g := mul_nonneg (show 0≤k+c by linarith) (mul_nonneg hs hh)
  linarith

theorem densityOfRatio (x v k h τ e : ℝ)
    (hx : x=τ*h) : (x/v)^2*e*k^2 = e*(k*h)^2*(τ/v)^2 := by
  rw [hx]
  ring

end
end FieldRuler
#print axioms FieldRuler.dB
#print axioms FieldRuler.sameStep
#print axioms FieldRuler.Leg.df
#print axioms FieldRuler.Leg.dc
#print axioms FieldRuler.Leg.dz
#print axioms FieldRuler.Leg.dj
#print axioms FieldRuler.Leg.dv
#print axioms FieldRuler.Leg.da
#print axioms FieldRuler.Leg.dfirst
#print axioms FieldRuler.Leg.dsec
#print axioms FieldRuler.Leg.denergy
#print axioms FieldRuler.Leg.snap
#print axioms FieldRuler.Leg.dtri
#print axioms FieldRuler.Leg.scaledOrigin
#print axioms FieldRuler.Leg.integrateSpeed
#print axioms FieldRuler.commonRates
#print axioms FieldRuler.pulseScale
#print axioms FieldRuler.recoverTwist
#print axioms FieldRuler.speedAndPosition
#print axioms FieldRuler.scales
#print axioms FieldRuler.clockDeterminesRuler
#print axioms FieldRuler.matchedBackground
#print axioms FieldRuler.separation
#print axioms FieldRuler.twoTraces
#print axioms FieldRuler.scaleAmbiguity
#print axioms FieldRuler.pairBound
#print axioms FieldRuler.reversePair
#print axioms FieldRuler.adjacentTriangles
#print axioms FieldRuler.secondDifference
#print axioms FieldRuler.noiseBudget
#print axioms FieldRuler.measuredGap
#print axioms FieldRuler.comparisonCurvature
#print axioms FieldRuler.densityOfRatio