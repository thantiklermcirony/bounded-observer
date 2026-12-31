import Sparse
import Device

namespace Inside523.Clock

open Polynomial Matrix

variable {K ι : Type*} [Field K] [Fintype ι] [DecidableEq ι]

/-- A common scalar cannot supply both missing roots. -/
theorem either (w a : K) (ha : a ≠ 0) (n : ℕ) (none : ∀ b : K, b^n ≠ w) :
    (∀ b : K, b^n ≠ a) ∨ (∀ b : K, b^n ≠ w*a) := by
  by_cases l : ∀ b : K, b^n ≠ a
  · exact Or.inl l
  push Not at l
  obtain ⟨u,hu⟩ := l
  right
  intro v hv
  apply none (v/u)
  rw [div_pow,hu,hv,mul_div_cancel_right₀ _ ha]

theorem obstructed (w a : K) (rel : w^2+w+1 = 0) (cube : w^3 = 1) (s t : ℕ)
    (bad : ∀ b : K, b^(3^(s+1)) ≠ a)
    (M : Matrix ι ι K) (coarse : M^(3^(t+1) * 3^s) = Matrix.scalar ι a) :
    ∃ f, expand K (3^(t+1)) f = M.charpoly := by
  exact Sparse.power _ _ (Sparse.factors (t+1) w rel cube s a bad)
    (Fintype.card ι) _ (Device.factor M _ a coarse)

theorem charge [Nonempty ι] (w a : K) (rel : w^2+w+1 = 0) (cube : w^3 = 1) (ha : a ≠ 0)
    (s t : ℕ) (none : ∀ b : K, b^(3^(s+1)) ≠ w)
    (U V : Matrix ι ι K)
    (left : U^(3^(t+1)*3^s) = Matrix.scalar ι a)
    (right : V^(3^(t+1)*3^s) = Matrix.scalar ι (w*a)) :
    3^(t+1) ∣ Fintype.card ι ∧ (U.trace = 0 ∨ V.trace = 0) := by
  have big : 1 < 3^(t+1) := Nat.one_lt_pow (by omega) (by decide)
  rcases either w a ha _ none with h | h
  · obtain ⟨d,z⟩ := Device.budget U _ big (obstructed w a rel cube s t h U left)
    exact ⟨d,Or.inl z⟩
  · obtain ⟨d,z⟩ := Device.budget V _ big (obstructed w _ rel cube s t h V right)
    exact ⟨d,Or.inr z⟩

theorem fourLevels (w a : K) (rel : w^2+w+1 = 0) (cube : w^3 = 1) (ha : a ≠ 0)
    (U V : Matrix (Fin 2) (Fin 2) K)
    (left : U^3 = Matrix.scalar (Fin 2) a)
    (right : V^3 = Matrix.scalar (Fin 2) (w*a)) :
    ∃ b : K, b^3 = w := by
  by_contra! bad
  have d := (charge w a rel cube ha 0 0 bad U V left right).1
  exact (by decide : ¬ (3^(0+1) ∣ Fintype.card (Fin 2))) d

end Inside523.Clock

#print axioms Inside523.Clock.either
#print axioms Inside523.Clock.obstructed
#print axioms Inside523.Clock.charge
#print axioms Inside523.Clock.fourLevels
