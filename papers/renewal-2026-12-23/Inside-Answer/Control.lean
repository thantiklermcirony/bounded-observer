import Mathlib
noncomputable section
namespace Control

/-- a is a generator angle. The sign gate changes the first basis
amplitude by z. The second amplitude does not change. -/
def swapX (a x y : ℝ) := Real.cos a*x-Real.sin a*y
def swapY (a x y : ℝ) := Real.sin a*x+Real.cos a*y

theorem matchCase (a x y : ℝ) :
    swapX a (swapX a x y) (swapY a x y) = swapX (a+a) x y ∧
    swapY a (swapX a x y) (swapY a x y) = swapY (a+a) x y := by
  simp only [swapX,swapY,Real.cos_add,Real.sin_add]
  constructor <;> ring

theorem rejectCase (a x y : ℝ) :
    -swapX a (-(swapX a x y)) (swapY a x y) = x ∧
    swapY a (-(swapX a x y)) (swapY a x y) = y := by
  unfold swapX swapY
  constructor
  · linear_combination x*(Real.sin_sq_add_cos_sq a)
  · linear_combination y*(Real.sin_sq_add_cos_sq a)

def price : ℕ → ℕ
  | 0 => 1
  | k+1 => 2*price k+2

theorem cost (k : ℕ) : price k + 2 = 3*2^k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [price,pow_succ]; omega

theorem totals : price 3 = 22 ∧ price 4 = 46 ∧
    37*22 + 9*(46-22) + 60*22 + 21*(46-22) = 2854 := by decide

end Control

#print axioms Control.matchCase
#print axioms Control.rejectCase
#print axioms Control.cost
#print axioms Control.totals
