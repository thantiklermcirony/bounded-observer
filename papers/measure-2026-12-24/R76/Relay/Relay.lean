import Meter
import Mathlib.Tactic.NoncommRing
open Complex
namespace Relay

-- Square matrix identities on a common ambient space, with blocks extended by zero.
variable {R : Type} [Ring R]

theorem elim (A W V E : R) :
    A + V*(-E*W) = A-V*E*W := by noncomm_ring

theorem lowDefect (A W V E H : R) (h : H=A-V*E*W) :
    A + V*(-E*W-E*E*W*H)-H = -V*E*E*W*H := by rw [h];noncomm_ring

theorem highDefect (D E W H : R) (inv : D*E*W=W)
    (inv2 : D*E*(E*W)=E*W) :
    W + D*(-E*W-E*E*W*H)-(-E*W-E*E*W*H)*H=E*E*W*H^2 := by
  calc
    _=W-(D*E*W)-(D*E*(E*W))*H+E*W*H+E*E*W*H^2 := by noncomm_ring
    _=_ := by rw [inv,inv2];noncomm_ring

theorem inversePair (s : ℝ) :
    (1+I*(s:ℂ))*((1-I*(s:ℂ))/(1+(s:ℂ)^2))=1 := by
  rw [← mul_div_assoc,Meter.scalarCross]
  exact div_self (by
    intro bad
    have er := congrArg Complex.re bad
    simp [pow_two] at er
    nlinarith [sq_nonneg s])

theorem paid (b c d g : ℝ) (hc : c=1/2048-21/100000-5/(4*10^13))
    (hb : b=1/10^6) (hd : d=1/10^4) (hg : g=1/10^8) :
    b^2=d*g ∧ 3*d/2+b<c := by
  rw [hc,hb,hd,hg];norm_num

theorem bound (p : ℝ) (hp : p≤355/113) :
    9*p*((102/100)*(1/10000)+4/100000)<402/100000 := by linarith

theorem gap (p q r j : ℝ) (low : 9919/10000<p) (high : q<835/1000)
    (hw : 2*r=p+q) (hj : 2*j=p) :
    5429/10000*r<j ∧ 1569/10000<p-q := by constructor <;> linarith

#print axioms elim
#print axioms lowDefect
#print axioms highDefect
#print axioms inversePair
#print axioms paid
#print axioms bound
#print axioms gap
end Relay
