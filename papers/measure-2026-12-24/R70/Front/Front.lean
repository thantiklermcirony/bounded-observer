import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Calculus.Deriv.MeanValue

namespace SpinFront

theorem remoteAmplitude (amplitude t slope err : ℝ)
    (ht : 0<t) (hs : t*err/2<slope)
    (h : t*slope≤amplitude+t^2*err/2) : 0<amplitude := by
  nlinarith [mul_lt_mul_of_pos_left hs ht]

theorem precession (m u x y z : ℝ)
    (dx dy dz : ℝ)
    (hx : dx = -2*m*y)
    (hy : dy = 2*m*x-2*u*z)
    (hz : dz = 2*u*y) :
    2*x*dx+2*y*dy+2*z*dz=0 := by
  rw [hx,hy,hz]
  ring

theorem work (m u x y A du dx dz : ℝ)
    (h : du = -A*u)
    (hx : dx = -2*m*y)
    (hz : dz = 2*u*y) :
    m*dz+du*x+u*dx= -A*(u*x) := by
  rw [h,hx,hz]
  ring

theorem torque (m u x z dy E : ℝ) (he : E^2=m^2+u^2)
    (hy : dy=2*m*x-2*u*z) :
    E^2*(u*x) = u^2*(m*z+u*x)+m*u/2*dy := by
  rw [he,hy]
  ring

theorem torqueWeight (m u E : ℝ) (he : E^2=m^2+u^2)
    (hp : 0<E) : |m*u/(2*E^2)| ≤ 1/4 := by
  apply abs_le.mpr
  have h : 0 < 2*E^2 := by nlinarith
  rw [le_div_iff₀ h,div_le_iff₀ h]
  constructor <;> nlinarith [sq_nonneg (m-u),sq_nonneg (m+u)]

theorem chirality (a b c d : ℝ) :
    |2*(a*c+b*d)| ≤ a^2+b^2+c^2+d^2 := by
  apply abs_le.mpr
  constructor <;>
    nlinarith [sq_nonneg (a-c),sq_nonneg (b-d),sq_nonneg (a+c),sq_nonneg (b+d)]

theorem relativeBound (r x y v : ℝ) (hv : 0<v)
    (hx : |x| ≤ r) (hy : |y| ≤ r) :
    |v*(x-y)| ≤ 2*v*r := by
  rw [abs_mul, abs_of_pos hv]
  have hr : |x-y| ≤ 2*r := by linarith [abs_sub x y]
  nlinarith

theorem outsideSlope (v j k x y : ℝ)
    (left : |j| ≤ v*x) (right : |k| ≤ v*y) :
    j-k-v*(x+y) ≤ 0 := by
  rw [abs_le] at left right
  nlinarith

theorem cone (F : ℝ → ℝ) (t : ℝ) (ht : 0 ≤ t)
    (h : ContinuousOn F (Set.Icc 0 t))
    (hd : DifferentiableOn ℝ F (Set.Ioo 0 t))
    (down : ∀ x ∈ Set.Ioo 0 t, deriv F x ≤ 0)
    (h0 : F 0 = 0) (hp : 0 ≤ F t) : F t = 0 := by
  have a : AntitoneOn F (Set.Icc 0 t) := by
    apply antitoneOn_of_deriv_nonpos (convex_Icc 0 t) h
    · rw [interior_Icc]
      exact hd
    · rw [interior_Icc]
      exact down
  have z : F t ≤ F 0 := a (Set.left_mem_Icc.mpr ht) (Set.right_mem_Icc.mpr ht) ht
  linarith

theorem bandProbability (x y E : ℝ)
    (unit : x+y=1) :
    E-(E*x-E*y)=2*E*y := by
  linear_combination -E*unit

theorem flatPack (A B L R e : ℝ)
    (hL : L ≤ A^2/2) (hR : R ≤ B^2/2)
    (h : e ≤ L+R+A*B) :
    e ≤ (A+B)^2/2 := by nlinarith

theorem spinAngle (m p r q d e : ℝ)
    (h : d^2=(m^2+p^2)*(r^2+q^2)) (hc : e*d=m*r+p*q) :
    (1-e)*(1+e)*d^2=(r*p-m*q)^2 := by
  linear_combination h - (e*d+(m*r+p*q))*hc

theorem tailMoment (t z B : ℝ) (hz : z^2≤t^2) (ht : B^2≤t^2) :
    B^2*z^2 ≤ t^4 := by
  have h := mul_le_mul ht hz (sq_nonneg z) (sq_nonneg t)
  nlinarith

theorem strictCost (amplitude neg : ℝ)
    (h : 0<amplitude) (ht : amplitude^2≤4*neg) :
    0<neg := by nlinarith [sq_pos_of_pos h]

end SpinFront
#print axioms SpinFront.remoteAmplitude
#print axioms SpinFront.precession
#print axioms SpinFront.work
#print axioms SpinFront.torque
#print axioms SpinFront.torqueWeight
#print axioms SpinFront.chirality
#print axioms SpinFront.relativeBound
#print axioms SpinFront.outsideSlope
#print axioms SpinFront.cone
#print axioms SpinFront.bandProbability
#print axioms SpinFront.flatPack
#print axioms SpinFront.spinAngle
#print axioms SpinFront.tailMoment
#print axioms SpinFront.strictCost
