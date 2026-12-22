import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

open Filter Topology
namespace ReturnField

/- Finite compositional estimates. No premise of homogeneity at matrix size d. -/
theorem eraseMean (before after x y m : ℝ) (hb : before = (x+y)/2)
    (ha : after = (m+m)/2) (h : after ≤ before) : 2*m ≤ x+y := by linarith

theorem balancedPair (f g x y p : ℝ) (h : (f+g)/2 = x + p)
    (hp : p = y) : f+g = 2*x+2*y := by linarith

theorem midpointOdd (p q u v x y a b : ℝ)
    (h : p+q=2*x+a+b) (k : u+v=2*y+a+b) :
    (p-u)/2+(q-v)/2=2*((x-y)/2) := by linarith

theorem parallelogramEven (p q u v x y a b : ℝ)
    (h : p+q=2*x+a+b) (k : u+v=2*y+a+b) :
    (p+u)/2+(q+v)/2=2*((x+y)/2)+2*((a+b)/2) := by linarith

theorem slopeBound (fx fy fz r d L : ℝ) (hr : 0 < r) (hd : 0 ≤ d)
    (conv : (r+d)*fx ≤ r*fy+d*fz)
    (hx : 0 ≤ fx) (hz : fz ≤ 4*L*r^2) :
    fx-fy ≤ 4*L*r*d := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith [mul_nonneg hd hx, mul_le_mul_of_nonneg_left hz hd]

theorem copyGap (k e q z b : ℝ) (hk : 0 < k) (he : |k*e-z| ≤ k*b)
    (hq : |k*q-z| ≤ k*b) : |e-q| ≤ 2*b := by
  rw [abs_le] at he hq ⊢
  constructor
  · apply le_of_mul_le_mul_left _ hk
    nlinarith
  · apply le_of_mul_le_mul_left _ hk
    nlinarith

theorem copyUniqueness (e q L r : ℝ) (ep : ℕ → ℝ)
    (small : Tendsto ep atTop (𝓝 0))
    (level : ∀ n, |e-q| ≤ 8*L*(r+ep n)*ep n) :
    e = q := by
  have lim : Tendsto (fun n => 8*L*(r+ep n)*ep n) atTop (𝓝 0) := by
    simpa using ((tendsto_const_nhds (x:=8*L)).mul
        ((tendsto_const_nhds (x:=r)).add small)).mul small
  have g : |e-q| ≤ 0 := le_of_tendsto_of_tendsto tendsto_const_nhds lim
      (Eventually.of_forall level)
  exact sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm g (abs_nonneg _)))

theorem erasureFailure (x l : ℝ) (h : 1 < 2*l*x^2) :
    4*x^2 < 2*x^2+4*l*x^4 := by
  have a : 0 < x^2 := by
    have ht : x ≠ 0 := by intro z; subst x; norm_num at h
    exact sq_pos_of_ne_zero ht
  nlinarith [mul_lt_mul_of_pos_right h a]

theorem traceDeterminant (t x y z : ℝ) :
    (t+z)*(t-z)-(x^2+y^2) = 2*t^2-(t^2+x^2+y^2+z^2) := by ring

theorem staticSource (a c : ℝ) (ht : -a+c=0) (hs : a+c=2) :
    a=1 ∧ c=1 := by constructor <;> linarith

theorem singleLock (A B q : ℝ) (ha : 0 < A) (hb : 0 < B)
    (ca : A^2=q) (cb : B^2=q) : A=B := by nlinarith

theorem staticFactor (x : ℝ) :
    2*x^3-3*x^2+1 = (x-1)^2*(2*x+1) := by ring

/- Gravity and material jet identities. -/
theorem gramJet (a b c : ℝ) : ((a+b-c)+(a+c-b))/2 = a := by ring
theorem momentumFilling (p z h : ℝ) (hp : p^2=2*z-h) : (p^2+h)/2=z := by linarith
theorem forceIsotropy (x y : ℝ) (h : -2*x= -2*y) : x=y := by linarith

theorem coefficientFixed (T a b r y z : ℝ) (hy : y ≠ z)
    (h : T=a+b*y) (k : T=a+b*z) (hr : r=b) : r=0 := by
  have p : b*(y-z)=0 := by linarith
  exact hr.trans ((mul_eq_zero.mp p).resolve_right (sub_ne_zero.mpr hy))

theorem inverseTrace (x tr : ℝ) :
    x-tr-(tr-3*tr)/2=x := by ring

theorem admShift (s t u : ℝ) :
    s+2*u*t+3*u^2-(t+3*u)^2/2=(s-t^2/2)-u*t-3*u^2/2 := by ring

theorem lapseCurrent (K d x : ℝ) (hK : K ≠ 0) :
    -K*(2*d/K)+x= -2*d+x := by field_simp

theorem matterFlux (c p v : ℝ) (hc : c ≠ 0) :
    (p/c)*(c*v)=p*v := by field_simp

/- Elimination of scalar coefficients by two chords. -/
def chord (r a b c : ℝ) : ℝ := (1-r)*a+r*c-b
def sky (A B D u : ℝ) := A+B*u+D*u^3

theorem stiffChord (A B D r a c : ℝ) :
    chord r (sky A B D a) (sky A B D ((1-r)*a+r*c)) (sky A B D c)
      = D*chord r (a^3) (((1-r)*a+r*c)^3) (c^3) := by
  unfold chord sky
  ring

theorem slopeChord (A B D r a b c : ℝ) (hb : b^3=(1-r)*a^3+r*c^3) :
    chord r (sky A B D a) (sky A B D b) (sky A B D c) = B*chord r a b c := by
  unfold chord sky
  rw [hb]
  ring

theorem boxChord (r a b c l u v : ℝ) (hr : 0 ≤ r) (hs : r ≤ 1)
    (ha : l ≤ a) (hb : b ≤ u) (hc : v ≤ c) :
    chord r l u v ≤ chord r a b c := by
  unfold chord
  nlinarith [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hs),
    mul_le_mul_of_nonneg_left hc hr]

theorem pastFloor (A B D y : ℝ) (h : 0 ≤ A+B+D) (hb : 0 ≤ B) (hy : 1 ≤ y) :
    D*(y^3-1) ≤ sky A B D y := by unfold sky; nlinarith

theorem conflict (D : ℝ) (late : 1.9/10^8 < D)
    (early : D < 2.51/10^13) : False := by linarith

theorem ratioGap : (75000:ℝ)*(2.51/10^13) < 1.9/10^8 := by norm_num

theorem missing (L U f C : ℝ) (hL : 0 < L) (h : L-U ≤ C+f*L) :
    1-(U+C)/L ≤ f := by
  have hh : 1-f ≤ (U+C)/L := by
    apply (le_div_iff₀ hL).mpr
    linarith
  linarith

theorem gravityScale (c w : ℝ) (h : 0 < (c/2-1)*w) (hw : 0 ≤ w) :
    2 < c := by
  by_contra! bad
  nlinarith [mul_nonpos_of_nonpos_of_nonneg (show c/2-1 ≤ 0 by linarith) hw]

theorem pressureLaw (u v h : ℝ) :
    -6*h*u - 6*h*v + 3*h*((u+3*v)+(u-v))=0 := by ring

/- Clock energy, reversing coordinate, and finite inspection counts. -/
theorem phaseEnergy (v h m s c : ℝ) :
    v*(-3*h*v-m^2*s*c)+m^2*s*c*v = -3*h*v^2 := by ring

theorem correctedEnergy (v h hp m s c a : ℝ) :
    -3*h*v^2 + 3/2*(hp*a*v + h*v^2+h*a*(-3*h*v-m^2*s*c))
    + 3*h*((v^2+m^2*s^2)/2+3/2*h*a*v)
    = 3/2*(hp*a*v+h*m^2*s*(s-a*c)) := by ring

theorem angularRate (v h m s c : ℝ) :
    v*(m*c*v)-m*s*(-3*h*v-m^2*s*c)
      = m*c*(v^2+m^2*s^2)+3*h*v*m*s := by ring

theorem oscillatoryTerm (v u : ℝ) : 2*|v*u| ≤ v^2+u^2 := by
  rcases le_total 0 (v*u) with h | h
  · rw [abs_of_nonneg h]
    nlinarith [sq_nonneg (v-u)]
  · rw [abs_of_nonpos h]
    nlinarith [sq_nonneg (v+u)]

theorem clockDirection (r : ℝ) (h : |r+3| ≤ 8*(3/10^7)) :
    r < 0 := by rw [abs_le] at h; linarith

theorem strictOrder (r x y a b : ℝ) (hu : a-x ≤ r) (hv : y-b ≤ r)
    (sep : 2*r < y-x) : a < b := by linarith

theorem correctionRatio (q b e r : ℝ) (hp : 0 ≤ r)
    (h : |b-e| ≤ r*e) (hq : q ≤ b) : q/(1+r) ≤ e := by
  rw [abs_le] at h
  apply (div_le_iff₀ (by linarith : 0 < 1+r)).mpr
  linarith

theorem uniformCode : (27.9:ℝ)/2^42 < 6.35/10^12 := by norm_num

theorem dustUpper : (1:ℝ) / ((1-80*(3/10^7))*(1-2.36*(3/10^7))) <
    1+3/10^5 := by norm_num

theorem dustLower : (1:ℝ) - 3/10^5 <
    (1-80*(3/10^7))/(1+2.36*(3/10^7)) := by norm_num

/- Particle identities require the trial's charge-repetition premises. -/
theorem threeFlavor (N u d : ℝ) :
    4*(N*(u^2+2*d^2))=3*(2*N*(u^2+d^2))-2*(N*(u^2-d^2)) := by ring

theorem fourFlavor (N u d : ℝ) (h : u-d=1) :
    N*(2*N*(u^2+d^2))=N^2+(N*(u^2-d^2))^2 := by
  have e : u=d+1 := by linarith
  rw [e]
  ring

theorem recoverCharge (u d a n : ℝ) (h : u-d=1) (hn : n ≠ 0)
    (ha : a=n*(u^2-d^2)) : u=(a/n+1)/2 := by
  have z : a/n=u+d := by
    apply (div_eq_iff hn).mpr
    have e : u=d+1 := by linarith
    rw [ha,e]
    ring
  rw [z]
  linarith

theorem finiteRecordGap (a b : ℝ) (h : a ≤ 0.220)
    (k : 0.24 ≤ b) : a < b := by linarith

/- The anomaly removes the copy count. The inclusive decay test restores
   it under separately supplied channel and response assumptions. -/
theorem pionBlind (N u d : ℝ) (gap : u-d=1) (mixed : N*(u+d)=1) :
    N*(u^2-d^2)=1 := by
  calc
    _ = N*(u+d)*(u-d) := by ring
    _ = 1 := by rw [gap,mixed]; norm_num

theorem cubicCancellation (N u d : ℝ) (gap : u-d=1) (mixed : N*(u+d)=1) :
    N*(2*((u+d)/2)^3-u^3-d^3)+2*(-1/2)^3+1=0 := by
  have e : u=d+1 := by linarith
  rw [e] at mixed ⊢
  linear_combination -3/4*mixed

theorem threeCopies (N : ℕ) (r : ℝ) (hr : 0.8 ≤ r) (hr' : r ≤ 1.2)
    (lo : 2.98698 < (N:ℝ)*r) (hi : (N:ℝ)*r < 3.19778) : N=3 := by
  have ha : (2:ℝ) < (N:ℝ) := by
    by_contra! h
    nlinarith
  have hb : (N:ℝ) < 4 := by
    by_contra! h
    nlinarith
  have h1 : 2 < N := by exact_mod_cast ha
  have h2 : N < 4 := by exact_mod_cast hb
  omega

theorem fractionalCharge (u d : ℝ) (gap : u-d=1) (mixed : 3*(u+d)=1) :
    u=2/3 ∧ d= -1/3 := by constructor <;> linarith

theorem weakLo (b : ℝ) (h : 0.6657 ≤ b) (h' : b < 1) :
    2.98698 < 3*b/(2*(1-b)) := by
  apply (lt_div_iff₀ (by linarith : 0 < 2*(1-b))).mpr
  linarith

theorem weakHi (b : ℝ) (h : b ≤ 0.6807) :
    3*b/(2*(1-b)) < 3.19778 := by
  apply (div_lt_iff₀ (by linarith : 0 < 2*(1-b))).mpr
  linarith

theorem soundCeiling (D : ℝ)
    (h : 4*(1-1/1000^6)*1000^4*D ≤ 1) :
    D < 2.51/10^13 := by linarith

theorem noEarlyRuler (D : ℝ) (h : 4*(1-1/1000^6)*1000^4*D ≤ 1)
    (h' : 1.9/10^8 < D) : False := conflict D h' (soundCeiling D h)

end ReturnField

#print axioms ReturnField.eraseMean
#print axioms ReturnField.balancedPair
#print axioms ReturnField.midpointOdd
#print axioms ReturnField.parallelogramEven
#print axioms ReturnField.slopeBound
#print axioms ReturnField.copyGap
#print axioms ReturnField.copyUniqueness
#print axioms ReturnField.erasureFailure
#print axioms ReturnField.traceDeterminant
#print axioms ReturnField.staticSource
#print axioms ReturnField.singleLock
#print axioms ReturnField.staticFactor
#print axioms ReturnField.gramJet
#print axioms ReturnField.momentumFilling
#print axioms ReturnField.forceIsotropy
#print axioms ReturnField.coefficientFixed
#print axioms ReturnField.inverseTrace
#print axioms ReturnField.admShift
#print axioms ReturnField.lapseCurrent
#print axioms ReturnField.matterFlux
#print axioms ReturnField.stiffChord
#print axioms ReturnField.slopeChord
#print axioms ReturnField.boxChord
#print axioms ReturnField.pastFloor
#print axioms ReturnField.conflict
#print axioms ReturnField.ratioGap
#print axioms ReturnField.missing
#print axioms ReturnField.gravityScale
#print axioms ReturnField.pressureLaw
#print axioms ReturnField.phaseEnergy
#print axioms ReturnField.correctedEnergy
#print axioms ReturnField.angularRate
#print axioms ReturnField.oscillatoryTerm
#print axioms ReturnField.clockDirection
#print axioms ReturnField.strictOrder
#print axioms ReturnField.correctionRatio
#print axioms ReturnField.uniformCode
#print axioms ReturnField.dustUpper
#print axioms ReturnField.dustLower
#print axioms ReturnField.threeFlavor
#print axioms ReturnField.fourFlavor
#print axioms ReturnField.recoverCharge
#print axioms ReturnField.finiteRecordGap
#print axioms ReturnField.pionBlind
#print axioms ReturnField.cubicCancellation
#print axioms ReturnField.threeCopies
#print axioms ReturnField.fractionalCharge
#print axioms ReturnField.weakLo
#print axioms ReturnField.weakHi
#print axioms ReturnField.soundCeiling
#print axioms ReturnField.noEarlyRuler
