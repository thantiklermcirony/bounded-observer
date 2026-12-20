import Mathlib

/-!
# Selection of a single Laurent monomial

Let F be one nonvanishing coordinate of a vector on an infinite set of
nonzero complex numbers. If F times every signed power of d is Laurent,
then d is a constant times a single integer power on that set.

In the walk application the vector is the wedge of the launch and its first
step, and d is the product of the two selected eigenvalues. Identifying the
two bands is separate from this algebraic lemma.
-/

noncomputable section
namespace LocalSelection
open Polynomial

def LaurentOn (S : Set ℂ) (f : ℂ → ℂ) : Prop :=
  ∃ m : ℕ, ∃ P : ℂ[X], ∀ z ∈ S, z ^ m * f z = P.eval z

variable {A B F : ℂ[X]} {S : Set ℂ} {d : ℂ → ℂ}

/-- A fixed numerator F cannot cancel an arbitrarily large order of pole.
In fact an exponent greater than the degree of F already suffices. -/
theorem pole_bound (hF : F ≠ 0) (hA : A ≠ 0) {n m : ℕ}
    (big : F.natDegree < n) {Q : ℂ[X]}
    (id : X ^ m * F * A ^ n = Q * B ^ n) {z : ℂ} (hz : z ≠ 0) :
    rootMultiplicity z B ≤ rootMultiplicity z A := by
  classical
  have h1 := mul_ne_zero (pow_ne_zero m (X_ne_zero (R := ℂ))) hF
  have h2 := mul_ne_zero h1 (pow_ne_zero n hA)
  have h3 : Q * B ^ n ≠ 0 := id ▸ h2
  have count := congrArg (fun p : ℂ[X] => p.roots.count z) id
  simp only [roots_mul h2, roots_mul h1, roots_mul h3,
    roots_pow, Multiset.count_add, Multiset.count_nsmul, count_roots] at count
  have zero : rootMultiplicity z X = 0 := rootMultiplicity_eq_zero (by
    simpa only [IsRoot, eval_X] using hz)
  rw [zero] at count
  have small : rootMultiplicity z F < n := by
    rw [← count_roots]
    exact lt_of_le_of_lt ((Multiset.count_le_card _ _).trans (card_roots' F)) big
  by_contra! bad
  have step := Nat.mul_le_mul_left n (Nat.succ_le_of_lt bad)
  rw [Nat.mul_succ] at step
  omega

/-- The only possible unmatched roots are at the origin. Balance them with
powers of X, then use complex factorization. -/
theorem same_roots_off_zero (hA : A ≠ 0) (hB : B ≠ 0)
    (eq : ∀ z : ℂ, z ≠ 0 → rootMultiplicity z A = rootMultiplicity z B) :
    ∃ c : ℂ, c ≠ 0 ∧ ∃ i j : ℕ, A * X ^ j = C c * (B * X ^ i) := by
  classical
  let i := rootMultiplicity 0 A
  let j := rootMultiplicity 0 B
  let P := A * X ^ j
  let Q := B * X ^ i
  have hP : P ≠ 0 := mul_ne_zero hA (pow_ne_zero j X_ne_zero)
  have hQ : Q ≠ 0 := mul_ne_zero hB (pow_ne_zero i X_ne_zero)
  have same : P.roots = Q.roots := by
    apply Multiset.ext.mpr
    intro z
    unfold P Q
    rw [roots_mul hP, roots_mul hQ, roots_X_pow, roots_X_pow]
    simp only [Multiset.count_add, Multiset.count_nsmul, count_roots]
    by_cases hz : z = 0
    · subst z
      simp [i, j, add_comm]
    · simp [eq z hz, hz]
  have lp := leadingCoeff_ne_zero.mpr hP
  have lq := leadingCoeff_ne_zero.mpr hQ
  refine ⟨P.leadingCoeff / Q.leadingCoeff, div_ne_zero lp lq, i, j, ?_⟩
  change P = C (P.leadingCoeff / Q.leadingCoeff) * Q
  calc
    P = C P.leadingCoeff * (P.roots.map (X - C ·)).prod :=
      (IsAlgClosed.splits P).eq_prod_roots
    _ = C (P.leadingCoeff / Q.leadingCoeff) *
        (C Q.leadingCoeff * (Q.roots.map (X - C ·)).prod) := by
      rw [same, ← mul_assoc, ← map_mul, div_mul_cancel₀ _ lq]
    _ = _ := congrArg (C (P.leadingCoeff / Q.leadingCoeff) * ·)
      (IsAlgClosed.splits Q).eq_prod_roots.symm

/-- Clear the selected entry and the denominators on an infinite set. -/
theorem one_side (infinite : S.Infinite) (hF : F ≠ 0) (hA : A ≠ 0)
    (ratio : ∀ z ∈ S, A.eval z = d z * B.eval z)
    (powers : ∀ n : ℕ, LaurentOn S (fun z => F.eval z * d z ^ n))
    {z : ℂ} (hz : z ≠ 0) : rootMultiplicity z B ≤ rootMultiplicity z A := by
  let n := F.natDegree + 1
  obtain ⟨m, Q, val⟩ := powers n
  apply pole_bound hF hA (m := m) (Q := Q) (Nat.lt_succ_self _) _ hz
  apply Polynomial.eq_of_infinite_eval_eq
  apply infinite.mono
  intro x hx
  change (X ^ m * F * A ^ n).eval x = (Q * B ^ n).eval x
  simp only [eval_mul, eval_pow, eval_X, ratio x hx, ← val x hx, mul_pow]
  ring

/-- A multiplier with a fixed nonzero Laurent witness is a single monomial.
The functions need no differentiability or global extensions. -/
theorem multiplier_is_monomial {f : ℂ → ℂ} (infinite : S.Infinite)
    (nz : ∀ z ∈ S, z ≠ 0) (hf : ∀ z ∈ S, f z ≠ 0)
    (hd : ∀ z ∈ S, d z ≠ 0)
    (powers : ∀ k : ℤ, LaurentOn S (fun z => f z * d z ^ k)) :
    ∃ c : ℂ, c ≠ 0 ∧ ∃ ν : ℤ, ∀ z ∈ S, d z = c * z ^ ν := by
  obtain ⟨m, F, val⟩ := powers 0
  obtain ⟨r, Q, first⟩ := powers 1
  simp only [zpow_zero, mul_one] at val
  simp only [zpow_one] at first
  have fnz : ∀ z ∈ S, F.eval z ≠ 0 := by
    intro z hz
    rw [← val z hz]
    exact mul_ne_zero (pow_ne_zero m (nz z hz)) (hf z hz)
  obtain ⟨t, ht⟩ := infinite.nonempty
  have hF : F ≠ 0 := by
    intro eq
    exact fnz t ht (by rw [eq, eval_zero])
  let A := X ^ m * Q
  let B := X ^ r * F
  have ratio : ∀ z ∈ S, A.eval z = d z * B.eval z := by
    intro z hz
    simp only [A, B, eval_mul, eval_pow, eval_X, ← val z hz, ← first z hz]
    ring
  have bnz : ∀ z ∈ S, B.eval z ≠ 0 := by
    intro z hz
    rw [show B = X ^ r * F from rfl, eval_mul, eval_pow, eval_X]
    exact mul_ne_zero (pow_ne_zero r (nz z hz)) (fnz z hz)
  have hB : B ≠ 0 := mul_ne_zero (pow_ne_zero r X_ne_zero) hF
  have hA : A ≠ 0 := by
    intro eq
    have h := ratio t ht
    rw [eq, eval_zero] at h
    exact (mul_ne_zero (hd t ht) (bnz t ht)) h.symm
  have invRatio : ∀ z ∈ S, B.eval z = (d z)⁻¹ * A.eval z := by
    intro z hz
    rw [ratio z hz, inv_mul_cancel_left₀ (hd z hz)]
  have all (k : ℤ) : LaurentOn S (fun z => F.eval z * d z ^ k) := by
    obtain ⟨l, P, valP⟩ := powers k
    refine ⟨l, X ^ m * P, fun z hz => ?_⟩
    simp only [eval_mul, eval_pow, eval_X, ← valP z hz, ← val z hz]
    ring
  have same : ∀ z : ℂ, z ≠ 0 → rootMultiplicity z A = rootMultiplicity z B := by
    intro z hz
    apply le_antisymm
    · apply one_side (d := fun x => (d x)⁻¹) infinite hF hB invRatio _ hz
      intro n
      simpa only [zpow_neg, zpow_natCast, inv_pow] using all (-(n : ℤ))
    · apply one_side infinite hF hA ratio _ hz
      intro n
      simpa only [zpow_natCast] using all (n : ℤ)
  obtain ⟨c, hc, i, j, eq⟩ := same_roots_off_zero hA hB same
  refine ⟨c, hc, (i : ℤ) - j, fun z hz => ?_⟩
  have ev := congrArg (fun p : ℂ[X] => p.eval z) eq
  simp only [eval_mul, eval_pow, eval_X, eval_C, ratio z hz] at ev
  rw [zpow_sub₀ (nz z hz), zpow_natCast, zpow_natCast, ← mul_div_assoc]
  apply (eq_div_iff (pow_ne_zero j (nz z hz))).mpr
  apply mul_right_cancel₀ (bnz z hz)
  linear_combination ev

#print axioms pole_bound
#print axioms same_roots_off_zero
#print axioms one_side
#print axioms multiplier_is_monomial

end LocalSelection
