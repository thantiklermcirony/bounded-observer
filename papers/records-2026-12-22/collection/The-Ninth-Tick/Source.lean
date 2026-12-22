import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Fixed spatial transfer along z. Only t,x,y components remain.
   Coordinates are contravariant throughout. -/
namespace Response
structure Source where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  e : ℝ
  f : ℝ

noncomputable section
def tr (X : Source) : ℝ := -X.a+X.b+X.c
def con (X Y : Source) : ℝ :=
  X.a*Y.a+X.b*Y.b+X.c*Y.c+2*(X.f*Y.f-X.d*Y.d-X.e*Y.e)
def K (X Y : Source) : ℝ := 2*con X Y-tr X*tr Y
def dust (x y : ℝ) : Source := ⟨1,x^2,y^2,x,y,x*y⟩
def rest (X : Source) : ℝ := X.a+X.b+X.c

theorem symmetric (X Y : Source) : K X Y = K Y X := by
  unfold K con tr
  ring

theorem calibration (X : Source) : K X (dust 0 0) = rest X := by
  unfold K con tr rest dust
  dsimp
  ring

theorem beam (r s : ℝ) :
    K (dust r 0) (dust s 0) =
      2*(1-r*s)^2 - (1-r^2)*(1-s^2) := by
  unfold K con tr dust
  dsimp
  ring

/-- Six timelike dust tests determine every allowed component at this
    fixed momentum. Physical access to all those preparations is separate. -/
theorem six (X : Source)
    (o : K X (dust 0 0) = 0)
    (xp : K X (dust (1/2) 0) = 0)
    (xm : K X (dust (-(1/2)) 0) = 0)
    (yp : K X (dust 0 (1/2)) = 0)
    (ym : K X (dust 0 (-(1/2))) = 0)
    (xy : K X (dust (1/2) (1/2)) = 0) :
    X.a = 0 ∧ X.b = 0 ∧ X.c = 0 ∧ X.d = 0 ∧ X.e = 0 ∧ X.f = 0 := by
  unfold K con tr dust at *
  dsimp at *
  exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- Even a nonsymmetric rank-one response must miss one of the four
    normalized null-beam tests by at least four units. -/
theorem one_channel {a b c d : ℝ} (one : a*d = b*c)
    (la : -4 < a) (ua : a < 4) (ld : -4 < d) (ud : d < 4)
    (lb : 4 < b) (lc : 4 < c) : False := by
  have small : a*d < 16 := by
    nlinarith only [mul_pos (sub_pos.mpr ua) (sub_pos.mpr ld),
      mul_pos (sub_pos.mpr ud) (sub_pos.mpr la)]
  have big : 16 < b*c := by
    nlinarith only [mul_pos (sub_pos.mpr lb) (sub_pos.mpr lc),lb,lc]
  linarith only [small,big,one]

theorem metric_charge (E P m : ℝ)
    (mass : E^2 = P+m^2) : 2*E^2-m^2 = E^2+P := by linarith

theorem affine (x y : ℝ) :
    (1-x)*1+x*y = 1+(y-1)*(((1-x)*1+x*2)-1) := by ring

theorem three_types (t b : ℝ) :
    let p := 2-t
    let q := 1+t-2*b
    let r := 2*(b-1)
    p+q+r = 1 ∧ p+2*q+2*r = t ∧ p+q+3*r/2 = b := by
  dsimp
  exact ⟨by ring, by ring, by ring⟩

end
end Response
