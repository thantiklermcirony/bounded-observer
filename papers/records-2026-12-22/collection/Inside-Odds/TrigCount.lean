import AtlasLaw

noncomputable section
namespace TrigCount

open Real Polynomial

/-- Real trigonometric polynomial with frequencies less than K. -/
def wave (K : ℕ) (a : ℝ) (C S : ℕ → ℝ) (x : ℝ) : ℝ :=
  a + ∑ m ∈ Finset.Ico 1 K, (C m * Real.cos (m*x) + S m * Real.sin (m*x))

def phase (x : ℝ) : ℂ := Complex.exp (x * Complex.I)

/-- Clearing the negative powers by multiplying by twice z^(K-1). -/
def poly (K : ℕ) (a : ℝ) (C S : ℕ → ℝ) : ℂ[X] :=
  Polynomial.C (2*(a:ℂ)) * X^(K-1) +
  ∑ m ∈ Finset.Ico 1 K,
    (Polynomial.C ((C m:ℂ) - S m * Complex.I) * X^(K-1+m) +
     Polynomial.C ((C m:ℂ) + S m * Complex.I) * X^(K-1-m))

variable {K : ℕ} {a : ℝ} {C S : ℕ → ℝ} {u v : ℝ}

theorem degree (K : ℕ) (a : ℝ) (C S : ℕ → ℝ) :
    (poly K a C S).natDegree ≤ 2*K-2 := by
  unfold poly
  refine le_trans (natDegree_add_le _ _) (max_le ?_ ?_)
  · exact le_trans (natDegree_C_mul_X_pow_le _ _) (by omega)
  · apply natDegree_sum_le_of_forall_le
    intro i hi
    obtain ⟨_,_⟩ := Finset.mem_Ico.mp hi
    refine le_trans (natDegree_add_le _ _) (max_le ?_ ?_)
    · exact le_trans (natDegree_C_mul_X_pow_le _ _) (by omega)
    · exact le_trans (natDegree_C_mul_X_pow_le _ _) (by omega)

theorem centralCoeff (K : ℕ) (a : ℝ) (C S : ℕ → ℝ) :
    (poly K a C S).coeff (K-1) = 2*(a:ℂ) := by
  rw [poly, coeff_add, coeff_C_mul_X_pow, ite_eq_left rfl, finsetSum_coeff,
    Finset.sum_eq_zero, add_zero]
  intro i hi
  obtain ⟨_,_⟩ := Finset.mem_Ico.mp hi
  rw [coeff_add, coeff_C_mul_X_pow, coeff_C_mul_X_pow, ite_eq_right (by omega),
    ite_eq_right (by omega), add_zero]

theorem upperCoeff {m : ℕ} (hm : m ∈ Finset.Ico 1 K) :
    (poly K a C S).coeff (K-1+m) = (C m:ℂ) - S m * Complex.I := by
  obtain ⟨_,_⟩ := Finset.mem_Ico.mp hm
  rw [poly, coeff_add, coeff_C_mul_X_pow, ite_eq_right (by omega), zero_add, finsetSum_coeff,
    Finset.sum_eq_single_of_mem m hm]
  · rw [coeff_add, coeff_C_mul_X_pow, coeff_C_mul_X_pow, ite_eq_left rfl,
      ite_eq_right (by omega), add_zero]
  · intro i _ h
    rw [coeff_add, coeff_C_mul_X_pow, coeff_C_mul_X_pow, ite_eq_right (by omega),
      ite_eq_right (by omega), add_zero]

theorem nonzero (h : a ≠ 0 ∨ ∃ m ∈ Finset.Ico 1 K, C m ≠ 0 ∨ S m ≠ 0) :
    poly K a C S ≠ 0 := by
  intro he
  rcases h with h | ⟨m, hm, h⟩
  · have z := centralCoeff K a C S
    rw [he] at z
    simp [h] at z
  · have z := upperCoeff (a := a) (C := C) (S := S) hm
    rw [he] at z
    have r := congrArg Complex.re z
    have i := congrArg Complex.im z
    simp at r i
    exact h.elim (fun h => h r.symm) (fun h => h (by linarith))

theorem injective (width : v-u ≤ 2*π) : Set.InjOn phase (Set.Ioo u v) := by
  rintro x ⟨hx, hx'⟩ y ⟨hy, hy'⟩ e
  exact Circle.exp_injOn_Ico width ⟨hx.le, hx'⟩ ⟨hy.le, hy'⟩ (Subtype.ext e)

theorem harmonic {m n : ℕ} (hm : m ≤ n) (c s x : ℝ) :
    ((c:ℂ) - s * Complex.I) * phase x ^ (n+m) +
      ((c:ℂ) + s * Complex.I) * phase x ^ (n-m) =
      2 * phase x ^ n * (↑(c * Real.cos (m*x) + s * Real.sin (m*x)) : ℂ) := by
  have p : phase x ^ m = Complex.exp (((m:ℂ)*x)*Complex.I) := by
    rw [mul_assoc, Complex.exp_natCast_mul]
    rfl
  have q : (phase x ^ m)⁻¹ = Complex.exp ((-((m:ℂ)*x))*Complex.I) := by
    rw [p, neg_mul, Complex.exp_neg]
  rw [pow_add, pow_sub₀ (phase x) (Complex.exp_ne_zero _) hm, q, p, Complex.exp_mul_I,
    Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg]
  push_cast
  have ii : Complex.I ^ 2 = -1 := by simp [pow_two]
  ring_nf
  rw [ii]
  ring

theorem evaluate (K : ℕ) (a : ℝ) (C S : ℕ → ℝ) (x : ℝ) :
    (poly K a C S).eval (phase x) = 2 * phase x ^ (K-1) * (wave K a C S x:ℂ) := by
  rw [poly, wave, eval_add, eval_mul, eval_C, eval_pow, eval_X, eval_finsetSum,
    Complex.ofReal_add, Complex.ofReal_sum, mul_add, Finset.mul_sum]
  congr 1
  · ring
  · refine Finset.sum_congr rfl fun m hm => ?_
    obtain ⟨_,_⟩ := Finset.mem_Ico.mp hm
    simp only [eval_add, eval_mul, eval_C, eval_pow, eval_X]
    exact harmonic (by omega) (C m) (S m) x

/-- An open interval of at most one revolution contains at most 2K-2 distinct
    zeros unless all the coefficients used by the polynomial vanish. -/
theorem count (T : Finset ℝ) (width : v-u ≤ 2*π)
    (inside : ∀ x ∈ T, x ∈ Set.Ioo u v)
    (zeros : ∀ x ∈ T, wave K a C S x = 0)
    (active : a ≠ 0 ∨ ∃ m ∈ Finset.Ico 1 K, C m ≠ 0 ∨ S m ≠ 0) :
    T.card ≤ 2*K-2 := by
  classical
  calc
    _ ≤ (poly K a C S).roots.toFinset.card := by
      apply Finset.card_le_card_of_injOn phase _ ((injective width).mono (fun x hx => inside x hx))
      intro x hx
      rw [Finset.mem_coe, Multiset.mem_toFinset, mem_roots (nonzero active)]
      change (poly K a C S).eval (phase x) = 0
      rw [evaluate, zeros x hx, Complex.ofReal_zero, mul_zero]
    _ ≤ (poly K a C S).roots.card := Multiset.toFinset_card_le _
    _ ≤ (poly K a C S).natDegree := card_roots' _
    _ ≤ _ := degree K a C S

theorem constantBound (T : Finset ℝ) (width : v-u ≤ 2*π)
    (inside : ∀ x ∈ T, x ∈ Set.Ioo u v)
    (zeros : ∀ x ∈ T, wave K a C S x = 0) (ha : a ≠ 0) :
    T.card ≤ 2*K-2 :=
  count T width inside zeros (Or.inl ha)

theorem unique (T : Finset ℝ) (width : v-u ≤ 2*π)
    (inside : ∀ x ∈ T, x ∈ Set.Ioo u v)
    (zeros : ∀ x ∈ T, wave K a C S x = 0) (many : 2*K-2 < T.card) :
    a = 0 ∧ ∀ m ∈ Finset.Ico 1 K, C m = 0 ∧ S m = 0 := by
  by_contra! active
  have h : a ≠ 0 ∨ ∃ m ∈ Finset.Ico 1 K, C m ≠ 0 ∨ S m ≠ 0 := by
    by_cases b : a = 0
    · obtain ⟨m, hm, h⟩ := active b
      exact Or.inr ⟨m, hm, or_iff_not_imp_left.mpr (by simpa using h)⟩
    · exact Or.inl b
  exact many.not_ge (count T width inside zeros h)

end TrigCount

#print axioms TrigCount.degree
#print axioms TrigCount.centralCoeff
#print axioms TrigCount.upperCoeff
#print axioms TrigCount.nonzero
#print axioms TrigCount.injective
#print axioms TrigCount.harmonic
#print axioms TrigCount.evaluate
#print axioms TrigCount.count
#print axioms TrigCount.constantBound
#print axioms TrigCount.unique

