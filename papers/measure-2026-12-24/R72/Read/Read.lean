import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp

namespace ChargeRead

variable {A B : Type*} [AddCommGroup A] [Module ℂ A] [AddCommGroup B] [Module ℂ B]

structure Ports (A B : Type*) [AddCommGroup A] [Module ℂ A] [AddCommGroup B] [Module ℂ B] where
  feed : A →ₗ[ℂ] B
  store : A →ₗ[ℂ] B
  input : B →ₗ[ℂ] A
  output : B →ₗ[ℂ] A
  fi : ∀ v, input (feed v) = v
  fo : ∀ v, output (feed v) = 0
  si : ∀ v, input (store v) = 0
  so : ∀ v, output (store v) = v

variable (p : Ports A B)

noncomputable def diffOp (x : B) :=
  p.feed (p.input x-p.output x)-p.store (p.input x-p.output x)

noncomputable def exchange (x : B) := x-diffOp p x

theorem feedToStore (v : A) : exchange p (p.feed v) = p.store v := by
  simp [exchange,diffOp,p.fi,p.fo]

theorem storeToFeed (v : A) : exchange p (p.store v) = p.feed v := by
  simp [exchange,diffOp,p.si,p.so]

theorem blankRemains (x : B) (h : p.input x=0) (g : p.output x=0) :
    exchange p x=x := by simp [exchange,diffOp,h,g]

theorem doubleDifference (x : B) :
    diffOp p (diffOp p x)=diffOp p x+diffOp p x := by
  simp [diffOp,map_sub,p.fi,p.fo,p.si,p.so]
  abel

theorem involution (x : B) : exchange p (exchange p x) = x := by
  have h : diffOp p (x-diffOp p x) = diffOp p x-diffOp p (diffOp p x) := by
    simp only [diffOp,map_sub]
    abel
  unfold exchange
  rw [h,doubleDifference]
  abel

theorem swappedInput (x : B) : p.input (exchange p x)=p.output x := by
  simp [exchange,diffOp,p.fi,p.si]

theorem swappedOutput (x : B) : p.output (exchange p x)=p.input x := by
  simp [exchange,diffOp,p.fo,p.so]

theorem exactCharge (C : B →ₗ[ℂ] B)
    (a : ∀ v, C (p.feed v)=p.feed v) (b : ∀ v, C (p.store v)=p.store v)
    (g : ∀ x, p.input (C x)=p.input x) (h : ∀ x, p.output (C x)=p.output x)
    (x : B) : C (exchange p x)=exchange p (C x) := by
  simp [exchange,diffOp,a,b,g,h]

theorem phaseBlind (C E : B →ₗ[ℂ] B) (l : B →ₗ[ℂ] ℂ) (x : B)
    (h : ∀ z, C (E z)=E (C z)) (hx : C x=0) (hl : ∀ z, l (C z)=l z) :
    l (E x)=0 := by
  rw [← hl,h,hx]
  simp

theorem matchedOccupations (a b : ℤ) :
    (a-1)^2+b^2=a^2+(b-1)^2 ↔ a=b := by
  constructor
  · intro h
    linarith
  · intro h
    rw [h]
    ring

theorem minimumEnergy (a : ℤ) : 1 ≤ a^2+(a-1)^2 := by
  rcases le_or_gt a 0 with h|h
  · nlinarith [mul_nonneg_of_nonpos_of_nonpos h (show a-1≤0 by linarith)]
  · have ha : 1≤a := by omega
    nlinarith [mul_nonneg (show 0≤a by linarith) (show 0≤a-1 by linarith)]

theorem complement (s : ℤ) : s+(1-s)=1 ∧ (1-s)+s=1 := by
  constructor <;> ring

theorem recordRisk (x a b c d e : ℝ) (hx : 0≤x) (h : x≤a+b+c+d+e)
    (ha : a≤374/10000000) (hb : b≤344/10000000) (hc : c≤19/10000000)
    (hd : d≤45/100000000) (he : e≤1/1000000000) : x^2<6/1000000000 := by
  have ub : x≤75/1000000 := by linarith
  nlinarith

theorem partialFloor (a b gap eps : ℝ)
    (h : gap≤(a+b)/2+eps) (h1 : 948/1000000<gap) (h2 : eps≤374/10000000) :
    91/100000<a ∨ 91/100000<b := by
  by_cases ha : 91/100000<a
  · exact Or.inl ha
  · exact Or.inr (by linarith)

theorem clockSeparation (s T r : ℝ) (hs : 1/4≤s) (ht : T≤31/128)
    (hr : 2047/2048≤r) : s/33≤r*s-T := by
  nlinarith

theorem pulseFeedback (T s h k gain : ℝ) (hn : 0≤gain)
    (hc : |h-k|≤gain*|T-s|) : (h-k)^2≤gain^2*(T-s)^2 := by
  have hu := sq_le_sq.mpr (by
    rw [abs_of_nonneg (mul_nonneg hn (abs_nonneg (T-s)))]
    exact hc : |h-k|≤|gain*(|T-s|)|)
  rw [mul_pow,sq_abs] at hu
  exact hu

end ChargeRead

#print axioms ChargeRead.feedToStore
#print axioms ChargeRead.storeToFeed
#print axioms ChargeRead.blankRemains
#print axioms ChargeRead.doubleDifference
#print axioms ChargeRead.involution
#print axioms ChargeRead.swappedInput
#print axioms ChargeRead.swappedOutput
#print axioms ChargeRead.exactCharge
#print axioms ChargeRead.phaseBlind
#print axioms ChargeRead.matchedOccupations
#print axioms ChargeRead.minimumEnergy
#print axioms ChargeRead.complement
#print axioms ChargeRead.recordRisk
#print axioms ChargeRead.partialFloor
#print axioms ChargeRead.clockSeparation
#print axioms ChargeRead.pulseFeedback
