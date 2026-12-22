import Capacity
noncomputable section
open Finset
namespace Window

/-- Half-line estimate. The coefficients F are squared Fourier magnitudes. -/
theorem early (d : ℕ) (t : ℝ) (F : ℕ → ℝ)
    (pos : ∀ j, 0 ≤ F j) (norm : (∑ r ∈ range d, F (r+1)) ≤ 1/2) :
    (∑ r ∈ range d, ((r:ℝ)+1)^2 * F (r+1) / t^2) ≤ (d:ℝ)^2 / (2*t^2) := by
  rw [← Finset.sum_div]
  calc
    _ ≤ ((d:ℝ)^2 * ∑ r ∈ range d, F (r+1)) / t^2 := by
      apply div_le_div_of_nonneg_right _ (sq_nonneg _)
      rw [Finset.mul_sum]
      refine sum_le_sum fun i hi => ?_
      have h : (i:ℝ)+1 ≤ d := by exact_mod_cast Nat.succ_le_of_lt (mem_range.mp hi)
      exact mul_le_mul_of_nonneg_right (by gcongr) (pos _)
    _ ≤ ((d:ℝ)^2 * (1/2)) / t^2 := by gcongr
    _ = _ := by ring

def loss (d L : ℕ) : ℝ := 8 * ((d:ℝ)/L)^2 + 2*(5/6)^L

theorem window (d L : ℕ) (t : ℝ) (hL : 0 < L) (ht : (L:ℝ)/4 ≤ t)
    (F : ℕ → ℝ) (pos : ∀ j, 0 ≤ F j) (norm : (∑ r ∈ range d, F (r+1)) ≤ 1/2)
    (bad : ℝ)
    (leak : bad ≤ (∑ r ∈ range d, ((r:ℝ)+1)^2 * F (r+1) / t^2) + 2*(5/6)^L) :
    bad ≤ loss d L := by
  have hp : (0:ℝ) < L := by exact_mod_cast hL
  apply le_trans leak
  unfold loss
  refine add_le_add ?_ le_rfl
  refine (early d t F pos norm).trans ?_
  calc
    _ ≤ (d:ℝ)^2 / (2*((L:ℝ)/4)^2) := by gcongr
    _ = _ := by field_simp; ring

/-- Every position outside the first d counts as a full success. -/
theorem one {X : Type} [Fintype X] (p e : X → ℝ) (A : Finset X)
    (d L : ℕ) (t : ℝ) (hL : 0 < L) (ht : (L:ℝ)/4 ≤ t)
    (F : ℕ → ℝ) (pos : ∀ j, 0 ≤ F j) (norm : (∑ r ∈ range d, F (r+1)) ≤ 1/2)
    (bad : ℝ)
    (leak : bad ≤ (∑ r ∈ range d, ((r:ℝ)+1)^2 * F (r+1) / t^2) + 2*(5/6)^L)
    (hp : ∀ x, 0 ≤ p x) (he : ∀ x, 0 ≤ e x)
    (valid : ∀ x ∈ A, 1 - bad ≤ e x) :
    (1 - loss d L) * Capacity.weight p A ≤ Capacity.power p e := by
  refine Capacity.floor p e A _ hp he (fun i hi => le_trans ?_ (valid i hi))
  exact sub_le_sub_left (window d L t hL ht F pos norm bad leak) 1

end Window

#print axioms Window.early
#print axioms Window.window
#print axioms Window.one
