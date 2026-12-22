import Mathlib

/-! K is i times a signed binary observable. Each pulse uses an implicit factor 1/√2. -/
namespace Pulse
variable {R : Type*} [Ring R]

theorem inverse (K : R) (k : K*K= -1) : (1+K)*(1-K)=1+1 := by
  calc
    _ = 1 - K*K := by noncomm_ring
    _ = _ := by rw [k,sub_neg_eq_add]

theorem turn (K A : R) (k : K*K= -1) (p : A*K= -(K*A)) :
    (1+K)*A*(1-K) = K*A + K*A := by
  have m : K*A*K=A := by rw [mul_assoc,p,mul_neg,← mul_assoc,k,neg_one_mul,neg_neg]
  calc
    _ = A + K*A - A*K - K*A*K := by noncomm_ring
    _ = _ := by rw [m,p]; abel

theorem record (K A : R) (k : K*K= -1) (a : A*A=1) (p : A*K= -(K*A)) :
    K*A*(K*A) = 1 := by
  rw [←mul_assoc,mul_assoc K A K,p,mul_neg,neg_mul,← mul_assoc,k,neg_one_mul,
    neg_mul,neg_neg,a]

theorem storePlus (K A : R) (k : K*K= -1) (p : A*K= -(K*A)) :
    (1+K)*(1+A)*(1-K) = (1+K*A)+(1+K*A) := by
  rw [mul_add,mul_one,add_mul, inverse K k, turn K A k p]; abel

theorem storeMinus (K A : R) (k : K*K= -1) (p : A*K= -(K*A)) :
    (1-K)*(1-A)*(1+K) = (1+K*A)+(1+K*A) := by
  have h := storePlus (-K) (-A) (by simpa using k) (by simpa using p)
  simpa only [← sub_eq_add_neg, sub_neg_eq_add,neg_mul_neg] using h

theorem read (L B : R) (l : L*L= -1) (p : B*L= -(L*B)) :
    (1-L)*B*(1+L) = -(L*B) + -(L*B) := by
  have h := turn (-L) B (by simpa using l) (by simp [p])
  simpa only [← sub_eq_add_neg,sub_neg_eq_add,neg_mul] using h

theorem independent (K W : R) (k : K*K= -1) (p : W*K=K*W) :
    (1+K)*W*(1-K) = W+W := by
  rw [show (1+K)*W = W*(1+K) by rw [add_mul,mul_add,one_mul,mul_one,p],
      mul_assoc,inverse K k,mul_add,mul_one]

theorem meanSuccess (h c : ℝ) (g : ℝ) (hp : g=c*(1-h)) :
    (1+g)/2 = (1+c)/2 - c*h/2 := by rw [hp]; ring

end Pulse

#print axioms Pulse.inverse
#print axioms Pulse.turn
#print axioms Pulse.record
#print axioms Pulse.storePlus
#print axioms Pulse.storeMinus
#print axioms Pulse.read
#print axioms Pulse.independent
#print axioms Pulse.meanSuccess
