import BoundedObserver.Einstein
import Pair

open BoundedObserver
namespace ProbeBridge

theorem sameAxis (p q c u v : ℝ) (plus : 2*u=p+q*c) (minus : 2*v=p-q*c) :
    u+v=p ∧ u-v=q*c := by constructor <;> linarith

theorem odds (r z t : ℝ) (h : (1+r^2)*t=1) (hz : z=(1-r^2)*t) :
    1-z=r^2*(1+z) := by
  obtain ⟨_,h₁,h₂⟩ := Meter.flipLaw r t (2*r*t) z h rfl hz
  linear_combination 2*h₂ - 2*r^2*h₁

theorem amplitude (r z c : ℝ) (hz : 1-z=r^2*(1+z))
    (hc : (1+4*r^2)*c=1-4*r^2) :
    (5-3*z)*c=5*z-3 := by
  apply mul_left_cancel₀ (show (1:ℝ)+4*r^2 ≠ 0 by positivity)
  linear_combination (5-3*z)*hc + 8*hz

theorem uhl (z c : ℝ) (hz : z ≤ 1) (h : (5-3*z)*c=5*z-3) :
    c=eadd z (-3/5) := by
  unfold eadd
  apply (eq_div_iff (by linarith : 1+z*(-3/5)≠0)).mpr
  linear_combination h/5

theorem twoReadings (p q c u v r : ℝ)
    (plus : 2*u=p+q*c) (minus : 2*v=p-q*c) (ready : 2*r=p+q)
    (hq : 0<q) : (u-v)/(2*r-u-v)=c := by
  obtain ⟨h1,h2⟩ := sameAxis p q c u v plus minus
  rw [show 2*r-u-v=q by linarith,h2,mul_comm q c,mul_div_cancel_right₀ c hq.ne']

theorem rapidityStep : rap (-3/5) = -Real.log 2 := by
  unfold rap
  rw [show (1:ℝ)- -3/5= (1+ -3/5)*2^2 by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
  push_cast
  ring

theorem doubleProbe (a t z c p q u v r : ℝ)
    (unit : (1+a^2)*t=1) (one : z=(1-a^2)*t)
    (pair : (1+4*a^2)*c=1-4*a^2)
    (plus : 2*u=p+q*c) (minus : 2*v=p-q*c) (ready : 2*r=p+q)
    (hq : 0<q) (lo : -1<z) (hi : z<1) :
    (u-v)/(2*r-u-v)=eadd z (-3/5) ∧
    rap ((u-v)/(2*r-u-v))=rap z - Real.log 2 := by
  have h := uhl z c hi.le (amplitude a z c (odds a z t unit one) pair)
  rw [twoReadings p q c u v r plus minus ready hq,h,
      rap_eadd lo hi (by norm_num) (by norm_num),rapidityStep,sub_eq_add_neg]
  exact ⟨rfl,rfl⟩

theorem doubledOdds (z c : ℝ) (h : (5-3*z)*c=5*z-3) :
    (1-c)*(1+z)=4*(1-z)*(1+c) := by linear_combination -h

theorem noRatios (z c u v r p q : ℝ) (h : (5-3*z)*c=5*z-3)
    (plus : 2*u=p+q*c) (minus : 2*v=p-q*c) (ready : 2*r=p+q) :
    (r-u)*(1+z)=4*(r-v)*(1-z) := by
  have hd := doubledOdds z c h
  linear_combination q*hd/2 - (1+z)*plus/2 + 2*(1-z)*minus + (5*z-3)*ready/2

theorem separableAxes (x z u v : ℝ) (h : x^2+z^2≤1) (k : u^2+v^2≤1) :
    x*u+z*v≤1 := by
  simpa using Paired.pureProduct x 0 z u 0 v (by simpa using h) (by simpa using k)

#print axioms sameAxis
#print axioms odds
#print axioms amplitude
#print axioms uhl
#print axioms twoReadings
#print axioms rapidityStep
#print axioms doubleProbe
#print axioms doubledOdds
#print axioms noRatios
#print axioms separableAxes
end ProbeBridge
