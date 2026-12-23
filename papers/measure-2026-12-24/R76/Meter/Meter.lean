import Streams
open Orientation Geometry Streams Complex

namespace Meter

variable {V X : Type} (w : Web V X)
variable (m : V → X → X → ℂ)

noncomputable def denom (i : V) (x y : X) :=
  1 - m i x y * coeff (w.z i x) (w.z i y)

noncomputable def coupled : Web V X :=
  { w with hop := fun i x y => w.hop i x y / denom w m i x y,
           extremum := by
             intro i x y h
             apply w.extremum i x y
             intro he
             simp [he] at h }

theorem drawn (i : V) (x y : X) (ok : denom w m i x y ≠ 0) :
    (coupled w m).hop i x y = w.hop i x y +
      2*m i x y*flow (w.z i x) (w.z i y) ((coupled w m).hop i x y/2) := by
  have fact : (coupled w m).hop i x y * denom w m i x y = w.hop i x y :=
    div_mul_cancel₀ _ ok
  unfold denom at fact
  unfold flow
  linear_combination fact

theorem onlyHop (i : V) (x y : X) (ok : denom w m i x y ≠ 0)
    (h : ℂ) (eq : h = w.hop i x y + 2*m i x y*flow (w.z i x) (w.z i y) (h/2)) :
    h = (coupled w m).hop i x y := by
  change h = w.hop i x y / denom w m i x y
  apply (eq_div_iff ok).mpr
  unfold denom
  unfold flow at eq
  linear_combination eq

theorem inactive (i : V) (x y : X) (zero : m i x y = 0) :
    (coupled w m).hop i x y = w.hop i x y := by simp [coupled,denom,zero]

theorem activeFactor (i : V) (x y : X) (up : w.z i x=1) (low : w.z i y= -1) :
    denom w m i x y=1+I*m i x y := by
  unfold denom coeff
  rw [up,low]
  ring

theorem idleFactor (i : V) (x y : X) (up : w.z i x= -1) (low : w.z i y= -1) :
    denom w m i x y=1+m i x y := by
  unfold denom
  rw [up,low,commutingValue]
  ring

theorem scalarCross (s : ℂ) : (1+I*s)*(1-I*s)=1+s^2 := by
  calc
    _ = 1-I^2*s^2 := by ring
    _ = _ := by rw [Complex.I_sq];ring

theorem activeValid (r : ℝ) : 1+I*(r : ℂ) ≠ 0 := by
  intro h
  have he := scalarCross (r : ℂ)
  rw [h,zero_mul] at he
  have er := congrArg Complex.re he
  simp [pow_two] at er
  nlinarith [sq_nonneg r]

theorem idleValid (r : ℝ) (hr : -1<r) : 1+(r : ℂ) ≠ 0 := by
  intro h
  have er := congrArg Complex.re h
  simp at er
  linarith

noncomputable def carried (s : Supply w) : Supply (coupled w m) :=
  ⟨s.shift,s.potential,s.consistent⟩

theorem meteredLaw [DecidableEq X] [Fintype V]
    (s : Supply w) (hp : Function.Bijective w.prev) (x y : X)
    (ok : ∀ i, denom w m i x y ≠ 0) :
    let u := withSupply (coupled w m) (carried w m s)
    (∑ i, flow (u.z i x) (u.z i y) (price u i x y) = 0) ∧
    ∀ i, flow (u.z i y) (u.z i x)
      (scale u i x y - scale u (u.prev i) x y) = price u i x y ∧
      u.hop i x y = w.hop i x y +
        2*m i x y*flow (u.z i x) (u.z i y) (u.hop i x y/2) := by
  obtain ⟨loop,localEq⟩ := localAndGlobal (coupled w m) (carried w m s) hp x y
  exact ⟨loop, fun i => ⟨localEq i, drawn w m i x y (ok i)⟩⟩

theorem flipLaw (r t x z : ℝ) (time : (1+r^2)*t=1)
    (xx : x=2*r*t) (zz : z=(1-r^2)*t) :
    x=r*(1+z) ∧ (1+z)/2=t ∧ (1-z)/2=r^2*t := by
  constructor
  · linear_combination xx - r*zz + r*time
  constructor
  · linear_combination zz/2 - time/2
  · linear_combination -zz/2 - time/2

theorem sameResponse (x z a b : ℝ) (hz : 0 < 1+z)
    (ha : x=a*(1+z)) (hb : x=b*(1+z)) : a=b := by
  exact mul_right_cancel₀ hz.ne' (ha.symm.trans hb)

#print axioms drawn
#print axioms onlyHop
#print axioms inactive
#print axioms activeFactor
#print axioms idleFactor
#print axioms scalarCross
#print axioms activeValid
#print axioms idleValid
#print axioms meteredLaw
#print axioms flipLaw
#print axioms sameResponse
end Meter
