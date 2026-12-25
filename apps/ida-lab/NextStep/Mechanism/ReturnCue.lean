import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace ReturnCue
noncomputable section

/-- The two comparisons the observer must satisfy if either strategy is feasible. -/
theorem slope (p q x y a b : ℝ) (h : p < q)
    (low : a+p*x ≤ b+p*y) (high : b+q*y ≤ a+q*x) : y ≤ x := by
  by_contra! bad
  nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr bad)]

/-- The interval forced for the unobservable difference in costs. -/
theorem price (p q x y a b c d : ℝ) :
    ((c+a)+p*x ≤ (d+b)+p*y ∧ (d+b)+q*y ≤ (c+a)+q*x) ↔
    (p*(x-y)+a-b ≤ d-c ∧ d-c ≤ q*(x-y)+a-b) := by
  constructor <;> rintro ⟨j,k⟩ <;> constructor <;> linarith

/-- Endpoints cannot prefer each other's strategy if both prefer theirs to
the middle one, and the middle one is optimal at the intermediate chance. -/
theorem endpoints (p q r x y z a b c : ℝ) (h : p < q) (g : q < r)
    (l : a+p*x ≤ b+p*y) (m : b+q*y ≤ a+q*x)
    (n : b+q*y ≤ c+q*z) (u : c+r*z ≤ b+r*y) :
    a+p*x ≤ c+p*z ∧ c+r*z ≤ a+r*x := by
  have hy := slope p q x y a b h l m
  have hz := slope q r y z b c g n u
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr h.le) (sub_nonneg.mpr hz)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr g.le) (sub_nonneg.mpr hy)]

/-- If the lower and upper limits cross in this order, simultaneous coverage
rules out every fit. Errors need not be identical across groups. -/
theorem falsify (p q x y a b X Y : ℝ) (h : p < q)
    (hx : x ≤ X) (hy : Y ≤ y) (sep : X < Y) :
    ¬ (a+p*x ≤ b+p*y ∧ b+q*y ≤ a+q*x) := by
  rintro ⟨l,u⟩
  have := slope p q x y a b h l u
  linarith

/-- A missing answer can move a late-minus-timely error gap in either direction. -/
theorem missing (late early u v l e : ℝ)
    (hl : late ≤ l) (hu : l ≤ late+u) (he : early ≤ e) (hv : e ≤ early+v) :
    late-early-v ≤ l-e ∧ l-e ≤ late-early+u := by
  constructor <;> linarith

end
end ReturnCue

#print axioms ReturnCue.slope
#print axioms ReturnCue.price
#print axioms ReturnCue.endpoints
#print axioms ReturnCue.falsify
#print axioms ReturnCue.missing
