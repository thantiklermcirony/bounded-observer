import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! R354. Which local rule produces a specified equilibrium?
A single binary query with endpoint-independent randomization has an affine law.
The desired equilibrium and bounds on the probabilities are additional inputs. -/

namespace Direction354
noncomputable section
def move (a b c x y : ℝ) := a + b*x + c*y
def ok (x : ℝ) := 0 < x ∧ x ≤ 1

theorem target (a b c : ℝ) :
    (∀ x y, ok x → ok y → x * move a b c x y = y * move a b c y x) ↔
      a = 0 ∧ b = 0 := by
  constructor
  · intro h
    have i := h 1 (1/2) (by norm_num [ok]) (by norm_num [ok])
    have j := h 1 (1/3) (by norm_num [ok]) (by norm_num [ok])
    unfold move at i j
    constructor <;> linarith only [i,j]
  · rintro ⟨rfl,rfl⟩ x y _ _
    unfold move
    ring

theorem departure (a b c : ℝ) :
    (∀ x y, ok x → ok y → y * move a b c x y = x * move a b c y x) ↔
      a = 0 ∧ c = 0 := by
  constructor
  · intro h
    have i := h 1 (1/2) (by norm_num [ok]) (by norm_num [ok])
    have j := h 1 (1/3) (by norm_num [ok]) (by norm_num [ok])
    unfold move at i j
    constructor <;> linarith only [i,j]
  · rintro ⟨rfl,rfl⟩ x y _ _
    unfold move
    ring

theorem flux (r s q p x y : ℝ) (h : r*q=s*p) :
    r*x*(q*y) = s*y*(p*x) := by
  calc
    _ = r*q*(x*y) := by ring
    _ = _ := by rw [h]; ring

theorem deviation (p e x y : ℝ) (eqm : e*(x+y)=x) :
    p*(1-y)+(1-p)*x - e = (p-e)*(1-x-y) := by
  linarith only [eqm]

theorem relax (x y e : ℝ) (p : ℕ → ℝ) (eqm : e*(x+y)=x)
    (update : ∀ i, p (i+1) = p i*(1-y)+(1-p i)*x) (n : ℕ) :
    p n - e = (p 0 - e) * (1-x-y)^n := by
  induction n with
  | zero => rw [pow_zero,mul_one]
  | succ n ih => rw [update, deviation _ _ _ _ eqm, ih, pow_succ,mul_assoc]

end
end Direction354
#print axioms Direction354.target
#print axioms Direction354.departure
#print axioms Direction354.flux
#print axioms Direction354.deviation
#print axioms Direction354.relax
