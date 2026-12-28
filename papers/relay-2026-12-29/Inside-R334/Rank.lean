import Mathlib

/-!
# R334. A dimension bound from mismatched prefix and query amplitudes

Queries are linear on one common vector space. One vector is selected per
prefix. All expectations here are finite nonnegative weighted sums.
-/

noncomputable section
namespace PrefixRank

open Module

variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Column dominance excludes the eigenvalue zero by Gershgorin. -/
theorem full_rank {K : Type*} [NormedField K] (B : Matrix I I K)
    (h : ∀ j, ∑ i ∈ Finset.univ.erase j, ‖B i j‖ < ‖B j j‖) :
    B.rank = Fintype.card I := by
  apply B.rank_of_isUnit
  exact (B.isUnit_iff_isUnit_det).mpr (isUnit_iff_ne_zero.mpr (det_ne_zero_of_sum_col_lt_diag h))

section Linear

variable {K V : Type*} [NormedField K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

def response (l : I → V →ₗ[K] K) (v : I → V) : Matrix I I K :=
  Matrix.of fun i j => l i (v j)

omit [DecidableEq I] in
/-- Express all vectors in a single basis. The width of the first factor
is the dimension of the common space, independently of the number of probes. -/
theorem rank_bound (l : I → V →ₗ[K] K) (v : I → V) :
    (response l v).rank ≤ finrank K V := by
  let b := finBasis K V
  let L : Matrix I (Fin (finrank K V)) K := Matrix.of fun i k => l i (b k)
  let X : Matrix (Fin (finrank K V)) I K := Matrix.of fun k j => b.repr (v j) k
  have e : response l v = L * X := by
    ext i j
    have h := congrArg (l i) (b.sum_repr (v j))
    simp only [map_sum, map_smul, smul_eq_mul] at h
    rw [Matrix.mul_apply]
    exact h.symm.trans <| Finset.sum_congr rfl fun k _ => mul_comm _ _
  rw [e]
  exact (Matrix.rank_mul_le_left L X).trans (L.rank_le_card_width.trans (Fintype.card_fin _).le)

/-- The strict pivot test forces one dimension for every prefix. -/
theorem prefix_bound (l : I → V →ₗ[K] K) (v : I → V)
    (h : ∀ j, ∑ i ∈ Finset.univ.erase j, ‖l i (v j)‖ < ‖l j (v j)‖) :
    Fintype.card I ≤ finrank K V :=
  (full_rank (response l v) h).symm.le.trans (rank_bound l v)

end Linear

section Selection

variable {T : Type*} [Fintype T]

/-- At least one positive-weight member inherits a strict expected inequality. -/
theorem positive_witness (w a b : T → ℝ) (hw : ∀ t, 0 ≤ w t)
    (h : ∑ t, w t * a t < ∑ t, w t * b t) :
    ∃ t, 0 < w t ∧ a t < b t := by
  obtain ⟨t, _, ht⟩ := Finset.exists_lt_of_sum_lt h
  refine ⟨t, ?_, ?_⟩
  · exact lt_of_le_of_ne (hw t) fun e => by simp [← e] at ht
  · exact lt_of_not_ge fun le => ht.not_ge (mul_le_mul_of_nonneg_left le (hw t))

def rms (w a : T → ℝ) : ℝ := Real.sqrt (∑ t, w t * (a t)^2)

theorem weighted_cauchy (w a b : T → ℝ) (hw : ∀ t, 0 ≤ w t) :
    ∑ t, w t * a t * b t ≤ rms w a * rms w b := by
  have h := Real.sum_mul_le_sqrt_mul_sqrt Finset.univ
    (fun t => Real.sqrt (w t) * a t) (fun t => Real.sqrt (w t) * b t)
  have e (t : T) : Real.sqrt (w t) * a t * (Real.sqrt (w t) * b t) = w t * a t * b t := by
    rw [mul_mul_mul_comm, Real.mul_self_sqrt (hw t), mul_assoc]
  simpa only [rms, e, mul_pow, Real.sq_sqrt (hw _)] using h

/-- Reweight by the target amplitude and use Cauchy-Schwarz.
This selects a component from a mixture even when only mean squares are known. -/
theorem rms_witness (w : T → ℝ) (a : I → T → ℝ) (j : I)
    (hw : ∀ t, 0 ≤ w t) (ha : ∀ t, 0 ≤ a j t)
    (h : ∑ i ∈ Finset.univ.erase j, rms w (a i) < rms w (a j)) :
    ∃ t, 0 < w t ∧ ∑ i ∈ Finset.univ.erase j, a i t < a j t := by
  have pos : 0 < rms w (a j) :=
    lt_of_le_of_lt (Finset.sum_nonneg fun _ _ => Real.sqrt_nonneg _) h
  have m : ∑ t, w t * a j t * (∑ i ∈ Finset.univ.erase j, a i t) <
      ∑ t, w t * a j t * a j t := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    calc
      _ ≤ ∑ i ∈ Finset.univ.erase j, rms w (a j) * rms w (a i) :=
        Finset.sum_le_sum fun i _ => weighted_cauchy w (a j) (a i) hw
      _ < rms w (a j) * rms w (a j) := by
        rw [← Finset.mul_sum]
        exact mul_lt_mul_of_pos_left h pos
      _ = _ := by
        rw [rms, Real.mul_self_sqrt (Finset.sum_nonneg fun t _ =>
          mul_nonneg (hw t) (sq_nonneg _))]
        simp only [sq, mul_assoc]
  obtain ⟨t, ht, et⟩ := positive_witness (fun t => w t * a j t)
    (fun t => ∑ i ∈ Finset.univ.erase j, a i t) (a j)
    (fun t => mul_nonneg (hw t) (ha t)) m
  exact ⟨t, lt_of_le_of_ne (hw t) fun e => by simp [← e] at ht, et⟩

end Selection

section Mixtures

variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
  [NormedAddCommGroup W] [NormedSpace ℂ W]
  {T : I → Type*} [∀ j, Fintype (T j)]

/-- A vector-valued query may have many outputs. For row i, take a norming
functional of the selected diagonal output. This preserves the diagonal norm
and cannot increase any other norm in that row. -/
theorem detector_bound (L : I → V →ₗ[ℂ] W) (v : I → V)
    (h : ∀ j, ∑ i ∈ Finset.univ.erase j, ‖L i (v j)‖ < ‖L j (v j)‖) :
    Fintype.card I ≤ finrank ℂ V := by
  choose g hg eq using fun i => exists_dual_vector'' ℂ (L i (v i))
  apply prefix_bound (fun i => (g i).toLinearMap.comp (L i)) v
  intro j
  change ∑ i ∈ Finset.univ.erase j, ‖g i (L i (v j))‖ < ‖g j (L j (v j))‖
  rw [eq, RCLike.norm_ofReal, abs_of_nonneg (norm_nonneg _)]
  exact lt_of_le_of_lt (Finset.sum_le_sum fun i _ =>
    ((g i).le_opNorm _).trans (mul_le_of_le_one_left (norm_nonneg _) (hg i))) (h j)

/-- Finite mixtures, with a possibly different component set for each prefix.
Strict dominance in the mean absolute amplitudes suffices. -/
theorem mean_bound (L : I → V →ₗ[ℂ] W) (v : ∀ j, T j → V) (w : ∀ j, T j → ℝ)
    (hw : ∀ j t, 0 ≤ w j t)
    (h : ∀ j, ∑ t, w j t * (∑ i ∈ Finset.univ.erase j, ‖L i (v j t)‖) <
      ∑ t, w j t * ‖L j (v j t)‖) :
    (∃ u : ∀ j, T j, ∀ j, 0 < w j (u j) ∧
      ∑ i ∈ Finset.univ.erase j, ‖L i (v j (u j))‖ < ‖L j (v j (u j))‖) ∧
      Fintype.card I ≤ finrank ℂ V := by
  choose u hu he using fun j => positive_witness (w j)
    (fun t => ∑ i ∈ Finset.univ.erase j, ‖L i (v j t)‖)
    (fun t => ‖L j (v j t)‖) (hw j) (h j)
  exact ⟨⟨u, fun j => ⟨hu j, he j⟩⟩, detector_bound L (fun j => v j (u j)) he⟩

/-- The square-root probability matrix need not have low rank. Select one
support component per prefix first, then scalarize the query outputs. -/
theorem square_bound (L : I → V →ₗ[ℂ] W) (v : ∀ j, T j → V) (w : ∀ j, T j → ℝ)
    (hw : ∀ j t, 0 ≤ w j t)
    (h : ∀ j, ∑ i ∈ Finset.univ.erase j, Real.sqrt (∑ t, w j t * ‖L i (v j t)‖ ^ 2) <
      Real.sqrt (∑ t, w j t * ‖L j (v j t)‖ ^ 2)) :
    (∃ u : ∀ j, T j, ∀ j, 0 < w j (u j) ∧
      ∑ i ∈ Finset.univ.erase j, ‖L i (v j (u j))‖ < ‖L j (v j (u j))‖) ∧
      Fintype.card I ≤ finrank ℂ V := by
  choose u hu he using fun j => rms_witness (w j) (fun i t => ‖L i (v j t)‖)
    j (hw j) (fun _ => norm_nonneg _) (h j)
  exact ⟨⟨u, fun j => ⟨hu j, he j⟩⟩, detector_bound L (fun j => v j (u j)) he⟩


/-- It is enough to have one common nonnegative rescaling of the detector
rows. This permits asymmetric leakage across different prefixes. -/
theorem scaled_square_bound (L : I → V →ₗ[ℂ] W) (v : ∀ j, T j → V) (w : ∀ j, T j → ℝ)
    (hw : ∀ j t, 0 ≤ w j t) (c : I → ℝ) (hc : ∀ i, 0 ≤ c i)
    (h : ∀ j, ∑ i ∈ Finset.univ.erase j, c i * Real.sqrt (∑ t, w j t * ‖L i (v j t)‖ ^ 2) <
      c j * Real.sqrt (∑ t, w j t * ‖L j (v j t)‖ ^ 2)) :
    Fintype.card I ≤ finrank ℂ V := by
  let D : I → V →ₗ[ℂ] W := fun i => (c i : ℂ) • L i
  have e (i j : I) : Real.sqrt (∑ t, w j t * ‖D i (v j t)‖ ^ 2) =
      c i * Real.sqrt (∑ t, w j t * ‖L i (v j t)‖ ^ 2) := by
    have a (x : V) : ‖D i x‖ = c i * ‖L i x‖ := by
      change ‖(c i : ℂ) • L i x‖ = _
      rw [norm_smul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hc i)]
    have b (t : T j) : w j t * ‖D i (v j t)‖ ^ 2 =
        c i ^ 2 * (w j t * ‖L i (v j t)‖ ^ 2) := by
      rw [a, mul_pow, mul_left_comm]
    simp only [b, ← Finset.mul_sum, Real.sqrt_mul (sq_nonneg (c i)), Real.sqrt_sq (hc i)]
  exact (square_bound D v w hw (fun j => by simp only [e]; exact h j)).2

end Mixtures

#print axioms full_rank
#print axioms rank_bound
#print axioms prefix_bound
#print axioms positive_witness
#print axioms weighted_cauchy
#print axioms rms_witness
#print axioms detector_bound
#print axioms mean_bound
#print axioms square_bound
#print axioms scaled_square_bound

end PrefixRank
end
