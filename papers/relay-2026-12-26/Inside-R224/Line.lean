import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.NormNum

namespace Line224
open Polynomial

-- A certificate of bivariate degree at most n. Multiplication adds
-- degrees. Multiplying by a padded constant allows all lower degrees.
inductive Table {K : Type*} [Field K] : ℕ → (K → K → K) → Prop where
  | scalar (c : K) (n : ℕ) : Table n (fun _ _ => c)
  | left : Table 1 (fun q _ => q)
  | right : Table 1 (fun _ y => y)
  | plus {n : ℕ} {f g : K → K → K} (hf : Table n f) (hg : Table n g) :
      Table n (fun q y => f q y + g q y)
  | times {n m : ℕ} {f g : K → K → K} (hf : Table n f) (hg : Table m g) :
      Table (n+m) (fun q y => f q y * g q y)

theorem restrict_product {K : Type*} [Field K] {n : ℕ} {D : K → K → K}
    (h : Table n D) :
    ∃ p : K[X], p.natDegree ≤ 4*n ∧
      ∀ z : K, z ≠ 0 → p.eval z = z^(3*n) * D z ((z^3)⁻¹) := by
  induction h with
  | scalar c n =>
    refine ⟨X^(3*n) * C c, ?_, ?_⟩
    · have h := natDegree_mul_le (p := (X:K[X])^(3*n)) (q := C c)
      rw [natDegree_X_pow, natDegree_C] at h
      omega
    · intro z _; rw [eval_mul,eval_pow,eval_X,eval_C]
  | left =>
    refine ⟨X^4, ?_, ?_⟩
    · rw [natDegree_X_pow]
    · intro z _; rw [eval_pow,eval_X]; ring
  | right =>
    refine ⟨1, by simp, ?_⟩
    intro z hz
    rw [eval_one, Nat.mul_one, mul_inv_cancel₀ (pow_ne_zero 3 hz)]
  | plus _ _ a b =>
    obtain ⟨p,hp,ep⟩ := a
    obtain ⟨q,hq,eq⟩ := b
    refine ⟨p+q, natDegree_add_le_of_degree_le hp hq, ?_⟩
    intro z hz
    rw [eval_add, ep z hz, eq z hz,mul_add]
  | times _ _ a b =>
    obtain ⟨p,hp,ep⟩ := a
    obtain ⟨q,hq,eq⟩ := b
    refine ⟨p*q, ?_, ?_⟩
    · rw [Nat.mul_add]
      exact natDegree_mul_le_of_le hp hq
    · intro z hz
      rw [eval_mul, ep z hz,eq z hz,Nat.mul_add,pow_add]
      ring

theorem forced_root {K : Type*} [Field K] {n : ℕ} {D : K → K → K}
    (h : Table n D) {ι : Type*} [Fintype ι] (z : ι → K)
    (hz : ∀ j, z j ≠ 0) (sep : Function.Injective z)
    (count : 4*n < Fintype.card ι)
    (data : ∀ j, D (z j) (((z j)^3)⁻¹) = 0) (i : K) (hi : i^2 = -1) :
    D i i = 0 := by
  obtain ⟨p,hp,ep⟩ := restrict_product h
  have az : p = 0 := by
    apply eq_of_natDegree_lt_card_of_eval_eq _ _ sep
    · intro j
      rw [ep _ (hz j), data, mul_zero, eval_zero]
    · rw [natDegree_zero]; omega
  have unit : i^3 * i = 1 := by
    calc
      i^3 * i = (i^2)^2 := by ring
      _ = 1 := by rw [hi]; ring
  have nz : i ≠ 0 := by
    intro e
    rw [e,mul_zero] at unit
    exact zero_ne_one unit
  have endpt := ep i nz
  rw [az,eval_zero,inv_eq_of_mul_eq_one_right unit] at endpt
  exact (mul_eq_zero.mp endpt.symm).resolve_left (pow_ne_zero _ nz)

end Line224

#print axioms Line224.restrict_product
#print axioms Line224.forced_root
