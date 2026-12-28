import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith

/-!
R334. Six strict middle tests on a single joint assignment of real scores.
Ties give zero. No independence or ordering assumptions are needed.
-/

namespace Local334
noncomputable section
open Finset

abbrev Interior (t l r : ℝ) : Prop := (l < t ∧ t < r) ∨ (r < t ∧ t < l)

def between (t l r : ℝ) : ℝ := if Interior t l r then 1 else 0

theorem bounds (t l r : ℝ) : 0 ≤ between t l r ∧ between t l r ≤ 1 := by
  unfold between
  split <;> norm_num

/-- If all three forward events occur, two of the new readings straddle
an old reading. Only the orientations of the three tests matter. -/
theorem straddle {a b c x y z : ℝ}
    (hx : Interior x b c) (hy : Interior y a c) (hz : Interior z a b) :
    Interior a y z ∨ Interior b x z ∨ Interior c x y := by
  rcases hx with hx|hx
  · rcases hz with hz|hz
    · exact .inr (.inl (.inr ⟨hz.2,hx.1⟩))
    rcases hy with hy|hy
    · exact .inl (.inr ⟨hz.2,hy.1⟩)
    · exact .inr (.inr (.inl ⟨hx.2,hy.1⟩))
  · rcases hz with hz|hz
    · rcases hy with hy|hy
      · exact .inr (.inr (.inr ⟨hy.2,hx.1⟩))
      · exact .inl (.inl ⟨hy.2,hz.1⟩)
    · exact .inr (.inl (.inl ⟨hx.2,hz.1⟩))

theorem six (a b c x y z : ℝ) :
    between x b c + between y a c + between z a b -
    between a y z - between b x z - between c x y ≤ 2 := by
  have hx := (bounds x b c).2
  have hy := (bounds y a c).2
  have hz := (bounds z a b).2
  have ha := (bounds a y z).1
  have hb := (bounds b x z).1
  have hc := (bounds c x y).1
  have yes (t l r : ℝ) (h : Interior t l r) : between t l r = 1 := by
    simp only [between,h,↓reduceIte]
  have no (t l r : ℝ) (h : ¬ Interior t l r) : between t l r = 0 := by
    simp only [between,h,↓reduceIte]
  by_cases ex : Interior x b c
  · by_cases ey : Interior y a c
    · by_cases ez : Interior z a b
      · rcases straddle ex ey ez with h|h|h
        · linarith [yes _ _ _ h]
        · linarith [yes _ _ _ h]
        · linarith [yes _ _ _ h]
      · linarith [no _ _ _ ez]
    · linarith [no _ _ _ ey]
  · linarith [no _ _ _ ex]

/-- Two forward hits and no reverse hits. -/
theorem sharp :
    between 1 3 6 + between 2 0 6 + between (5/2) 0 3 -
    between 0 2 (5/2) - between 3 1 (5/2) - between 6 1 2 = 2 := by
  norm_num [between, Interior]

def hits (a b c x y z : ℝ) : ℝ :=
  between x b c + between y a c + between z a b

variable {ι : Type*} [Fintype ι] (p a b c x y z : ι → ℝ)

def mean : ℝ := ∑ i, p i * hits (a i) (b i) (c i) (x i) (y i) (z i)

theorem mixture (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) :
    mean p a b c x y z - mean p x y z a b c ≤ 2 := by
  unfold mean
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ i, p i * 2 := by
      apply sum_le_sum
      intro i _
      rw [← mul_sub]
      apply mul_le_mul_of_nonneg_left _ (hp i)
      unfold hits
      linarith [six (a i) (b i) (c i) (x i) (y i) (z i)]
    _ = 2 := by rw [← sum_mul,hs,one_mul]

/-- Z and V are the average forward and reverse hit rates per test. -/
theorem margin (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    {Z V : ℝ} (hz : mean p a b c x y z = 3*Z) (hv : mean p x y z a b c = 3*V) :
    3*(Z-V) ≤ 2 := by
  linarith [mixture p a b c x y z hp hs]

end

#print axioms bounds
#print axioms straddle
#print axioms six
#print axioms sharp
#print axioms mixture
#print axioms margin

end Local334
