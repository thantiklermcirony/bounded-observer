import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.NoncommRing

/-! Compression of the product of two reflections, in any unital ring.
For the walk, p and q are each self-adjoint projections. No commutation is used. -/
namespace ReturnSignal
variable {A : Type*} [Ring A]

def refl (p : A) := p+p-1
def walk (p q : A) := refl q * refl p

theorem involution {p : A} (h : p*p = p) : refl p * refl p = 1 := by
  unfold refl
  simp only [sub_mul,mul_sub,add_mul,mul_add,one_mul,mul_one,h]
  noncomm_ring

theorem fixed {p : A} (h : p*p = p) : p * refl p = p ∧ refl p * p = p := by
  unfold refl
  simp only [sub_mul,mul_sub,add_mul,mul_add,one_mul,mul_one,h]
  constructor <;> noncomm_ring

theorem back {p q : A} (h : p*p=p) (k : q*q=q) :
    walk q p * walk p q = 1 := by
  unfold walk
  rw [← mul_assoc, mul_assoc (refl p) (refl q), involution k, mul_one, involution h]

theorem once {p : A} (h : p*p=p) (q : A) :
    p * walk p q * p = p * refl q * p := by
  unfold walk
  rw [mul_assoc p, mul_assoc (refl q), (fixed h).2, mul_assoc]

theorem signal {p : A} (h : p*p=p) (q : A) :
    p * walk p q * p = p - ((p-p*q*p)+(p-p*q*p)) := by
  rw [once h]
  unfold refl
  simp only [sub_mul,mul_sub,add_mul,mul_add,mul_one,h]
  noncomm_ring

theorem double {p : A} (h : p*p=p) (q : A) :
    p * walk p q + p * walk q p = p * refl q * p + p * refl q * p := by
  unfold walk
  rw [← mul_assoc p (refl p), (fixed h).1]
  unfold refl
  noncomm_ring

def sample (p q : A) (n : ℕ) := p * walk p q ^ n * p

theorem recurrence {p q : A} (h : p*p=p) (k : q*q=q) (n : ℕ) :
    sample p q (n+2) + sample p q n =
    (sample p q 1 + sample p q 1) * sample p q (n+1) := by
  have cancel : walk q p * walk p q ^ (n+1) = walk p q ^ n := by
    rw [pow_succ', ← mul_assoc, back h k, one_mul]
  have helper : (p * refl q * p + p * refl q * p) * p =
      p * refl q * p + p * refl q * p := by
    rw [add_mul, mul_assoc (p * refl q), h]
  unfold sample
  rw [pow_one, once h, ← mul_assoc _ (p * walk p q ^ (n+1)) p, ← mul_assoc _ p (walk p q ^ (n+1)), helper,
    ← double h q, add_mul,add_mul]
  rw [show n+2=n+1+1 from rfl, pow_succ' _ (n+1)]
  simp only [mul_assoc]
  rw [← mul_assoc (walk q p) (walk p q ^ (n+1)), cancel]


/-- One lazy forward/backward coherent step with the denominator 4 cleared. -/
def lazySum (p q : A) := walk p q + walk q p + 1 + 1
def roundSum (p q : A) := p*q*p+p*q*p+p*q*p+p*q*p

theorem lazy_once {p : A} (h : p*p=p) (q : A) :
    p * lazySum p q = roundSum p q := by
  unfold lazySum roundSum
  rw [mul_add, mul_add, mul_add, double h q]
  unfold refl
  simp only [mul_sub,sub_mul,add_mul,mul_add,mul_one,h]
  noncomm_ring

theorem lazy_power {p : A} (h : p*p=p) (q : A) (n : ℕ) :
    p * lazySum p q ^ n = roundSum p q ^ n * p := by
  have r : roundSum p q * p = roundSum p q := by
    unfold roundSum
    simp only [add_mul,mul_assoc,h]
  induction n with
  | zero => rw [pow_zero,pow_zero,mul_one,one_mul]
  | succ n ih =>
    rw [pow_succ,pow_succ,← mul_assoc,ih,mul_assoc,lazy_once h q,mul_assoc,r]

end ReturnSignal
#print axioms ReturnSignal.involution
#print axioms ReturnSignal.fixed
#print axioms ReturnSignal.back
#print axioms ReturnSignal.once
#print axioms ReturnSignal.signal
#print axioms ReturnSignal.double
#print axioms ReturnSignal.recurrence
#print axioms ReturnSignal.lazy_once
#print axioms ReturnSignal.lazy_power
