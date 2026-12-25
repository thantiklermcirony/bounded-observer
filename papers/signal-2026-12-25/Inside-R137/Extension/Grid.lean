import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Grid
noncomputable section

variable {x y z w b : ℝ} {m n p q r l N : ℕ}

def Ladder (a d : ℝ) (h : ℕ → ℝ) (n : ℕ) : Prop :=
  h 0=a ∧ ∀ k, k<n → h (k+1)=h k+d

theorem last {h : ℕ → ℝ} (a d : ℝ) (walk : Ladder a d h n) :
    h n=a+n*d := by
  induction n with
  | zero => simpa using walk.1
  | succ n ih =>
    rw [walk.2 n (Nat.lt_succ_self _),ih ⟨walk.1,fun k h => walk.2 k (Nat.lt_succ_of_lt h)⟩]
    push_cast
    ring

theorem factor {a c : ℕ → ℝ}
    (h : Ladder (x+y) x a n) (g : Ladder (z+w) w c n)
    (u : a n=b) (v : c n=b) (s : b=z+y) :
    z=(n+1:ℝ)*x ∧ y=(n+1:ℝ)*w := by
  constructor <;> linarith [last _ _ h,last _ _ g]

theorem cost (co : p.Coprime q) (u : q*r=p*N) (v : p*l=q*N) :
    p*q ∣ N := by
  apply co.mul_dvd_of_dvd_of_dvd
  · apply co.dvd_of_dvd_mul_left
    rw [←v]
    exact Nat.dvd_mul_right _ _
  · apply co.symm.dvd_of_dvd_mul_left
    rw [←u]
    exact Nat.dvd_mul_right _ _

theorem binaryTernary (u : 3^n*r=2^m*N) (v : 2^m*l=3^n*N) :
    2^m*3^n ∣ N := cost ((show Nat.Coprime 2 3 by decide).pow m n) u v

theorem sharp (p q k : ℕ) :
    q*(p^2*k)=p*(p*q*k) ∧ p*(q^2*k)=q*(p*q*k) := by constructor <;> ring

theorem resolution (hp : 0<p) (hq : 0<q) (co : p.Coprime q)
    (u : q*r=p*N) (v : p*l=q*N) :
    ∃ k, N=p*q*k ∧ r=p^2*k ∧ l=q^2*k ∧
    (r:ℝ)+l-2*N = k*((p:ℝ)-q)^2 := by
  obtain ⟨k,hk⟩ := cost co u v
  subst N
  obtain ⟨t,s⟩ := sharp p q k
  have a := Nat.mul_left_cancel hq (u.trans t.symm)
  have b := Nat.mul_left_cancel hp (v.trans s.symm)
  subst r l
  refine ⟨k,rfl,rfl,rfl,?_⟩
  push_cast
  ring

theorem oneUnit (n : ℕ) :
    ((n+1:ℝ)^2+(n:ℝ)^2)-2*((n+1:ℝ)*n)=1 := by ring

end
end Grid

#print axioms Grid.last
#print axioms Grid.factor
#print axioms Grid.cost
#print axioms Grid.binaryTernary
#print axioms Grid.sharp
#print axioms Grid.resolution
#print axioms Grid.oneUnit
