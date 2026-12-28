import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
R336. A reversible finite walk from an isometric embedding A and a
Hermitian involution S. Its compressed operator is T = Aᴴ S A.
The representation is a hypothesis.
-/

namespace Walk336
noncomputable section
open Matrix

variable {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι]

def reflection (A : Matrix ι κ ℂ) : Matrix ι ι ℂ :=
  (2 : ℕ) • (A * Aᴴ) - 1

def walk (A : Matrix ι κ ℂ) (S : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  S * reflection A

omit [Fintype ι] in
theorem hermitian (A : Matrix ι κ ℂ) : (reflection A)ᴴ = reflection A := by
  simp only [reflection, two_smul, conjTranspose_sub, conjTranspose_add,
    conjTranspose_one, conjTranspose_mul, conjTranspose_conjTranspose]

variable [DecidableEq κ] {A : Matrix ι κ ℂ} {S : Matrix ι ι ℂ} {T : Matrix κ κ ℂ}

theorem fixes (ha : Aᴴ * A = 1) : reflection A * A = A := by
  rw [reflection, two_smul, Matrix.sub_mul, Matrix.add_mul, Matrix.one_mul,
    Matrix.mul_assoc, ha, Matrix.mul_one, add_sub_cancel_right]

theorem involution (ha : Aᴴ * A = 1) : reflection A * reflection A = 1 := by
  let R := reflection A
  change R * ((2 : ℕ) • (A * Aᴴ) - 1) = 1
  rw [two_smul, Matrix.mul_sub, Matrix.mul_add, Matrix.mul_one, ← Matrix.mul_assoc]
  have h : R * A = A := fixes ha
  rw [h]
  change A * Aᴴ + A * Aᴴ - ((2 : ℕ) • (A * Aᴴ) - 1) = 1
  rw [two_smul, sub_sub_cancel]

theorem unitary (ha : Aᴴ * A = 1) (hs : Sᴴ = S) (hss : S * S = 1) :
    (walk A S)ᴴ * walk A S = 1 ∧ walk A S * (walk A S)ᴴ = 1 := by
  rw [walk, conjTranspose_mul, hermitian, hs]
  constructor
  · rw [Matrix.mul_assoc, ← Matrix.mul_assoc S S, hss, Matrix.one_mul, involution ha]
  · rw [Matrix.mul_assoc, ← Matrix.mul_assoc (reflection A) (reflection A),
      involution ha, Matrix.one_mul, hss]

theorem first (ha : Aᴴ * A = 1) (S : Matrix ι ι ℂ) : walk A S * A = S * A := by
  rw [walk, Matrix.mul_assoc, fixes ha]

omit [DecidableEq κ] in
theorem second (hss : S * S = 1) (ht : Aᴴ * S * A = T) :
    walk A S * S * A = (2 : ℕ) • (S * A * T) - A := by
  have he : A * Aᴴ * (S * A) = A * T := by
    rw [Matrix.mul_assoc A, ← Matrix.mul_assoc Aᴴ, ht]
  rw [Matrix.mul_assoc, walk, Matrix.mul_assoc, reflection, two_smul,
      Matrix.sub_mul, Matrix.add_mul, Matrix.one_mul, he, Matrix.mul_sub,
      Matrix.mul_add, ← Matrix.mul_assoc S A, ← Matrix.mul_assoc S S,
      hss, Matrix.one_mul, two_smul]

theorem two_steps (ha : Aᴴ * A = 1) (hss : S * S = 1) (ht : Aᴴ * S * A = T) :
    (walk A S)^2 * A = (2 : ℕ) • (S * A * T) - A := by
  rw [sq, Matrix.mul_assoc, first ha, ← Matrix.mul_assoc, second hss ht]

theorem return_kernel (ha : Aᴴ * A = 1) (hss : S * S = 1) (ht : Aᴴ * S * A = T)
    {v : κ → ℂ} (h : T *ᵥ v = 0) :
    -((walk A S)^2 *ᵥ (A *ᵥ v)) = A *ᵥ v := by
  rw [mulVec_mulVec, two_steps ha hss ht, sub_mulVec, smul_mulVec,
      ← mulVec_mulVec, h, mulVec_zero, smul_zero, zero_sub, neg_neg]

/-- Among encoded states, an exact two-step sign reversal also forces
membership in the kernel. -/
theorem return_iff (ha : Aᴴ * A = 1) (hss : S * S = 1) (ht : Aᴴ * S * A = T)
    (v : κ → ℂ) : -((walk A S)^2 *ᵥ (A *ᵥ v)) = A *ᵥ v ↔ T *ᵥ v = 0 := by
  refine ⟨?_, return_kernel ha hss ht⟩
  intro hr
  rw [mulVec_mulVec, two_steps ha hss ht, sub_mulVec, smul_mulVec,
      ← mulVec_mulVec, neg_sub, sub_eq_self] at hr
  have hz : (S * A) *ᵥ (T *ᵥ v) = 0 := by
    funext i
    have e := congrFun hr i
    simp only [Pi.smul_apply, Pi.zero_apply, two_smul, ← two_mul] at e
    exact (mul_eq_zero.mp e).resolve_left two_ne_zero
  have left : (Aᴴ * S) * (S * A) = 1 := by
    rw [Matrix.mul_assoc, ← Matrix.mul_assoc S S, hss, Matrix.one_mul, ha]
  calc
    T *ᵥ v = (1 : Matrix κ κ ℂ) *ᵥ (T *ᵥ v) := (one_mulVec _).symm
    _ = 0 := by rw [← left, ← mulVec_mulVec, hz, mulVec_zero]

/-- If the exact nonnegative diagonal h has known trace d and every
observation y bounds h from above, the surplus trace bounds every error. -/
theorem trace_bound {E : Type*} [Fintype E] {h y : E → ℝ} {d : ℝ}
    (hh : ∀ i, 0 ≤ h i) (hy : ∀ i, h i ≤ y i) (hd : ∑ i, h i = d) :
    let slack := (∑ i, y i) - d
    0 ≤ slack ∧ ∀ i, max 0 (y i - slack) ≤ h i ∧ h i ≤ y i := by
  intro slack
  have hs : slack = ∑ i, (y i - h i) := by rw [Finset.sum_sub_distrib, hd]
  have hn (i : E) (_ : i ∈ Finset.univ) : 0 ≤ y i - h i := sub_nonneg.mpr (hy i)
  rw [hs]
  refine ⟨Finset.sum_nonneg hn, fun i => ⟨max_le (hh i) ?_, hy i⟩⟩
  have he := Finset.single_le_sum hn (Finset.mem_univ i)
  linarith

/-- A noisy reading r with known one-sided uncertainty ε gives the
clipped upper observations used in the trace bound. -/
theorem noisy_trace {E : Type*} [Fintype E] {h r : E → ℝ} {d ε : ℝ}
    (hh : ∀ i, 0 ≤ h i ∧ h i ≤ 1) (hr : ∀ i, h i ≤ r i + ε) (hd : ∑ i, h i = d) :
    let y := fun i => min 1 (r i + ε)
    let slack := (∑ i, y i) - d
    0 ≤ slack ∧ ∀ i, max 0 (y i - slack) ≤ h i ∧ h i ≤ y i := by
  exact trace_bound (fun i => (hh i).1) (fun i => le_min (hh i).2 (hr i)) hd

end

#print axioms hermitian
#print axioms fixes
#print axioms involution
#print axioms unitary
#print axioms first
#print axioms second
#print axioms two_steps
#print axioms return_kernel
#print axioms return_iff
#print axioms trace_bound
#print axioms noisy_trace

end Walk336
