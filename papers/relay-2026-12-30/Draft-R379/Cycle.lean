import Mathlib

/-! R379. The cycle calculation with tracial Kraus blocks. -/
namespace Cycle379
open Matrix

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem forget_trace (T P : Matrix ι ι ℂ) (hp : T^4 = P)
    (h1 : T * P = P) (h2 : P * T = P) (h3 : P * P = P) (h4 : P.trace = 1) :
    T.trace = 1 := by
  have cancel : ∀ k : ℕ, T^k * P = P := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [pow_succ, Matrix.mul_assoc, h1, ih]
  have diff : ∀ k : ℕ, (T-P)^(k+1) = T^(k+1)-P := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ (T-P) (k+1), ih, sub_mul, mul_sub, mul_sub, cancel, h2, h3,
        pow_succ T (k+1), sub_self, sub_zero]
  have z : IsNilpotent (T-P) := ⟨4, (diff 3).trans (sub_eq_zero.mpr hp)⟩
  have h := (Matrix.isNilpotent_trace_of_isNilpotent z).eq_zero
  rw [Matrix.trace_sub, h4, sub_eq_zero] at h
  exact h

variable {A W : Type*} [Fintype A] [Fintype W]

def transfer (B : A → Matrix ι ι ℂ) : Matrix (ι × ι) (ι × ι) ℂ :=
  fun r s => ∑ a, B a r.1 s.1 * star (B a r.2 s.2)

omit [DecidableEq ι] in
theorem blocks (B : A → Matrix ι ι ℂ) :
    (transfer B).trace = ∑ a, (B a).trace * star (B a).trace := by
  simp only [Matrix.trace, Matrix.diag_apply, transfer, Fintype.sum_prod_type,
    star_sum, Finset.sum_mul, Finset.mul_sum]
  calc
    _ = ∑ i : ι, ∑ a : A, ∑ j : ι, B a i i * star (B a j j) :=
      Finset.sum_congr rfl (fun _ _ => Finset.sum_comm)
    _ = ∑ a : A, ∑ i : ι, ∑ j : ι, B a i i * star (B a j j) := Finset.sum_comm
    _ = _ := Finset.sum_congr rfl (fun _ _ => Finset.sum_comm)

theorem cycle (B : A → Matrix ι ι ℂ) (V : W → Matrix ι ι ℂ) (s : ℂ)
    (h : ∀ X : Matrix ι ι ℂ, ∑ w, (V w)ᴴ * X * V w = (s * X.trace) • (1 : Matrix ι ι ℂ))
    (ht : (transfer B).trace = 1) :
    s * (∑ a, ∑ w, ((B a)ᴴ * ((V w)ᴴ * B a * V w)).trace) = s^2 := by
  have one (a : A) :
      (∑ w, ((B a)ᴴ * ((V w)ᴴ * B a * V w)).trace) =
        s * ((B a).trace * star (B a).trace) := by
    rw [← Matrix.trace_sum, ← Finset.mul_sum, h, Matrix.mul_smul, Matrix.mul_one,
      Matrix.trace_smul, Matrix.trace_conjTranspose, smul_eq_mul, mul_assoc]
  simp_rw [one]
  rw [← Finset.mul_sum, ← blocks, ht, mul_one, sq]

#print axioms forget_trace
#print axioms blocks
#print axioms cycle

end Cycle379
