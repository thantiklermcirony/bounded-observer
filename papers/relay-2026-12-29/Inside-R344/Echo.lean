import Mathlib.NumberTheory.NumberField.House
import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic
import Mathlib.RingTheory.RootsOfUnity.Complex
import Mathlib.Tactic.LinearCombination

/-!
R344. Removing exact simultaneous resonances.

If z and u have finite multiplicative order, every algebraic conjugate
of the gap 2 - z - z⁻¹ has norm at most four. The gap 2 - u - u⁻¹ is
an algebraic integer. If nonzero, at least one of its conjugates has
norm at least one. Thus an integer ratio greater than four is possible
only when both gaps vanish. This is an exact statement, with no
lower bound on the distance to a nearby resonance.
-/

namespace Echo344

open scoped NumberField

variable {m n c : ℕ}

/-- A unit complex number has gap of norm at most four. -/
theorem gap_bound (z : ℂ) (hz : ‖z‖ = 1) : ‖2 - z - z⁻¹‖ ≤ 4 := by
  calc
    _ ≤ ‖2 - z‖ + ‖z⁻¹‖ := norm_sub_le _ _
    _ ≤ ‖(2 : ℂ)‖ + ‖z‖ + ‖z⁻¹‖ := add_le_add_left (norm_sub_le _ _) _
    _ = 4 := by rw [norm_inv, hz, Complex.norm_ofNat]; norm_num

/-- The gap of a root of unity is integral over the integers. -/
theorem integral_gap {K : Type*} [Field K] (u : K) (hm : 0 < m) (hu : u ^ m = 1) :
    IsIntegral ℤ (2 - u - u⁻¹) := by
  have h2 : IsIntegral ℤ (2 : K) := by simpa using (isIntegral_natCast (R := ℤ) (B := K) 2)
  have hi : IsIntegral ℤ u := IsIntegral.of_pow hm (by rw [hu]; exact isIntegral_one)
  have hj : IsIntegral ℤ u⁻¹ := IsIntegral.of_pow hm (by
    rw [inv_pow, hu, inv_one]
    exact isIntegral_one)
  exact (h2.sub hi).sub hj

/-- The gap vanishes only at 1. -/
theorem gap_zero {K : Type*} [Field K] [CharZero K] (z : K)
    (hz : 2 - z - z⁻¹ = 0) : z = 1 := by
  have hne : z ≠ 0 := by
    intro h
    rw [h, inv_zero, sub_zero, sub_zero] at hz
    exact two_ne_zero hz
  have hsq : (z - 1) ^ 2 = 0 := by
    linear_combination -z * hz - (mul_inv_cancel₀ hne)
  exact sub_eq_zero.mp (eq_zero_of_pow_eq_zero hsq)

/-- An integer ratio greater than four forces both roots to be trivial
in every number field. The two periods need not be the same. -/
theorem number_field {K : Type*} [Field K] [NumberField K] (z u : K)
    (hn : 0 < n) (hm : 0 < m) (hz : z ^ n = 1) (hu : u ^ m = 1)
    (hc : 4 < c) (he : (c : K) * (2 - u - u⁻¹) = 2 - z - z⁻¹) :
    z = 1 ∧ u = 1 := by
  have hzero : 2 - u - u⁻¹ = 0 := by
    by_contra hne
    have hs : ∃ σ : K →+* ℂ, 1 ≤ ‖σ (2 - u - u⁻¹)‖ := by
      apply NumberField.exists_conjugate_one_le_norm
        (K := K) (α := ⟨2 - u - u⁻¹, integral_gap u hm hu⟩)
      intro h
      exact hne (congrArg (fun t : 𝓞 K => (t : K)) h)
    obtain ⟨σ, hσ⟩ := hs
    have hzσ : σ z ^ n = 1 := by rw [← map_pow, hz, map_one]
    have hbound := gap_bound (σ z) (Complex.norm_eq_one_of_pow_eq_one hzσ hn.ne')
    have heσ := congrArg σ he
    rw [map_mul, map_natCast, map_sub σ (2 - z), map_sub σ 2, map_ofNat, map_inv₀] at heσ
    have hcle : (c : ℝ) ≤ 4 := by
      calc
        (c : ℝ) ≤ c * ‖σ (2 - u - u⁻¹)‖ := le_mul_of_one_le_right (by positivity) hσ
        _ = ‖(c : ℂ) * σ (2 - u - u⁻¹)‖ := by rw [norm_mul, Complex.norm_natCast]
        _ ≤ 4 := by rw [heσ]; exact hbound
    exact (not_lt_of_ge hcle) (by exact_mod_cast hc)
  exact ⟨gap_zero z (by rw [← he, hzero, mul_zero]), gap_zero u hzero⟩

/-- The complex statement, with the number field constructed from the two roots. -/
theorem resonance (z u : ℂ)
    (hn : 0 < n) (hm : 0 < m) (hz : z ^ n = 1) (hu : u ^ m = 1)
    (hc : 4 < c) (he : (c : ℂ) * (2 - u - u⁻¹) = 2 - z - z⁻¹) :
    z = 1 ∧ u = 1 := by
  have hzi : IsIntegral ℚ z := IsIntegral.of_pow hn (by rw [hz]; exact isIntegral_one)
  have hui : IsIntegral ℚ u := IsIntegral.of_pow hm (by rw [hu]; exact isIntegral_one)
  let K := IntermediateField.adjoin ℚ ({z, u} : Set ℂ)
  let _ : FiniteDimensional ℚ K := IntermediateField.finiteDimensional_adjoin_pair hzi hui
  let _ : NumberField K := NumberField.mk
  let x : K := ⟨z, IntermediateField.subset_adjoin ℚ {z, u} (by simp)⟩
  let y : K := ⟨u, IntermediateField.subset_adjoin ℚ {z, u} (by simp)⟩
  have hx : x ^ n = 1 := by
    apply K.val.injective
    rw [map_pow, map_one]
    exact hz
  have hy : y ^ m = 1 := by
    apply K.val.injective
    rw [map_pow, map_one]
    exact hu
  have hxy : (c : K) * (2 - y - y⁻¹) = 2 - x - x⁻¹ := by
    apply K.val.injective
    simp only [map_mul, map_natCast, map_sub, map_ofNat, map_inv₀]
    exact he
  obtain ⟨hx1, hy1⟩ := number_field x y hn hm hx hy hc hxy
  exact ⟨(congrArg K.val hx1).trans (map_one _), (congrArg K.val hy1).trans (map_one _)⟩

/-- The ratio eight used in the two-angle test. -/
theorem echo (z u : ℂ)
    (hn : 0 < n) (hm : 0 < m) (hz : z ^ n = 1) (hu : u ^ m = 1)
    (he : 8 * (2 - u - u⁻¹) = 2 - z - z⁻¹) :
    z = 1 ∧ u = 1 := by
  exact resonance z u hn hm hz hu (c := 8) (by norm_num) (by simpa using he)

/-- The strict bound is sharp. At ratio four take z = -1 and the
negative of a primitive cube root for u. -/
theorem four_fails : ∃ z u : ℂ, z ^ 2 = 1 ∧ u ^ 6 = 1 ∧ z ≠ 1 ∧
    4 * (2 - u - u⁻¹) = 2 - z - z⁻¹ := by
  obtain ⟨w, hw⟩ : ∃ w : ℂ, IsPrimitiveRoot w 3 :=
    ⟨_, Complex.isPrimitiveRoot_exp 3 (by norm_num)⟩
  have hp : w ^ 3 = 1 := hw.pow_eq_one
  have hne : w ≠ 0 := by
    intro h
    rw [h] at hp
    norm_num at hp
  have hi : w⁻¹ = w ^ 2 := by
    calc
      w⁻¹ = w⁻¹ * w ^ 3 := by rw [hp, mul_one]
      _ = w ^ 2 := by rw [pow_succ', ← mul_assoc, inv_mul_cancel₀ hne, one_mul]
  have hs := hw.geom_sum_eq_zero (by norm_num)
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, pow_zero, pow_one] at hs
  refine ⟨-1, -w, by norm_num, ?_, by norm_num, ?_⟩
  · rw [show 6 = 3 * 2 by rfl, pow_mul]
    norm_num [neg_pow, hp]
  · rw [inv_neg, hi, inv_neg, inv_one]
    linear_combination 4 * hs

#print axioms gap_bound
#print axioms integral_gap
#print axioms gap_zero
#print axioms number_field
#print axioms resonance
#print axioms echo
#print axioms four_fails

end Echo344
