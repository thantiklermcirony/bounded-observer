import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Ledger
noncomputable section

variable {I : Type} [Fintype I]
def dot (x y : I → ℝ) := ∑ i, x i*y i
def act (C : I → I → ℝ) (x : I → ℝ) (i : I) := dot (C i) x
def gram (C : I → I → ℝ) (x y : I → ℝ) := dot (act C x) y
def symmetric (C : I → I → ℝ) := ∀ i j, C i j=C j i

theorem exchange (C : I → I → ℝ) (h : symmetric C) (x y : I → ℝ) :
    gram C x y = gram C y x := by
  unfold gram act dot
  simp only [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rw [h i j]
  ring

/-- In anchor coordinates x is the state. b is reference minus local
    valuation. k stores reference readings on basis states. -/
def cost (k b x y : I → ℝ) := dot k y-dot b y-dot k x+dot b x
def zeroCheck (k b x : I → ℝ) := dot b x=2*dot k x
def anchorCheck (C : I → I → ℝ) (b x : I → ℝ) := ∀ i, b i=dot (C i) x

theorem extend (C : I → I → ℝ) (k b x : I → ℝ)
    (root : zeroCheck k b x) (basis : anchorCheck C b x) :
    gram C x x = 2*dot k x ∧ ∀ y, cost k b x y=dot k y+dot k x-gram C x y := by
  have eq : b=act C x := funext basis
  subst b
  unfold zeroCheck at root
  refine ⟨root,?_⟩
  intro y
  unfold cost gram
  linarith

theorem predicted (C : I → I → ℝ) (h : symmetric C) (k b c x y : I → ℝ)
    (r : zeroCheck k b x) (s : zeroCheck k c y)
    (i : anchorCheck C b x) (j : anchorCheck C c y) :
    cost k b x y=cost k c y x := by
  rw [(extend C k b x r i).2,(extend C k c y s j).2,exchange C h x y,add_comm]

/-- A trial inverse scale that drops a direction of the anchor Gram
    matrix, with a witness v that has nonzero pairing with the first row. -/
def lost (C : I → I → ℝ) (k v : I → ℝ) (q : ℝ) :=
  dot k v ≠ 0 ∧ ∀ i, act C v i + q*dot k v*k i=0

theorem forced (C : I → I → ℝ) (h : symmetric C) (k r v : I → ℝ) (q : ℝ)
    (known : act C r=k) (trial : lost C k v q) :
    q*(-dot k r)=1 := by
  have g : gram C v r = dot k v := by
    rw [exchange C h]
    unfold gram
    rw [known]
  have z : gram C v r = -(q*dot k v)*dot k r := by
    unfold gram dot
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    have a := trial.2 i
    unfold dot at a
    linear_combination r i * a
  apply mul_right_cancel₀ trial.1
  linarith

theorem unique (C : I → I → ℝ) (h : symmetric C) (k r v w : I → ℝ) (q p : ℝ)
    (known : act C r=k) (a : lost C k v q) (b : lost C k w p) : q=p := by
  have u := forced C h k r v q known a
  have z := forced C h k r w p known b
  linear_combination p * u - q * z

theorem witness (C : I → I → ℝ) (k r : I → ℝ) (q : ℝ)
    (known : act C r=k) (scale : q*(-dot k r)=1) : lost C k r q := by
  constructor
  · intro e
    rw [e,neg_zero,mul_zero] at scale
    linarith
  · intro i
    rw [known]
    linear_combination -k i * scale

end
end Ledger

#print axioms Ledger.exchange
#print axioms Ledger.extend
#print axioms Ledger.predicted
#print axioms Ledger.forced
#print axioms Ledger.unique
#print axioms Ledger.witness
