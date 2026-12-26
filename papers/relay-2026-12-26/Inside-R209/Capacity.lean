import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Topology.MetricSpace.Pseudo.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Abel

namespace Capacity209
noncomputable section
open Finset

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {ι κ : Type*} {B L : ℝ}

-- The finite spectral version of the tail estimate. For a general spectral
-- measure the Hilbert-space statements use the integrated form of this bound.
theorem finite_tail [Fintype κ] (p e : κ → ℝ) (hp : ∀ i, 0 ≤ p i) (he : ∀ i, 0 ≤ e i)
    (hL : 0 < L) (hB : (∑ i, e i * p i) ≤ B) :
    (∑ i, if L < e i then p i else 0) ≤ B / L := by
  apply (le_div_iff₀ hL).mpr
  rw [mul_comm, mul_sum]
  apply le_trans _ hB
  apply sum_le_sum
  intro i _
  split
  · next h => exact mul_le_mul_of_nonneg_right h.le (hp i)
  · rw [mul_zero]
    exact mul_nonneg (he i) (hp i)

variable {K : Submodule ℂ E} [K.HasOrthogonalProjection] {x : ι → E}

theorem projection_split (K : Submodule ℂ E) [K.HasOrthogonalProjection] (v : E) :
    ‖v‖^2 = ‖K.starProjection v‖^2 + ‖v - K.starProjection v‖^2 := by
  have hmem : K.starProjection v ∈ K := by
    rw [K.starProjection_apply]
    exact (K.orthogonalProjectionOnto v).property
  have horth := (K.mem_orthogonal _).mp
    (Submodule.sub_starProjection_mem_orthogonal v) _ hmem
  have h := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero _ _ horth
  rw [add_sub_cancel] at h
  simpa only [sq] using h

theorem retained {v : E} (hv : ‖v‖ = 1)
    (tail : ‖v - K.starProjection v‖^2 ≤ B / L) :
    1 - B / L ≤ ‖K.starProjection v‖^2 := by
  have h := projection_split K v
  rw [hv] at h
  linarith

-- Orthogonality after projection is an extra premise for this sharper separation.
theorem projected_separation (hx : Orthonormal ℂ x)
    (tail : ∀ i, ‖x i - K.starProjection (x i)‖^2 ≤ B / L)
    (ho : ∀ i j, i ≠ j → inner ℂ (K.starProjection (x i)) (K.starProjection (x j)) = 0)
    {i j : ι} (hij : i ≠ j) :
    2 * (1 - B / L) ≤ dist (K.starProjection (x i)) (K.starProjection (x j)) ^ 2 := by
  rw [dist_eq_norm, norm_sub_sq (𝕜 := ℂ), ho i j hij, map_zero]
  linarith [retained (hx.norm_eq_one i) (tail i), retained (hx.norm_eq_one j) (tail j)]

-- A net at half the separation radius gives an explicit packing bound.
omit [InnerProductSpace ℂ E] in
theorem packing_bound {y : ι → E} {C : Set E} {δ : ℝ}
    (fin : C.Finite) (cover : ∀ i, ∃ z ∈ C, dist (y i) z < δ / 2)
    (sep : ∀ i j, i ≠ j → δ ≤ dist (y i) (y j)) :
    Finite ι ∧ Nat.card ι ≤ Nat.card C := by
  let _ := fin.fintype
  have h : ∀ i, ∃ z : C, dist (y i) z.val < δ / 2 := by
    intro i
    obtain ⟨z, hz, hd⟩ := cover i
    exact ⟨⟨z, hz⟩, hd⟩
  choose f hf using h
  have inj : Function.Injective f := by
    intro i j he
    by_contra hij
    have hi := hf i
    rw [he] at hi
    have ht := dist_triangle (y i) (f j).val (y j)
    rw [dist_comm (f j).val] at ht
    linarith [hf j, sep i j hij]
  exact ⟨Finite.of_injective f inj, Nat.card_le_card_of_injective f inj⟩

omit [InnerProductSpace ℂ E] in
theorem finite_of_precompact {y : ι → E} {S : Set E} {D : ℝ}
    (hS : TotallyBounded S) (hy : ∀ i, y i ∈ S)
    (hD : 0 < D) (sep : ∀ i j, i ≠ j → D ≤ dist (y i) (y j)^2) : Finite ι := by
  obtain ⟨C, hC, hc⟩ := Metric.totallyBounded_iff.mp hS (Real.sqrt D / 2) (by positivity)
  have cover : ∀ i, ∃ z ∈ C, dist (y i) z < Real.sqrt D / 2 := by
    intro i
    obtain ⟨z, hz, hb⟩ := Set.mem_iUnion₂.mp (hc (hy i))
    exact ⟨z, hz, Metric.mem_ball.mp hb⟩
  exact (packing_bound hC cover (fun i j hij =>
    Real.sqrt_le_iff.mpr ⟨dist_nonneg, sep i j hij⟩)).1

theorem finite_projected {S : Set E} (hS : IsCompact (closure S))
    (hx : Orthonormal ℂ x) (hL : 0 < L) (hb : B < L)
    (energy : ι → ℝ) (hB : ∀ i, energy i ≤ B)
    (cut : ∀ i, L * ‖x i - K.starProjection (x i)‖^2 ≤ energy i)
    (ho : ∀ i j, i ≠ j → inner ℂ (K.starProjection (x i)) (K.starProjection (x j)) = 0)
    (mem : ∀ i, K.starProjection (x i) ∈ S) : Finite ι := by
  have tail : ∀ i, ‖x i - K.starProjection (x i)‖^2 ≤ B / L := by
    intro i
    rw [le_div_iff₀ hL, mul_comm]
    exact (cut i).trans (hB i)
  have hd : 0 < 2 * (1 - B / L) := by
    have h := (div_lt_one hL).mpr hb
    linarith
  exact finite_of_precompact hS.totallyBounded (fun i => subset_closure (mem i)) hd
    (fun _ _ hij => projected_separation hx tail ho hij)

-- If projection mixes the sectors, a higher cutoff still gives separation.
theorem unrestricted_separation (hx : Orthonormal ℂ x)
    (tail : ∀ i, ‖x i - K.starProjection (x i)‖^2 ≤ B / L)
    {i j : ι} (hij : i ≠ j) :
    2 - 4 * (B / L) ≤ dist (K.starProjection (x i)) (K.starProjection (x j)) ^ 2 := by
  let u := x i - K.starProjection (x i)
  let v := x j - K.starProjection (x j)
  have hu : ‖u‖^2 ≤ B / L := tail i
  have hv : ‖v‖^2 ≤ B / L := tail j
  have htail : ‖u-v‖^2 ≤ 4 * (B / L) := by
    have h := pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le u v) 2
    nlinarith [sq_nonneg (‖u‖ - ‖v‖)]
  have hs := projection_split K (x i - x j)
  have eq : x i - x j - (K.starProjection (x i) - K.starProjection (x j)) = u - v := by
    unfold u v
    abel
  rw [map_sub, eq, norm_sub_sq (𝕜 := ℂ) (x i), hx.inner_eq_zero hij,
    map_zero, hx.norm_eq_one, hx.norm_eq_one] at hs
  rw [dist_eq_norm]
  linarith only [htail, hs]

theorem finite_without_projected_orthogonality {S : Set E} (hS : IsCompact (closure S))
    (hx : Orthonormal ℂ x) (hL : 0 < L) (hb : 2*B < L)
    (tail : ∀ i, ‖x i - K.starProjection (x i)‖^2 ≤ B / L)
    (mem : ∀ i, K.starProjection (x i) ∈ S) : Finite ι := by
  have hd : 0 < 2 - 4 * (B / L) := by
    have h : B / L < 1 / 2 := (div_lt_iff₀ hL).mpr (by linarith)
    linarith
  exact finite_of_precompact hS.totallyBounded (fun i => subset_closure (mem i)) hd
    (fun _ _ hij => unrestricted_separation hx tail hij)

-- Finite factorization estimate. The vectors v need not be orthogonal.
theorem bessel_pairing [Fintype ι] (hx : Orthonormal ℂ x) (d : ι → ℝ) (v : E) :
    (∑ j, d j * ‖inner ℂ (x j) v‖) ≤ Real.sqrt (∑ j, d j ^ 2) * ‖v‖ := by
  have hs : 0 ≤ ∑ j, d j ^ 2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have h := sum_mul_sq_le_sq_mul_sq univ d (fun j => ‖inner ℂ (x j) v‖)
  have h' := h.trans (mul_le_mul_of_nonneg_left (hx.sum_inner_products_le v) hs)
  have ha := Real.le_sqrt_of_sq_le h'
  rwa [Real.sqrt_mul hs, Real.sqrt_sq (norm_nonneg v)] at ha

theorem diagonal_bound [Fintype ι] [Fintype κ] (hx : Orthonormal ℂ x)
    (d : ι → ℝ) (v : κ → E) (c : κ → ℝ)
    (hd : ∀ j, 0 ≤ d j) (hc : ∀ i, 0 ≤ c i)
    (bound : ∀ j, d j ≤ ∑ i, c i * ‖inner ℂ (x j) (v i)‖) :
    Real.sqrt (∑ j, d j ^ 2) ≤ ∑ i, c i * ‖v i‖ := by
  let D := Real.sqrt (∑ j, d j ^ 2)
  have hd0 : 0 ≤ D := Real.sqrt_nonneg _
  have hs : D^2 = ∑ j, d j ^ 2 := Real.sq_sqrt (sum_nonneg (fun _ _ => sq_nonneg _))
  have h : D^2 ≤ D * ∑ i, c i * ‖v i‖ := by
    calc
      D^2 = ∑ j, d j ^ 2 := hs
      _ ≤ ∑ j, ∑ i, c i * (d j * ‖inner ℂ (x j) (v i)‖) := by
        apply sum_le_sum
        intro j _
        rw [sq]
        have h' := mul_le_mul_of_nonneg_left (bound j) (hd j)
        rw [mul_sum] at h'
        simpa only [mul_left_comm (d j)] using h'
      _ = ∑ i, c i * ∑ j, d j * ‖inner ℂ (x j) (v i)‖ := by
        rw [sum_comm]
        simp only [mul_sum]
      _ ≤ ∑ i, c i * (D * ‖v i‖) :=
        sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (bessel_pairing hx d (v i)) (hc i)
      _ = D * ∑ i, c i * ‖v i‖ := by
        rw [mul_sum]
        simp only [mul_left_comm D]
  change D ≤ _
  rcases hd0.eq_or_lt with hz | hpos
  · rw [← hz]
    exact sum_nonneg fun i _ => mul_nonneg (hc i) (norm_nonneg _)
  · rw [sq] at h
    exact le_of_mul_le_mul_left h hpos

end
end Capacity209

#print axioms Capacity209.finite_tail
#print axioms Capacity209.projection_split
#print axioms Capacity209.retained
#print axioms Capacity209.projected_separation
#print axioms Capacity209.packing_bound
#print axioms Capacity209.finite_of_precompact
#print axioms Capacity209.finite_projected
#print axioms Capacity209.unrestricted_separation
#print axioms Capacity209.finite_without_projected_orthogonality
#print axioms Capacity209.bessel_pairing
#print axioms Capacity209.diagonal_bound
