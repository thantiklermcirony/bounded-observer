import AtlasLaw

noncomputable section
open scoped InnerProductSpace

namespace CyclicReads

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {ι : Type*} {h R : ℕ} {V : ℕ → ι → E}

/-- Index i labels an orthonormal frame for one preparation support.
    The turn record is checked only at phase zero. -/
structure Dial (V : ℕ → ι → E) (h R : ℕ) : Prop where
  period_pos : 0 < h
  turns_pos : 0 < R
  start : Orthonormal ℂ (V 0)
  shift : ∀ t u k i j, ⟪V (t + k) i, V (u + k) j⟫_ℂ = ⟪V t i, V u j⟫_ℂ
  phase : ∀ t u, t % h ≠ u % h → ∀ i j, ⟪V t i, V u j⟫_ℂ = 0
  record : ∀ a b : Fin R, a ≠ b → ∀ i j, ⟪V (h * a.val) i, V (h * b.val) j⟫_ℂ = 0

/-- A fixed linear isometry gives shift invariance of all overlaps. -/
theorem fromStep (U : E →ₗᵢ[ℂ] E) (step : ∀ t i, V (t + 1) i = U (V t i))
    (ph : 0 < h) (pr : 0 < R) (s : Orthonormal ℂ (V 0))
    (d : ∀ t u, t % h ≠ u % h → ∀ i j, ⟪V t i, V u j⟫_ℂ = 0)
    (r : ∀ a b : Fin R, a ≠ b → ∀ i j, ⟪V (h * a.val) i, V (h * b.val) j⟫_ℂ = 0) :
    Dial V h R := by
  refine ⟨ph, pr, s, ?_, d, r⟩
  intro t u k i j
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Nat.add_succ, Nat.add_succ, step, step, U.inner_map_map, ih]

/-- Distinct phases separate directly. At equal phases the turn-zero test
    propagates by the same shift on both vectors. -/
theorem reads (a : Dial V h R) :
    Orthonormal ℂ (fun z : Fin h × Fin R × ι => V (h * z.2.1.val + z.1.val) z.2.2) := by
  classical
  apply orthonormal_iff_ite.mpr
  rintro ⟨s, m, i⟩ ⟨t, n, j⟩
  simp only [Prod.mk.injEq]
  by_cases st : s = t
  · subst t
    rw [a.shift]
    by_cases mn : m = n
    · subst n
      have q := a.shift 0 0 (h * m.val) i j
      simp only [zero_add] at q
      rw [q, orthonormal_iff_ite.mp a.start i j]
      simp
    · rw [a.record m n mn i j]
      simp [mn]
  · have diff : (h * m.val + s.val) % h ≠ (h * n.val + t.val) % h := by
      rw [Nat.mul_add_mod, Nat.mul_add_mod, Nat.mod_eq_of_lt s.isLt, Nat.mod_eq_of_lt t.isLt]
      exact fun e => st (Fin.ext e)
    rw [a.phase _ _ diff i j]
    simp [st]

/-- Every direction in the initial support takes one slot per step. -/
theorem capacity [Fintype ι] [FiniteDimensional ℂ E] (a : Dial V h R) :
    h * R * Fintype.card ι ≤ Module.finrank ℂ E := by
  simpa only [Fintype.card_prod, Fintype.card_fin, Nat.mul_assoc] using
    (reads a).linearIndependent.fintype_card_le_finrank

/-- Probability captured by the preparation support at time t on input x. -/
def mass [Fintype ι] (V : ℕ → ι → E) (t : ℕ) (x : E) : ℝ :=
  ∑ i, ‖⟪V t i, x⟫_ℂ‖ ^ 2

theorem bessel [Fintype ι] (a : Dial V h R) (x : E) :
    (∑ z : Fin h × Fin R, mass V (h * z.2.val + z.1.val) x) ≤ ‖x‖ ^ 2 := by
  simpa only [Fintype.sum_prod_type, mass] using
    (reads a).sum_inner_products_le (s := Finset.univ) x

/-- Stationarity of the mean occupation suffices. The component vectors may
    be energy eigenvectors or any normalized reference ensemble. -/
theorem packing [Fintype ι] {κ : Type*} [Fintype κ] (a : Dial V h R)
    (b : κ → E) (p : κ → ℝ) (hb : ∀ j, ‖b j‖ = 1) (hp : ∀ j, 0 ≤ p j)
    (hs : ∑ j, p j = 1)
    (steady : ∀ t, (∑ j, p j * mass V t (b j)) = ∑ j, p j * mass V 0 (b j)) :
    (h : ℝ) * (R : ℝ) * (∑ j, p j * mass V 0 (b j)) ≤ 1 := by
  calc
    _ = ∑ _z : Fin h × Fin R, ∑ j, p j * mass V 0 (b j) := by
      simp
    _ = ∑ z : Fin h × Fin R, ∑ j, p j * mass V (h * z.2.val + z.1.val) (b j) := by
      exact Finset.sum_congr rfl fun z _ => (steady _).symm
    _ = ∑ j, p j * (∑ z : Fin h × Fin R, mass V (h * z.2.val + z.1.val) (b j)) := by
      rw [Finset.sum_comm]
      simp only [Finset.mul_sum]
    _ ≤ ∑ j, p j := by
      refine Finset.sum_le_sum fun j _ => ?_
      have bound := bessel a (b j)
      rw [hb, one_pow] at bound
      exact mul_le_of_le_one_right (hp j) bound
    _ = 1 := hs

end CyclicReads

#print axioms CyclicReads.fromStep
#print axioms CyclicReads.reads
#print axioms CyclicReads.capacity
#print axioms CyclicReads.bessel
#print axioms CyclicReads.packing

