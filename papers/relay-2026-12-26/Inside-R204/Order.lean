import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Filter Topology

namespace OrderCheck
noncomputable section

-- A common apparatus dictionary, read on separating preparations.
theorem move {X Y ι : Type} (F : X → Y) (a : X → X) (b : Y → Y)
    (p : X → ι → ℝ) (q : Y → ι → ℝ) (sep : Function.Injective q)
    (read : ∀ x, q (F x) = p x) (x : X)
    (shift : ∀ i, q (b (F x)) i = p (a x) i) : F (a x) = b (F x) := by
  apply sep
  rw [read]
  exact (funext shift).symm

variable {R S : Type} [Ring R] [Ring S]
def Split (F : R →+ S) (p : S) : Prop :=
  (∀ x y, p*F (x*y) = p*(F x*F y)) ∧
  (∀ x y, (1-p)*F (x*y) = (1-p)*(F y*F x))

theorem signs {F : R →+ S} {p : S} (h : Split F p) (x y : R) :
    p*F (x*y-y*x) = p*(F x*F y-F y*F x) ∧
    (1-p)*F (x*y-y*x) = -((1-p)*(F x*F y-F y*F x)) := by
  rw [map_sub,mul_sub,h.1,h.1,mul_sub (1-p),h.2,h.2,mul_sub,mul_sub,neg_sub]
  exact ⟨rfl,rfl⟩

-- After propagation and separation, the four weak limits are scalar products.
structure Clusters (a b c d : ℂ) where
  plus : ℕ → ℂ
  minus : ℕ → ℂ
  p : Tendsto plus atTop (𝓝 (c*a))
  q : Tendsto plus atTop (𝓝 (c*b))
  r : Tendsto minus atTop (𝓝 (d*a))
  s : Tendsto minus atTop (𝓝 (d*(-b)))

theorem oneSide {a b c d : ℂ} (nz : a ≠ 0) (w : Clusters a b c d) :
    c = 0 ∨ d = 0 := by
  by_cases hc : c = 0
  · exact Or.inl hc
  by_cases hd : d = 0
  · exact Or.inr hd
  have pos := mul_left_cancel₀ hc (tendsto_nhds_unique w.p w.q)
  have neg := mul_left_cancel₀ hd (tendsto_nhds_unique w.r w.s)
  have bad : 2*a = 0 := by
    rw [two_mul]
    exact (congrArg₂ (· + ·) pos neg).trans (add_neg_cancel b)
  exact False.elim (nz ((mul_eq_zero.mp bad).resolve_left (by norm_num)))

theorem orientation {F : R →+ S} {p : S} (split : Split F p)
    {a b c d : ℂ} (nz : a ≠ 0) (w : Clusters a b c d)
    (faithful : c = 0 → p = 0) (other : d = 0 → 1-p = 0) :
    (∀ x y, F (x*y) = F x*F y) ∨ (∀ x y, F (x*y) = F y*F x) := by
  rcases oneSide nz w with hc|hd
  · right
    simpa only [faithful hc,sub_zero,one_mul] using split.2
  · left
    simpa only [(sub_eq_zero.mp (other hd)).symm,one_mul] using split.1

-- Positive and negative energy in the same faithful clock direction are incompatible.
theorem direction {V W : Type} [AddCommGroup W] {P : V → Prop} {Q : W → Prop}
    (pointed : ∀ z, Q z → Q (-z) → z = 0)
    {g : V → W} {e : V} (nonzero : g e ≠ 0)
    (stable : P e) (future : Q (g e))
    (anti : ∀ x, P x → Q (-(g x))) : False :=
  nonzero (pointed _ future (anti _ stable))

end
end OrderCheck

#print axioms OrderCheck.move
#print axioms OrderCheck.signs
#print axioms OrderCheck.oneSide
#print axioms OrderCheck.orientation
#print axioms OrderCheck.direction
