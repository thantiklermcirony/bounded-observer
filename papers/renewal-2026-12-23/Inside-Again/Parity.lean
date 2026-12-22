import Mathlib
namespace Parity

variable {R : Type*} [Ring R]
/-- P = (D-T)/2, with T an involution on the selected support D. -/
theorem projection (D T : R) (a : D*D=D) (b : T*T=D) (c : D*T=T) (d : T*D=T) :
    (D-T)*(D-T)=(D-T)+(D-T) := by
  rw [sub_mul,mul_sub,mul_sub,a,b,c,d]
  abel

theorem erased (P X : R) (h : P*P=P) :
    (1-P)*X*(1-P)+P*X*P-X = -((P*(P*X-X*P))-(P*X-X*P)*P) := by
  calc
    _ = -(P*X - P*X*P - (P*X*P-X*P)) := by noncomm_ring
    _ = _ := by
      rw [mul_sub,sub_mul,←mul_assoc P P X,h,mul_assoc X P P,h,mul_assoc]

theorem undisturbed (P X : R) (h : P*P=P) (e : P*X=X*P) :
    (1-P)*X*(1-P)+P*X*P=X := by
  apply sub_eq_zero.mp
  rw [erased P X h,e,sub_self,mul_zero,zero_mul,sub_zero,neg_zero]

theorem success (w c z : ℝ) :
    ((1+c)/2 + (1-(1+c)/2 + w*c*z))/2 = (1+w*c*z)/2 := by ring

theorem support (p z : ℝ) :
    1-((1-p)^2+p^2+2*p*(1-p)*z)=2*p*(1-p)*(1-z) := by ring

theorem eightLeak :
    (2:ℝ)*(2*2*3/5+2*4*2/6+2*6*1/7)/64 = 89/420 := by norm_num

theorem twenty : (331/420:ℝ)^20 < 1/100 := by norm_num

theorem oneTrial (u v p : ℝ) (h : u=(1+p)/2) (g : v=(1-p)/2) :
    u+v=1 := by linarith

end Parity

#print axioms Parity.projection
#print axioms Parity.erased
#print axioms Parity.undisturbed
#print axioms Parity.success
#print axioms Parity.support
#print axioms Parity.eightLeak
#print axioms Parity.twenty
#print axioms Parity.oneTrial
