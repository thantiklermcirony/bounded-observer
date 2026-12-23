import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Residence

section Blocks
variable {R : Type} [Ring R]

-- All rectangular blocks may be embedded with zeroes in a common square ring.
-- E acts on the high space. V is the block mapping high to low.
theorem thirdOrderLow (A V W E K : R)
    (scaled : K + V*E*E*W*K = A - V*E*W) :
    A + V*(-E*W-E*E*W*K-E*E*E*W*K*K)-K =
      -V*E*E*E*W*K*K := by
  calc
    _ = (A-V*E*W) - (K+V*E*E*W*K)-V*E*E*E*W*K*K := by noncomm_ring
    _ = _ := by rw [scaled]; noncomm_ring

theorem thirdOrderHigh (D E W K : R) (h1 : D*E*W=W)
    (h2 : D*E*(E*W)=E*W) (h3 : D*E*(E*E*W)=E*E*W) :
    W + D*(-E*W-E*E*W*K-E*E*E*W*K*K) -
      (-E*W-E*E*W*K-E*E*E*W*K*K)*K = E*E*E*W*K*K*K := by
  calc
    _ = W - D*E*W - D*E*(E*W)*K - D*E*(E*E*W)*K*K
          + E*W*K + E*E*W*K*K + E*E*E*W*K*K*K := by noncomm_ring
    _ = _ := by rw [h1,h2,h3]; noncomm_ring

theorem normChange (B G H K : R) (h : B=G*H*G) (k : K=G*G*H) :
    K*G=G*B := by rw [h,k]; noncomm_ring
end Blocks

theorem budget (d u g c : ℝ) (gap : d=1/10^4) (weak : u=1/10^6)
    (rate : g=1/10^8) (reserve : c=1/2048-21/100000-5/(4*10^13)) :
    u^2=d*g ∧ 3*d/2+u+d/10<c := by rw [gap,weak,rate,reserve]; norm_num

theorem conservedSplit (t u v z : ℝ) (hz : z^2=1) (energy : u+v=t)
    (loop : z*u-z*v=0) : u=t/2 ∧ v=t/2 := by
  have equal : u-v=0 := by linear_combination z*loop - (u-v)*hz
  constructor <;> linarith

theorem signedRead (t z : ℝ) (hz : z^2=1) : z*(z*t/2)=t/2 := by
  linear_combination t*hz/2

theorem flagInverse (q r m : ℝ) :
    (-q)*(m*q)+r*r=r^2-m*q^2 ∧
    (m*q)*r + r*(-m*q)=0 ∧ r*(-q)+q*r=0 ∧
    r*r+q*(-m*q)=r^2-m*q^2 := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem sameDiagonal (q m : ℝ) (hm : m^2=1) :
    (m*q)^2=q^2 := by rw [mul_pow,hm,one_mul]

theorem ySignal (x y : ℝ) : x*(-y)-y*x= -2*x*y := by ring

theorem evenRemainder (p m p0 slope d : ℝ) (even : p=m)
    (plus : |p-p0-slope|≤d) (minus : |m-p0+slope|≤d) : |p-p0|≤d := by
  rw [abs_le] at plus minus ⊢
  constructor <;> linarith

theorem liftAllowance (t : ℝ) (ht : t≤9*(355/113)) :
    t*(2+4/100)/((10000:ℝ)^2*(9/10)^3)<8/10^7 ∧
    4*t/100000<114/100000 := by
  constructor <;> linarith

theorem scoreAllowance (u v : ℝ) (hu : 0≤u) (hv : 0≤v)
    (lift : u≤8/10^7) (tilt : v≤114/100000) :
    2*u+u^2+2*v^2<43/10000000 := by
  have h1 := mul_self_le_mul_self hu lift
  have h2 := mul_self_le_mul_self hv tilt
  nlinarith

theorem reversal (allRuns ready : ℝ) (allCheck : |allRuns-10068/10^6|≤6/10^6)
    (filtered : |ready+35076/10^6|≤6/10^6) :
    1/100<allRuns ∧ ready< -35/1000 ∧ 45/1000<allRuns-ready := by
  rw [abs_le] at allCheck filtered
  constructor
  · linarith
  constructor <;> linarith

theorem dwellRatio (N l r : ℝ) (rel : (2*N-1)*l=N*r) :
    (3*N-1)*(l-r)= -(N-1)*(l+r) := by linear_combination 2*rel

theorem fullRatio (l r : ℝ) (rel : 647*l=324*r) :
    971*(l-r)= -323*(l+r) := by linear_combination 2*rel

theorem overlap (x y a b : ℝ) :
    -(x^2+y^2+a^2+b^2) ≤ 2*(x*a+y*b) ∧
    2*(x*a+y*b) ≤ x^2+y^2+a^2+b^2 := by
  constructor
  · nlinarith [sq_nonneg (x+a), sq_nonneg (y+b)]
  · nlinarith [sq_nonneg (x-a), sq_nonneg (y-b)]

theorem spinResidence (spin dwell : ℝ)
    (read : 19876/100000 < spin)
    (cost : |spin| ≤ 2*(1/10)*dwell) :
    9938/10000 < dwell := by
  linarith [le_abs_self spin]

theorem interference (x z p r h c : ℝ)
    (xx : 2*x=p-h*c) (zz : 2*z=p+h*c)
    (equal : c=0) (ready : 2*r=p+h) :
    x=z ∧ x+z=p ∧ x+z-r=(p-h)/2 := by
  rw [equal] at xx zz
  constructor
  · linarith
  constructor <;> linarith

theorem weightedPair (p0 p1 q0 q1 : ℝ)
    (off0 : |p0-99989999/10^8| ≤ 5/10^6)
    (off1 : |p1-82681066/10^8| ≤ 5/10^6)
    (on0 : |q0-99651589/10^8| ≤ 5/10^6)
    (on1 : |q1-83000067/10^8| ≤ 5/10^6) :
    0 < (p0+p1)/2-(q0+q1)/2 ∧ (p0+p1)/2-(q0+q1)/2<11/100000 := by
  rw [abs_le] at off0 off1 on0 on1
  constructor <;> linarith

theorem idealHorizon (l r : ℝ) (balance : 647*l=324*r) (nonzero : 0<r) :
    0 < l+r ∧ l-r<0 := by
  constructor <;> linarith

theorem leakage (relay direct δ : ℝ) (h : δ≤2*9*(355/113)/1000)
    (hr : 19876/100000-δ≤relay) (hd : direct≤δ) :
    direct<99/1000-42/1000 ∧ 99/1000+42/1000<relay := by
  constructor <;> linarith

theorem residualResidence (observed dwell : ℝ)
    (h : 142/1000<observed)
    (leak : observed≤2*(1/10)*dwell+2*9*(355/113)/1000) :
    427/1000<dwell := by
  linarith

#print axioms thirdOrderLow
#print axioms thirdOrderHigh
#print axioms normChange
#print axioms budget
#print axioms conservedSplit
#print axioms signedRead
#print axioms flagInverse
#print axioms sameDiagonal
#print axioms ySignal
#print axioms evenRemainder
#print axioms liftAllowance
#print axioms scoreAllowance
#print axioms reversal
#print axioms dwellRatio
#print axioms fullRatio
#print axioms overlap
#print axioms spinResidence
#print axioms interference
#print axioms weightedPair
#print axioms idealHorizon
#print axioms leakage
#print axioms residualResidence
end Residence
