import Mathlib

/-!
# The area rule with echoes: the algebra of the correction

Integrated 21 December 2026 from the parallel area correction draft. It goes with the correction entry for `AREA_WITH_ECHOES.md`.

Premise L of that note says that the weight of a web is a product of factors, one for each small loop or echo. A weight is the square of an amplitude. The proofs of the two theorems of the note factor the amplitude. This file checks the algebra of that hole, and of the mended premise, called L* here: the amplitude itself, with its signs, is a product of local factors.

What is shown:

* A weight does not see a sign. So L says nothing of signs.
* Two tables of two by two have the same weights. The one is a product, and its two Schmidt weights are 1 and 0. The other is no product, and its two Schmidt weights are one half each: one whole bit.
* For every `n` there is a table on bit strings of length `n` whose weights are all alike. Its rank is `2 ^ n`, and its `2 ^ n` Schmidt weights are all alike: `n` bits. Its amplitude is a product of `n` factors that lie across the edge. Its weight is a product of `n` constants.
* A table that is a product has no minors. Where one entry is not nothing, a table is a product exactly if its rectangles through that entry close. Without such an entry this fails.
* Under L*, with a record `x` on the one side that the factor across the edge reads: rows with one record are alike up to a factor, and the rank is at most the number of values of the record. For `s` pieces of `N` values each it is at most `N ^ s`.

What is not shown. The tables here are bare tables, with a row for each state of the one side and a column for each state of the other. No web, no link and no loop is modelled, so which factor belongs to which loop is said in words only. Nothing here speaks of the entropy of a table. That the Schmidt weights of a table `M` are the eigenvalues of `M * Mᵀ` is used in the reading here. That the entropy is at most the logarithm of the rank is used by the note. Neither is proved here. The two statements in bits are about lists of weights, not about tables. The tables with signs are real, so signs stand in for phases.
-/

open Matrix

namespace AreaCorrection

/-! ## Weights do not see signs -/

/-- **Weights do not see signs.** Turn the sign of any entries of a real table at will. No square changes. This is the hole in one line: a premise on the squares leaves every sign free. -/
theorem weights_do_not_see_signs {R C : Type*} (M : R → C → ℝ) (s : R → C → ℝ) (hs : ∀ r c, s r c = 1 ∨ s r c = -1) (r : R) (c : C) :
    (s r c * M r c) ^ 2 = (M r c) ^ 2 := by
  rcases hs r c with h | h <;> rw [h] <;> ring

/-! ## A product has no minors -/

/-- **A product has no minors.** If every entry is a factor for its row times a factor for its column, every rectangle closes. -/
theorem a_product_has_no_minors {R C K : Type*} [CommRing K] (A : R → K) (B : C → K) (Ψ : R → C → K) (h : ∀ r c, Ψ r c = A r * B c) (r r' : R) (c c' : C) :
    Ψ r c * Ψ r' c' = Ψ r c' * Ψ r' c := by
  rw [h, h, h, h]
  ring

/-- **With one entry that is not nothing, the rectangles through it decide.** The table is a product exactly if every rectangle with a corner at that entry closes. -/
theorem rectangles_iff_product {R C K : Type*} [Field K] (u : R → C → K) (r0 : R) (c0 : C) (pivot : u r0 c0 ≠ 0) :
    (∀ r c, u r c * u r0 c0 = u r c0 * u r0 c) ↔ ∃ (a : R → K) (b : C → K), ∀ r c, u r c = a r * b c := by
  constructor
  · intro h
    refine ⟨fun r => u r c0, fun c => u r0 c / u r0 c0, fun r c => ?_⟩
    rw [← mul_div_assoc, eq_div_iff pivot]
    exact h r c
  · rintro ⟨a, b, h⟩ r c
    exact a_product_has_no_minors a b u h r r0 c c0

/-- **The anchored rectangles give all rectangles.** If the rectangles through one entry that is not nothing close, every rectangle closes. -/
theorem anchored_rectangles_give_all {R C K : Type*} [Field K] (u : R → C → K) (r0 : R) (c0 : C) (pivot : u r0 c0 ≠ 0) (h : ∀ r c, u r c * u r0 c0 = u r c0 * u r0 c)
    (r r' : R) (c c' : C) : u r c * u r' c' = u r c' * u r' c := by
  obtain ⟨a, b, hab⟩ := (rectangles_iff_product u r0 c0 pivot).mp h
  exact a_product_has_no_minors a b u hab r r' c c'

/-- **The entry must not be nothing.** A table of three by three whose rectangles through the corner entry all close, and which is no product. The corner entry is nothing there. -/
theorem the_pivot_is_needed : ∃ u : Fin 3 → Fin 3 → ℝ, (∀ r c, u r c * u 0 0 = u r 0 * u 0 c) ∧ ¬ ∃ (a : Fin 3 → ℝ) (b : Fin 3 → ℝ), ∀ r c, u r c = a r * b c := by
  refine ⟨fun r c => if r = 0 ∨ c = 0 then 0 else if r = 2 ∧ c = 2 then -1 else 1, fun r c => by simp, ?_⟩
  rintro ⟨a, b, h⟩
  have m := a_product_has_no_minors a b _ h 1 2 1 2
  norm_num at m

/-! ## Two tables with the same weights -/

/-- The table with all four entries one half. -/
noncomputable def evenTable : Matrix (Fin 2) (Fin 2) ℝ := !![1 / 2, 1 / 2; 1 / 2, 1 / 2]

/-- The same table with the sign of one entry turned. -/
noncomputable def turnedTable : Matrix (Fin 2) (Fin 2) ℝ := !![1 / 2, 1 / 2; 1 / 2, -(1 / 2)]

/-- **The same weights, other signs.** The two tables have the same squares, entry by entry. The minor of the even one vanishes. The minor of the turned one does not. The turned one times its transpose is one half of the identity, so its two
Schmidt weights are one half each. The even one times its transpose is no multiple of the identity. -/
theorem same_weights_other_signs :
    (∀ r c, (turnedTable r c) ^ 2 = (evenTable r c) ^ 2)
      ∧ evenTable 0 0 * evenTable 1 1 - evenTable 0 1 * evenTable 1 0 = 0
      ∧ turnedTable 0 0 * turnedTable 1 1 - turnedTable 0 1 * turnedTable 1 0 ≠ 0
      ∧ turnedTable * turnedTableᵀ = (1 / 2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)
      ∧ ¬ ∃ k : ℝ, evenTable * evenTableᵀ = k • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro r c
    fin_cases r <;> fin_cases c <;> norm_num [evenTable, turnedTable]
  · norm_num [evenTable]
  · norm_num [turnedTable]
  · ext r c
    fin_cases r <;> fin_cases c <;> norm_num [turnedTable, Matrix.mul_apply, Fin.sum_univ_two]
  · rintro ⟨k, hk⟩
    have h := congrFun (congrFun hk 0) 1
    norm_num [evenTable, Matrix.mul_apply, Fin.sum_univ_two] at h

/-- **The even table is a product, the turned one is not.** -/
theorem the_turned_table_is_no_product :
    (∃ (a : Fin 2 → ℝ) (b : Fin 2 → ℝ), ∀ r c, evenTable r c = a r * b c) ∧ ¬ ∃ (a : Fin 2 → ℝ) (b : Fin 2 → ℝ), ∀ r c, turnedTable r c = a r * b c := by
  constructor
  · refine ⟨fun _ => 1 / 2, fun _ => 1, fun r c => ?_⟩
    fin_cases r <;> fin_cases c <;> norm_num [evenTable]
  · rintro ⟨a, b, h⟩
    have m := a_product_has_no_minors a b _ h 0 1 0 1
    norm_num [turnedTable] at m

/-- **The even table shares nothing.** The even table times its transpose keeps the vector `(1, 1)` as it is and sends `(1, -1)` to nothing. So its two Schmidt weights are 1 and 0. -/
theorem the_even_table_shares_nothing :
    (evenTable * evenTableᵀ) *ᵥ ![1, 1] = ![1, 1] ∧ (evenTable * evenTableᵀ) *ᵥ ![1, -1] = 0 := by
  constructor
  · ext r
    fin_cases r <;> norm_num [evenTable, Matrix.mul_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  · ext r
    fin_cases r <;> norm_num [evenTable, Matrix.mul_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-- **Two weights of one half are one whole bit.** -/
theorem two_equal_weights_are_one_bit : -∑ _i : Fin 2, (1 / 2 : ℝ) * Real.logb 2 (1 / 2) = 1 := by
  have l : Real.logb 2 (1 / 2 : ℝ) = -1 := by
    rw [one_div, Real.logb_inv, Real.logb_self_eq_one one_lt_two]
  rw [l]
  norm_num

/-! ## Signs can tie `n` links -/

/-- At how many places two bit strings both say yes. -/
def both {n : ℕ} (x y : Fin n → Bool) : ℕ := ∑ i, (x i && y i).toNat

/-- The table of signs on bit strings of length `n`. Every entry is `2 ^ (-n)` up to its sign, and the sign is `(-1) ^ (x . y)`. -/
noncomputable def signTable (n : ℕ) : Matrix (Fin n → Bool) (Fin n → Bool) ℝ :=
  Matrix.of fun x y => (1 / 2 : ℝ) ^ n * (-1) ^ both x y

/-- The sign is a product over the places. -/
theorem the_sign_is_a_product {n : ℕ} (x y : Fin n → Bool) : (-1 : ℝ) ^ both x y = ∏ i, (-1 : ℝ) ^ (x i && y i).toNat :=
  (Finset.prod_pow_eq_pow_sum _ _ _).symm

/-- One place: the signs for two unlike bits cancel, the signs for two like bits add to two. -/
theorem one_place (a c : Bool) : ∑ b : Bool, (-1 : ℝ) ^ (a && b).toNat * (-1 : ℝ) ^ (c && b).toNat = if a = c then 2 else 0 := by
  cases a <;> cases c <;> norm_num [Fintype.sum_bool]

/-- Two rows of signs cancel unless they are one and the same row. -/
theorem rows_of_signs_cancel {n : ℕ} (x z : Fin n → Bool) : ∑ y : Fin n → Bool, (-1 : ℝ) ^ both x y * (-1 : ℝ) ^ both z y = if x = z then 2 ^ n else 0 := by
  calc ∑ y : Fin n → Bool, (-1 : ℝ) ^ both x y * (-1 : ℝ) ^ both z y
      = ∑ y : Fin n → Bool, ∏ i, ((-1 : ℝ) ^ (x i && y i).toNat * (-1 : ℝ) ^ (z i && y i).toNat) := by
        refine Finset.sum_congr rfl fun y _ => ?_
        rw [Finset.prod_mul_distrib, the_sign_is_a_product, the_sign_is_a_product]
    _ = ∏ i, ∑ b : Bool, ((-1 : ℝ) ^ (x i && b).toNat * (-1 : ℝ) ^ (z i && b).toNat) :=
        (Fintype.prod_sum fun i b => (-1 : ℝ) ^ (x i && b).toNat * (-1 : ℝ) ^ (z i && b).toNat).symm
    _ = ∏ i : Fin n, (if x i = z i then (2 : ℝ) else 0) := by simp only [one_place]
    _ = if x = z then 2 ^ n else 0 := by
        split_ifs with h
        · subst h
          simp
        · obtain ⟨i, hi⟩ := Function.ne_iff.mp h
          exact Finset.prod_eq_zero (Finset.mem_univ i) (by simp [hi])

/-- **Signs can tie `n` links.** For every `n` the table of signs times its transpose is `2 ^ (-n)` times the identity. So its `2 ^ n` Schmidt weights are all `2 ^ (-n)`. And every entry has the square `4 ^ (-n)`: the weights are all alike, and
do not show any of it. -/
theorem signs_can_tie_n_links (n : ℕ) :
    signTable n * (signTable n)ᵀ = (1 / 2 : ℝ) ^ n • (1 : Matrix (Fin n → Bool) (Fin n → Bool) ℝ) ∧ ∀ x y, (signTable n x y) ^ 2 = (1 / 4 : ℝ) ^ n := by
  constructor
  · ext x z
    have e : (signTable n * (signTable n)ᵀ) x z = (1 / 2 : ℝ) ^ n * (1 / 2 : ℝ) ^ n * ∑ y : Fin n → Bool, (-1 : ℝ) ^ both x y * (-1 : ℝ) ^ both z y := by
      rw [Matrix.mul_apply, Finset.mul_sum]
      refine Finset.sum_congr rfl fun y _ => ?_
      simp only [signTable, Matrix.transpose_apply, Matrix.of_apply]
      ring
    rw [e, rows_of_signs_cancel, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
    split_ifs with h
    · have t : (1 / 2 : ℝ) ^ n * (2 : ℝ) ^ n = 1 := by
        rw [← mul_pow]
        norm_num
      rw [mul_assoc, t]
    · simp
  · intro x y
    have s : ((-1 : ℝ) ^ both x y) ^ 2 = 1 := by
      rw [← pow_mul, mul_comm, pow_mul]
      norm_num
    have q : ((1 / 2 : ℝ) ^ n) ^ 2 = (1 / 4 : ℝ) ^ n := by
      rw [← pow_mul, mul_comm, pow_mul]
      norm_num
    simp only [signTable, Matrix.of_apply]
    rw [mul_pow, s, q, mul_one]

/-- **The amplitude of the table of signs is a product over the places, and its weight is a product of constants.** Each factor of the amplitude reads one bit on either side, so it lies across the edge. Each factor of the weight is one quarter,
whatever the bits are. So the weights show none of the `n` factors that lie across. -/
theorem the_amplitude_is_n_factors_and_the_weight_is_constant (n : ℕ) (x y : Fin n → Bool) :
    signTable n x y = ∏ i, ((1 / 2 : ℝ) * (-1) ^ (x i && y i).toNat) ∧ (signTable n x y) ^ 2 = ∏ _i : Fin n, (1 / 4 : ℝ) := by
  constructor
  · show (1 / 2 : ℝ) ^ n * (-1) ^ both x y = _
    rw [Finset.prod_mul_distrib, ← the_sign_is_a_product, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  · rw [(signs_can_tie_n_links n).2, Finset.prod_const, Finset.card_univ, Fintype.card_fin]

/-- **The table of signs has the full rank.** Its weights are all alike, so they are a product of constant factors, whatever the loops are. Still its rank is `2 ^ n`. So a premise on the weights alone gives no bound on the rank. -/
theorem signs_reach_the_full_rank (n : ℕ) : (signTable n).rank = 2 ^ n := by
  have h := (signs_can_tie_n_links n).1
  have c : ((1 / 2 : ℝ) ^ n) ≠ 0 := by positivity
  have inv : signTable n * (((1 / 2 : ℝ) ^ n)⁻¹ • (signTable n)ᵀ) = 1 := by
    rw [Matrix.mul_smul, h, smul_smul, inv_mul_cancel₀ c, one_smul]
  rw [Matrix.rank_of_isUnit _ (IsUnit.of_mul_eq_one _ inv)]
  simp

/-- **`2 ^ n` weights that are all alike are `n` bits.** -/
theorem equal_weights_on_n_links_are_n_bits (n : ℕ) : -∑ _x : Fin n → Bool, (1 / 2 : ℝ) ^ n * Real.logb 2 ((1 / 2 : ℝ) ^ n) = n := by
  have l : Real.logb 2 ((1 / 2 : ℝ) ^ n) = -n := by
    rw [Real.logb_pow, one_div, Real.logb_inv, Real.logb_self_eq_one one_lt_two]
    ring
  have t : (2 : ℝ) ^ n * (1 / 2 : ℝ) ^ n = 1 := by
    rw [← mul_pow]
    norm_num
  rw [l, Finset.sum_const, Finset.card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin, nsmul_eq_mul]
  push_cast
  linear_combination (n : ℝ) * t

/-! ## The mended premise: the amplitude is a product -/

/-- **Rows with one record are proportional.** Let the amplitude be a factor for the row, times a factor for the column, times a factor that reads the row only through its record `x`. Then two rows with one and the same record are alike up to
their own factors. -/
theorem rows_with_one_record_are_proportional {R C X K : Type*} [CommRing K] (A : R → K) (B : C → K) (F : X → C → K) (x : R → X) (Ψ : R → C → K)
    (h : ∀ r c, Ψ r c = A r * B c * F (x r) c) {r r' : R} (same : x r = x r') (c : C) : A r' * Ψ r c = A r * Ψ r' c := by
  rw [h, h, same]
  ring

/-- **Each row is a multiple of one of a few.** There is one row for each value of the record, and every row of the table is a multiple of one of these. -/
theorem each_row_is_a_multiple_of_one_of_a_few {R C X K : Type*} [CommRing K] (A : R → K) (B : C → K) (F : X → C → K) (x : R → X) (Ψ : R → C → K)
    (h : ∀ r c, Ψ r c = A r * B c * F (x r) c) : ∃ few : X → C → K, ∀ r, ∃ k : K, ∀ c, Ψ r c = k * few (x r) c :=
  ⟨fun v c => B c * F v c, fun r => ⟨A r, fun c => by rw [h, mul_assoc]⟩⟩

/-- **The rank is at most the number of values of the record.** -/
theorem the_rank_is_at_most_the_records {R C X K : Type*} [Fintype R] [Fintype C] [Fintype X] [Field K] (A : R → K) (B : C → K) (F : X → C → K) (x : R → X) :
    (Matrix.of fun r c => A r * B c * F (x r) c : Matrix R C K).rank ≤ Fintype.card X := by
  classical
  have e : (Matrix.of fun r c => A r * B c * F (x r) c : Matrix R C K)
      = (Matrix.of fun r v => if x r = v then A r else 0 : Matrix R X K) * (Matrix.of fun v c => B c * F v c : Matrix X C K) := by
    ext r c
    simp [Matrix.mul_apply, mul_assoc]
  rw [e]
  exact (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_le_card_width _)

/-- **With `s` pieces of `N` values each the rank is at most `N ^ s`.** This is the count in the proof of Theorem 2 of the note, under the mended premise. -/
theorem the_rank_is_at_most_n_to_the_s {R C K : Type*} [Fintype R] [Fintype C] [Field K] (N s : ℕ) (A : R → K) (B : C → K) (F : (Fin s → Fin N) → C → K) (x : R → Fin s → Fin N) :
    (Matrix.of fun r c => A r * B c * F (x r) c : Matrix R C K).rank ≤ N ^ s := by
  simpa using the_rank_is_at_most_the_records A B F x

end AreaCorrection
