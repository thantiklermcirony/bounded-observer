import CyclicReads

noncomputable section
open scoped InnerProductSpace

namespace PhaseRead

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {ι κ : Type*} [Fintype κ] {h R : ℕ} {V : ℕ → ι → E}

/-- Before the last recorded turn ends, every positive lag separates
    the initial support from the translated support. -/
theorem vanishes (a : CyclicReads.Dial V h R) (i j : ι) (m : ℕ)
    (lo : 0 < m) (hi : m < h * R) : ⟪V 0 i, V m j⟫_ℂ = 0 := by
  by_cases same : m % h = 0
  · have bound : m / h < R := (Nat.div_lt_iff_lt_mul a.period_pos).mpr
      (by simpa only [Nat.mul_comm R h] using hi)
    have index : h * (m / h) = m := by
      simpa only [same, zero_add] using Nat.mod_add_div m h
    have diff : (⟨0, a.turns_pos⟩ : Fin R) ≠ ⟨m / h, bound⟩ := by
      intro eq
      have eq' : 0 = m / h := congrArg Fin.val eq
      rw [← eq', mul_zero] at index
      exact (Nat.ne_of_gt lo) index.symm
    simpa only [mul_zero, index] using a.record _ _ diff i j
  · exact a.phase 0 m (by rw [Nat.zero_mod]; exact Ne.symm same) i j

/-- The same support separation annihilates both circular moments.
    The choice of the reference energy c is free. -/
theorem moment (a : CyclicReads.Dial V h R)
    (w : ι → κ → ℝ) (H : κ → ℝ) (t : ℝ)
    (spec : ∀ (i : ι) (m : ℕ), ⟪V 0 i, V m i⟫_ℂ =
      ∑ j, (w i j : ℂ) * Complex.exp (-Complex.I * (m : ℂ) * (t : ℂ) * (H j : ℂ)))
    (i : ι) (c : ℝ) (m : ℕ) (lo : 0 < m) (hi : m < h * R) :
    (∑ j, w i j * Real.cos ((m : ℝ) * t * (H j - c))) = 0 ∧
    (∑ j, w i j * Real.sin ((m : ℝ) * t * (H j - c))) = 0 := by
  have shifted :
      (∑ j, (w i j : ℂ) *
        Complex.exp (((-((m : ℝ) * t * (H j - c)) : ℝ) : ℂ) * Complex.I)) = 0 := by
    calc
      _ = ⟪V 0 i, V m i⟫_ℂ *
          Complex.exp (Complex.I * (m : ℂ) * (t : ℂ) * (c : ℂ)) := by
        rw [spec, Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [mul_assoc (w i j : ℂ), ← Complex.exp_add]
        push_cast
        ring_nf
      _ = 0 := by rw [vanishes a i i m lo hi, zero_mul]
  constructor
  · simpa only [Complex.re_sum, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
      zero_mul, sub_zero, Complex.exp_ofReal_mul_I_re, Real.cos_neg, Complex.zero_re]
      using congrArg Complex.re shifted
  · simpa only [Complex.im_sum, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
      zero_mul, add_zero, Complex.exp_ofReal_mul_I_im, Real.sin_neg, mul_neg,
      Finset.sum_neg_distrib, Complex.zero_im, neg_eq_zero] using congrArg Complex.im shifted

end PhaseRead

#print axioms PhaseRead.vanishes
#print axioms PhaseRead.moment
