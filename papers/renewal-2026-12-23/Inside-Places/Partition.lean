import Mathlib.Basic.Real.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic.Linarith

namespace Partition
variable {V : Type*} {E : V → V → Prop}
def fits (E : V → V → Prop) (s : V → Bool) := ∀ i j, E i j → s i ≠ s j

theorem propagate {s t : V → Bool} (hs : fits E s) (ht : fits E t)
    {i j : V} (path : Relation.ReflTransGen E i j) (hi : s i = t i) :
    s j = t j := by
  induction path with
  | refl => exact hi
  | @tail a b _ h ih =>
    have x := hs a b h
    have y := ht a b h
    rw [← ih] at y
    cases a' : s a <;> cases b' : s b <;> cases c' : t b <;> simp_all

theorem unique (r : V) (con : ∀ i, Relation.ReflTransGen E r i)
    {s t : V → Bool} (hs : fits E s) (ht : fits E t) :
    s = t ∨ s = (fun i => !(t i)) := by
  by_cases h : s r = t r
  · exact Or.inl (funext fun i => propagate hs ht (con i) h)
  · have hn : fits E (fun i => !(t i)) := by
      intro i j e
      simpa using ht i j e
    have g : s r = (!(t r)) := by cases a : s r <;> cases b : t r <;> simp_all
    exact Or.inr (funext fun i => propagate hs hn (con i) g)

theorem safe {m u v δ : ℝ} (e : |m-u| ≤ δ) (f : |v-u| ≤ δ) (h : 2*δ < |m-v|) :
    False := by
  rw [abs_le] at e f
  rcases lt_abs.mp h with l | l <;> linarith

theorem present {m v x y δ : ℝ} (e : |m-x| ≤ δ) (f : |v-y| ≤ δ)
    (h : 4*δ < |x-y|) : 2*δ < |m-v| := by
  rw [abs_le] at e f
  apply lt_abs.mpr
  rcases lt_abs.mp h with l | l
  · left; linarith
  · right; linarith

theorem inferred (r : V) (con : ∀ i, Relation.ReflTransGen E r i)
    {s t : V → Bool} (δ : ℝ) (a b : V → V → ℝ)
    (det : ∀ i j, E i j → 2*δ < |a i j - b i j|)
    (compat : ∀ u, u = s ∨ u = t → ∀ i j, u i = u j →
      ∃ x, |a i j - x| ≤ δ ∧ |b i j - x| ≤ δ) :
    s = t ∨ s = (fun i => !(t i)) := by
  have ok : ∀ u, u = s ∨ u = t → fits E u := by
    intro u hu i j e eq
    obtain ⟨_, h, k⟩ := compat u hu i j eq
    exact safe h k (det i j e)
  exact unique r con (ok s (.inl rfl)) (ok t (.inr rfl))

end Partition

#print axioms Partition.propagate
#print axioms Partition.unique
#print axioms Partition.safe
#print axioms Partition.present
#print axioms Partition.inferred
