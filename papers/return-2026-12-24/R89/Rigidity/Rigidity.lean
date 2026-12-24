import Speed
import Equality
namespace Speed
open Finset Real
noncomputable section
variable {ι : Type} [Fintype ι]
def mass (w x : ι → ℝ) (k : ℕ) := ∑ i, if x i = (k : ℝ) then w i else 0

theorem pool {n : ℕ} {w x : ι → ℝ} (hw : ∀ i, 0<w i)
    (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ ↑n+1) (hm : moments n w x) (f : ℝ → ℝ) :
    (∑ k ∈ range (n+2), mass w x k * f k) = ∑ i, w i * f (x i) := by
  simp only [mass,Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  obtain ⟨j,hj,hx⟩ := (grid hw lo hi hm i).1
  rw [Finset.sum_eq_single j]
  · simp [hx]
  · intro k _ hk
    simp [hx,Ne.symm hk]
  · intro h
    exact (h (mem_range.mpr (by omega))).elim

theorem rigidity {n : ℕ} {w x : ι → ℝ} (hw : ∀ i, 0<w i) (norm : ∑ i,w i = 1)
    (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ ↑n+1) (hm : moments n w x)
    {k : ℕ} (hk : k ≤ n+1) :
    mass w x k = ((n+1).choose k : ℝ) / 2^(n+1) := by
  apply weights (n+1) _ _ _ hk
  · simpa using (pool hw lo hi hm (fun _ => 1)).trans (by simpa using norm)
  · intro p hp
    have e := (pool hw lo hi hm (fun u => p.eval u * cos (u*π))).trans (hm p (by omega)).2
    refine Eq.trans (Finset.sum_congr rfl ?_) e
    intro j _
    rw [Real.cos_nat_mul_pi]
    ring
end
end Speed
#print axioms Speed.pool
#print axioms Speed.rigidity
