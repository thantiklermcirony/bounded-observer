import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Leaf430

def budget (a b c d e f g h i : ℝ) : ℝ :=
  a^2+b^2+c^2+d^2+e^2+f^2+g^2+h^2+i^2

def minors (a b c d e f g h i : ℝ) : ℝ :=
  e*i-f*h + a*i-c*g + a*e-b*d

theorem split (a b c d e f g h i : ℝ) :
    2*(budget a b c d e f g h i - minors a b c d e f g h i) =
    (a-e)^2+(e-i)^2+(i-a)^2+b^2+d^2+(b+d)^2+c^2+g^2+(c+g)^2+
    f^2+h^2+(f+h)^2 := by
  unfold budget minors
  ring

theorem gap (a b c d e f g h i : ℝ) :
    minors a b c d e f g h i ≤ budget a b c d e f g h i := by
  linarith [split a b c d e f g h i, sq_nonneg (a-e), sq_nonneg (e-i), sq_nonneg (i-a),
    sq_nonneg b, sq_nonneg d, sq_nonneg (b+d), sq_nonneg c, sq_nonneg g,
    sq_nonneg (c+g), sq_nonneg f, sq_nonneg h, sq_nonneg (f+h)]

theorem scalarOnly (a b c d e f g h i : ℝ)
    (he : minors a b c d e f g h i = budget a b c d e f g h i) :
    a=e ∧ e=i ∧ b=0 ∧ c=0 ∧ d=0 ∧ f=0 ∧ g=0 ∧ h=0 := by
  have ht := split a b c d e f g h i
  rw [he, sub_self, mul_zero] at ht
  have hz : (a-e)^2+(e-i)^2+b^2+c^2+d^2+f^2+g^2+h^2 ≤ 0 := by
    linarith [sq_nonneg (i-a), sq_nonneg (b+d), sq_nonneg (c+g),sq_nonneg (f+h)]
  have h1 := sq_nonneg (a-e)
  have h2 := sq_nonneg (e-i)
  have h3 := sq_nonneg b
  have h4 := sq_nonneg c
  have h5 := sq_nonneg d
  have h6 := sq_nonneg f
  have h7 := sq_nonneg g
  have h8 := sq_nonneg h
  have aux (x : ℝ) (h : x^2 ≤ 0) : x = 0 := sq_eq_zero_iff.mp (le_antisymm h (sq_nonneg _))
  exact ⟨sub_eq_zero.mp (aux (a-e) (by linarith)), sub_eq_zero.mp (aux (e-i) (by linarith)),
    aux b (by linarith), aux c (by linarith), aux d (by linarith), aux f (by linarith),
    aux g (by linarith), aux h (by linarith)⟩

open Finset

theorem saturation {ι : Type} (s : Finset ι) (b c : ι → ℝ)
    (hb : ∑ i ∈ s, b i ≤ 3) (hc : ∑ i ∈ s, c i = 3)
    (h : ∀ i ∈ s, c i ≤ b i) : ∀ i ∈ s, b i = c i := by
  have hn : ∀ i ∈ s, 0 ≤ b i-c i := fun i hi => sub_nonneg.mpr (h i hi)
  have ht := sum_nonneg hn
  have hz : ∑ i ∈ s, (b i-c i) = 0 := by
    rw [sum_sub_distrib] at ht ⊢
    linarith
  exact fun i hi => sub_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hn).mp hz i hi)

theorem tested (x y : ℝ) (h : x ≠ 0) (p : x*y=x) : y=1 :=
  mul_left_cancel₀ h (by simpa only [mul_one] using p : x*y=x*1)

end Leaf430

#print axioms Leaf430.split
#print axioms Leaf430.gap
#print axioms Leaf430.scalarOnly
#print axioms Leaf430.saturation
#print axioms Leaf430.tested
