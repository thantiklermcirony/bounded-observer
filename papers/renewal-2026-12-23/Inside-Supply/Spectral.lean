import Capacity
noncomputable section
open Finset Capacity
namespace Spectral
variable {X Y : Type} [Fintype X] [Fintype Y]

def joint (p : X → ℝ) (w : X → Y → ℝ) (z : X × Y) := p z.1 * w z.1 z.2

/-- First exponential moment. The per-row inequality follows in the paper
from dominating one rank-one term in each charge sector. -/
theorem plus (p : X → ℝ) (u : Y → ℝ) (w : X → Y → ℝ) (v : ℝ)
    (mass : ∑ x, p x = 1) (pos : ∀ i, 0 ≤ p i)
    (sector : ∀ i, (∑ j, w i j * (p i / u j)) ≤ v) :
    power (joint p w) (fun z => p z.1 / u z.2) ≤ v := by
  unfold power joint
  rw [Fintype.sum_prod_type]
  simp only [mul_assoc, ← Finset.mul_sum]
  calc
    _ ≤ ∑ i, p i * v := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (sector i) (pos i)
    _ = _ := by rw [← Finset.sum_mul,mass,one_mul]

theorem minus (p : X → ℝ) (u : Y → ℝ) (w : X → Y → ℝ)
    (pos : ∀ i, 0 < p i) (mass : ∑ j, u j = 1)
    (cols : ∀ j, ∑ i, w i j = 1) :
    power (joint p w) (fun z => u z.2 / p z.1) = 1 := by
  unfold power joint
  rw [Fintype.sum_prod_type,Finset.sum_comm,← mass]
  apply sum_congr rfl
  intro j _
  calc
    _ = ∑ i, w i j * u j := by
      apply sum_congr rfl
      intro i _
      dsimp
      have hp := (pos i).ne'
      field_simp
    _ = _ := by rw [← Finset.sum_mul,cols,one_mul]

/-- Ratio outliers cost at most (v+1)/t. -/
theorem tails (p : X → ℝ) (u : Y → ℝ) (w : X → Y → ℝ)
    (v t : ℝ) (bad : Finset (X × Y))
    (hp : ∀ i, 0 < p i) (hu : ∀ i, 0 < u i)
    (hw : ∀ i j, 0 ≤ w i j)
    (pn : ∑ i, p i = 1) (un : ∑ j, u j = 1)
    (cols : ∀ j, ∑ i, w i j = 1)
    (sector : ∀ i, (∑ j, w i j * (p i / u j)) ≤ v)
    (out : ∀ z ∈ bad, t ≤ p z.1 / u z.2 ∨ t ≤ u z.2 / p z.1) :
    t * weight (joint p w) bad ≤ v + 1 := by
  let e : X × Y → ℝ := fun z => p z.1 / u z.2 + u z.2 / p z.1
  have a : ∀ z, 0 ≤ p (Prod.fst z) / u (Prod.snd z) := fun z => div_nonneg (hp _).le (hu _).le
  have b : ∀ z : X × Y, 0 ≤ u z.2 / p z.1 := fun z => div_nonneg (hu _).le (hp _).le
  have adv : ∀ z ∈ bad, t ≤ e z := by
    intro z hz
    rcases out z hz with h|h
    · exact le_add_of_le_of_nonneg h (b z)
    · exact le_add_of_nonneg_of_le (a z) h
  refine (Capacity.floor (joint p w) e bad t
      (fun _ => mul_nonneg (hp _).le (hw _ _)) (fun z => add_nonneg (a z) (b z)) adv).trans ?_
  have h := add_le_add (plus p u w v pn (fun i => (hp i).le) sector)
    (minus p u w hp un cols).le
  simp only [power,e,mul_add,sum_add_distrib]
  exact h

end Spectral

#print axioms Spectral.plus
#print axioms Spectral.minus
#print axioms Spectral.tails
