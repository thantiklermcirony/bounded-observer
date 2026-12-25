import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Tangent

theorem floor_and_bias (a b s w : ℝ) (ha : 0 < a) (hb : 0 < b)
    (forward : 0 ≤ s + 2*a*w - a^2) (backward : 0 ≤ s - 2*b*w - b^2) :
    a*b ≤ s ∧ (s=a*b → w=(a-b)/2) := by
  constructor
  · apply le_of_mul_le_mul_left _ (add_pos ha hb)
    linarith [mul_nonneg hb.le forward, mul_nonneg ha.le backward]
  · intro h
    subst s
    apply le_antisymm
    · apply le_of_mul_le_mul_left _ hb
      linarith
    · apply le_of_mul_le_mul_left _ ha
      linarith

theorem zero_slope (c d : ℝ) (pos : ∀ t : ℝ, 0 ≤ 2*t*c + t^2*d) : c=0 := by
  have hd : 0 ≤ d := by linarith [pos 1, pos (-1)]
  have hp : 0 < d+1 := by linarith
  have h := pos (-c/(d+1))
  field_simp at h
  nlinarith [mul_nonneg (sq_nonneg c) hd]

theorem mixed (a b u w s z : ℝ)
    (pos : ∀ t : ℝ, 0 ≤ a*b + 2*t*s + t^2*z +
      2*(a+t*u)*((a-b)/2+t*w) - (a+t*u)^2) :
    s=(a+b)/2*u-a*w := by
  have key := zero_slope (s-((a+b)/2*u-a*w)) (z+2*u*w-u^2) (by
    intro t
    linarith [pos t])
  linarith

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- One pooled static equality under positivity for both ends and supported tilts.
    i,j are basis directions and k ranges over the tested polarizations. -/
theorem all_entries (a b : ι → ℝ) (u : ι → ι → ℝ)
    (S : κ → ι → ι → ℝ) (W : κ → ι → ℝ)
    (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i)
    (forward : ∀ k i, 0 ≤ S k i i + 2*a i*W k i - (a i)^2)
    (backward : ∀ k i, 0 ≤ S k i i - 2*b i*W k i - (b i)^2)
    (supported : ∀ k i j (t : ℝ), 0 ≤ S k i i + 2*t*S k i j + t^2*S k j j +
      2*(a i+t*u i j)*(W k i+t*W k j) - (a i+t*u i j)^2)
    (pooled : ∑ k, ∑ i, (S k i i-a i*b i) = 0) :
    (∀ k i, W k i = (a i-b i)/2) ∧
    (∀ k i j, S k i j = (a i+b i)/2 * u i j-a i*((a j-b j)/2)) := by
  have base := fun k i => floor_and_bias _ _ _ _ (ha i) (hb i)
    (forward k i) (backward k i)
  have pos : ∀ k i, 0 ≤ S k i i-a i*b i := fun k i => sub_nonneg.mpr (base k i).1
  have equal : ∀ k i, S k i i = a i*b i := by
    intro k i
    have p := Finset.single_le_sum (f:=fun j => S k j j-a j*b j)
      (fun j _ => pos k j) (Finset.mem_univ i)
    have q := Finset.single_le_sum (f:=fun l => ∑ j, (S l j j-a j*b j))
      (fun l _ => Finset.sum_nonneg (fun j _ => pos l j)) (Finset.mem_univ k)
    linarith [pos k i]
  have w : ∀ k i, W k i = (a i-b i)/2 := fun k i => (base k i).2 (equal k i)
  refine ⟨w, ?_⟩
  intro k i j
  apply mixed _ _ _ _ _ (S k j j)
  intro t
  have h := supported k i j t
  rw [equal k i, w k i, w k j] at h
  exact h

theorem spread (s d t : ℝ) (hd : 0 ≤ d)
    (g : ∀ x : ℝ, 0 ≤ s + 2*x*t + x^2*d) :
    t^2 ≤ s*d := by
  rcases hd.eq_or_lt with e | h
  · subst d
    have f (x : ℝ) : 0 ≤ s + 2*x*t := by linarith [g x]
    have y : t = 0 := by
      by_contra ht
      have z := f (-(s+1)/(2*t))
      have m : 2*(-(s+1)/(2*t))*t = -(s+1) := by field_simp
      linarith
    simp [y]
  have y := g (-t/d)
  field_simp at y
  linarith

end Tangent
#print axioms Tangent.floor_and_bias
#print axioms Tangent.zero_slope
#print axioms Tangent.mixed
#print axioms Tangent.all_entries
#print axioms Tangent.spread
