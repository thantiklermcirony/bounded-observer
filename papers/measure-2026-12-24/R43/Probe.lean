import Mathlib
namespace Probe
-- B is the conditional involution; V is the normalized static field.
theorem transfer {R : Type} [Ring R] (B V P Q : R) (sq : B*B=1)
    (v : V*V=Q) (u : B*Q*B=P) :
    (B*V*B)*(B*V*B)=P := by
  calc
    _ = B*V*(B*B)*V*B := by simp only [mul_assoc]
    _ = P := by rw [sq,mul_one,mul_assoc B V V,v,u]

-- Parity-controlled multiplication, before taking a matrix element.
theorem directed {R : Type} [Ring R] (S T P Q : R)
    (sp : S*P=P*S) (sq : S*Q=Q*S) (tp : T*P=P*T) (tq : T*Q=Q*T)
    (p : P*P=P) (q : Q*Q=Q) (z : P*Q=0) (w : Q*P=0) :
    (P*S+Q*T)*(P*T+Q*S)=P*(S*T)+Q*(T*S) := by
  simp only [add_mul,mul_add,← mul_assoc]
  rw [mul_assoc P S P,sp,← mul_assoc P P,p,
      mul_assoc P S Q,sq,← mul_assoc P Q,z,zero_mul,zero_mul,
      mul_assoc Q T P,tp,← mul_assoc Q P,w,zero_mul,zero_mul,
      mul_assoc Q T Q,tq,← mul_assoc Q Q,q]
  simp [mul_assoc]

theorem central {R : Type} [Ring R] (S T : R) (s : S*S=1) (t : T*T=1) :
    S*(S*T+T*S)=(S*T+T*S)*S ∧ T*(S*T+T*S)=(S*T+T*S)*T := by
  constructor
  · rw [mul_add,add_mul,← mul_assoc S S,s,one_mul, mul_assoc T S S,s,mul_one,mul_assoc]
    abel
  · rw [mul_add,add_mul,← mul_assoc T T,t,one_mul, mul_assoc S T T,t,mul_one,mul_assoc]
    abel

theorem normalization {R : Type} [Ring R] (S T : R) (s : S*S=1) (t : T*T=1) :
    (S*T+T*S)*(S*T+T*S)-(S*T-T*S)*(S*T-T*S)=1+1+1+1 := by
  have a : S*T*(T*S)=1 := by rw [← mul_assoc,mul_assoc S T T,t,mul_one,s]
  have b : T*S*(S*T)=1 := by rw [← mul_assoc,mul_assoc T S S,s,mul_one,t]
  simp only [mul_sub,sub_mul,mul_add,add_mul,a,b]
  abel

theorem cube (x : ℝ) : Real.sin x * Real.cos (2*x) -
    (1/2)*Real.cos x*Real.sin (2*x)= -(Real.sin x)^3 := by
  rw [Real.cos_two_mul',Real.sin_two_mul]
  ring
theorem law (p : ℝ) : (1-p)^3 + 3*p*(1-p)+p^3=1 := by ring

theorem probability (c s a b q : ℝ) (h : a^2+b^2=1) (k : c^2+s^2=1) :
    (a*c+q*b*s)^2 + (b*c-q*a*s)^2 + (1-q^2)*s^2 = 1 := by
  calc
    _ = (a^2+b^2)*(c^2+q^2*s^2)+(1-q^2)*s^2 := by ring
    _ = 1 := by rw [h];linarith

theorem saturate (c s a b q : ℝ) (h : a^2+b^2=1) (k : c^2+s^2=1)
    (r : q^2<1) (hit : (b*c-q*a*s)^2=1) : s=0 ∧ a=0 := by
  have z := probability c s a b q h k
  have p : s=0 := by
    by_contra w
    have u := mul_pos (sub_pos.mpr r) (sq_pos_of_ne_zero w)
    nlinarith [sq_nonneg (a*c+q*b*s)]
  refine ⟨p,?_⟩
  rw [p] at hit k
  simp only [mul_zero,sub_zero,mul_pow] at hit
  have k' : c^2=1 := by linarith
  rw [k',mul_one] at hit
  nlinarith

theorem time (n m : ℕ) (lt : (m:ℝ)+1/2<n) :
    3/4 ≤ (n:ℝ)^2-((m:ℝ)+1/2)^2 ∧ 3/2 ≤ (n:ℝ)+m+1/2 := by
  have w : m<n := by exact_mod_cast (by linarith : (m:ℝ)<n)
  have u : (m:ℝ)+1≤n := by exact_mod_cast w
  constructor <;> nlinarith [Nat.cast_nonneg (α:=ℝ) m]

theorem variance (p q r : ℝ) :
    (r*p^2+(1-r)*q^2)-(r*p+(1-r)*q)^2=r*(1-r)*(p-q)^2 := by ring

theorem moments {n : ℕ} (x p q : Fin n → ℝ) (h : Function.Injective x)
    (agree : ∀ j : Fin n, (∑ i, p i * x i ^ (j:ℕ)) = ∑ i, q i * x i ^ (j:ℕ)) : p=q := by
  apply sub_eq_zero.mp
  apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero h
  intro j
  simp only [Pi.sub_apply,sub_mul,Finset.sum_sub_distrib,agree j,sub_self]

-- Every operation here includes the mutually exclusive outcome branches.
-- w n is the trace left in the common contribution after n uses.
theorem common (r : ℝ) (h : 0 ≤ r) (w : ℕ → ℝ) (start : w 0=1)
    (step : ∀ n, r*w n ≤ w (n+1)) (n : ℕ) : r^n ≤ w n := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [pow_succ']
    exact le_trans (mul_le_mul_of_nonneg_left ih h) (step n)

theorem event (a b c r : ℝ) (h : r ≤ c) (ha : 0 ≤ a ∧ a ≤ 1-c)
    (hb : 0 ≤ b ∧ b ≤ 1-c) : |a-b| ≤ 1-r := by
  rw [abs_le]
  constructor <;> linarith [ha.1,ha.2,hb.1,hb.2]
end Probe
#print axioms Probe.transfer
#print axioms Probe.directed
#print axioms Probe.central
#print axioms Probe.normalization
#print axioms Probe.cube
#print axioms Probe.law
#print axioms Probe.probability
#print axioms Probe.saturate
#print axioms Probe.time
#print axioms Probe.variance
#print axioms Probe.moments
#print axioms Probe.common
#print axioms Probe.event
