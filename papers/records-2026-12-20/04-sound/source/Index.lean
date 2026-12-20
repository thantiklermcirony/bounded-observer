import Mathlib

/-!
# Extreme lags and signed slopes

For a scalar finite Laurent sequence the extreme nonzero lag, if any,
contains one product. The input to this file is the autocorrelation law.
Its derivation from a unitary matrix symbol is a separate step.
-/

namespace LaurentIndex

noncomputable def corr (c : ℤ → ℂ) (k : ℤ) : ℂ :=
  ∑ᶠ i : ℤ, star (c i) * c (i + k)

/-- The two extreme coefficients are the only pair spanning this lag. -/
theorem extreme_lag {c : ℤ → ℂ} {a b : ℤ}
    (lo : IsLeast (Function.support c) a) (hi : IsGreatest (Function.support c) b) :
    corr c (b - a) = star (c a) * c b := by
  unfold corr
  rw [finsum_eq_single _ a]
  · rw [show a + (b - a) = b by omega]
  intro i hne
  by_cases hz : c i = 0
  · simp [hz]
  have hlow : a ≤ i := lo.2 hz
  have hout : c (i + (b - a)) = 0 := by
    by_contra hn
    have hupp : i + (b - a) ≤ b := hi.2 hn
    omega
  rw [hout, mul_zero]

/-- Nonzero finite Laurent sequences with zero off-origin autocorrelation
have exactly one nonzero coefficient, including for negative exponents. -/
theorem singleton_support {c : ℤ → ℂ} (finite : (Function.support c).Finite)
    (nonzero : c ≠ 0) (off : ∀ k : ℤ, k ≠ 0 → corr c k = 0) :
    ∃ m : ℤ, Function.support c = {m} := by
  have ne : (Function.support c).Nonempty := Function.support_nonempty_iff.mpr nonzero
  obtain ⟨a, lo⟩ := finite.isCompact.exists_isLeast ne
  obtain ⟨b, hi⟩ := finite.isCompact.exists_isGreatest ne
  have hab : b = a := by
    by_contra h
    have hz := off (b-a) (sub_ne_zero.mpr h)
    rw [extreme_lag lo hi] at hz
    exact (mul_ne_zero (star_ne_zero.mpr lo.1) hi.1) hz
  refine ⟨a, Set.ext fun i => ?_⟩
  rw [Set.mem_singleton_iff]
  constructor
  · intro h
    have ha := lo.2 h
    have hb := hi.2 h
    omega
  · rintro rfl
    exact lo.1

/-- Unit zero-lag weight also fixes the norm of the one coefficient. -/
theorem unit_monomial {c : ℤ → ℂ} (finite : (Function.support c).Finite)
    (unit : corr c 0 = 1) (off : ∀ k : ℤ, k ≠ 0 → corr c k = 0) :
    ∃ m : ℤ, ∃ z : ℂ, star z * z = 1 ∧ ∀ i : ℤ, c i = if i = m then z else 0 := by
  have nz : c ≠ 0 := by
    intro h
    simp [corr, h] at unit
  obtain ⟨m, hm⟩ := singleton_support finite nz off
  have away (i : ℤ) (hi : i ≠ m) : c i = 0 := by
    by_contra h
    have hmem : i ∈ Function.support c := h
    rw [hm, Set.mem_singleton_iff] at hmem
    exact hi hmem
  refine ⟨m, c m, ?_, ?_⟩
  · unfold corr at unit
    rw [finsum_eq_single _ m] at unit
    · simpa using unit
    · intro i hi
      simp [away i hi]
  · intro i
    split
    · rename_i h
      rw [h]
    · exact away i ‹i ≠ m›

/-- The sum lies strictly between -1 and 1. Neither slope may be zero. -/
theorem signed_cancellation {v w : ℝ} {m : ℤ} (opposite : v * w < 0)
    (hv : |v| ≤ 1) (hw : |w| ≤ 1) (index : v + w = (m : ℝ)) :
    m = 0 ∧ v + w = 0 ∧ |v| = |w| := by
  obtain ⟨lv,uv⟩ := abs_le.mp hv
  obtain ⟨lw,uw⟩ := abs_le.mp hw
  have ht : (-1 : ℝ) < (m : ℝ) ∧ (m : ℝ) < 1 := by
    rcases mul_neg_iff.mp opposite with ⟨h,k⟩ | ⟨h,k⟩ <;> constructor <;> linarith
  have hm : (-1 : ℤ) < m ∧ m < 1 := by exact_mod_cast ht
  have h0 : m = 0 := by omega
  rw [h0, Int.cast_zero] at index
  refine ⟨h0,index,?_⟩
  rw [show v = -w by linarith, abs_neg]

#print axioms extreme_lag
#print axioms singleton_support
#print axioms unit_monomial
#print axioms signed_cancellation
end LaurentIndex
