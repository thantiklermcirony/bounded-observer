import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside529.Transfer

open Finset
variable {I : Type} [Fintype I]

theorem survival (x y : I → ℝ) (L E : ℝ)
    (pos : 0 ≤ L)
    (loss : L ≤ 2*∑ i, x i*y i)
    (failure : ∑ i, x i^2 ≤ E)
    (drop : ∑ i, y i^2=L) : L ≤ 4*E := by
  have h := sum_mul_sq_le_sq_mul_sq (univ : Finset I) x y
  rw [drop] at h
  have h2 := h.trans (mul_le_mul_of_nonneg_right failure pos)
  have h3 := pow_le_pow_left₀ pos loss 2
  rcases eq_or_lt_of_le pos with hz|hz
  · linarith [show 0 ≤ ∑ i, x i^2 from sum_nonneg (fun _ _ => sq_nonneg _)]
  · apply le_of_mul_le_mul_right _ hz
    linarith only [h2,h3]

theorem row (x y : I → ℝ) (L : ℝ)
    (dual : ∑ i, x i^2=1)
    (norm : L=∑ i, x i*y i) : L^2 ≤ ∑ i, y i^2 := by
  have h := sum_mul_sq_le_sq_mul_sq (univ : Finset I) x y
  rw [dual,one_mul,← norm] at h
  exact h

theorem deletion (p : I → ℝ) (k fail E : ℝ)
    (num : (Fintype.card I : ℝ)=k)
    (count : (k-1)*fail ≤ ∑ i, p i)
    (bound : ∀ i, p i ≤ 4*E) :
    (k-1)*fail ≤ 4*k*E := by
  have h : (∑ i, p i) ≤ ∑ _i : I, 4*E := sum_le_sum (fun i _ => bound i)
  rw [sum_const,card_univ,nsmul_eq_mul,num] at h
  linarith

theorem telescope {R : Type} [Monoid R] (T K B s b : ℕ → R)
    (init : B 0=1) (start : b 0=1)
    (su : ∀ i, B (i+1)=K i*B i) (par : ∀ i, b (i+1)=s i*b i)
    (step : ∀ i, T (i+1)*K i=s i*K i*T i)
    (central : ∀ i, K i*b i=b i*K i) (n : ℕ) :
    T n*B n=b n*B n*T 0 := by
  induction n with
  | zero => simp [init,start]
  | succ n ih =>
    rw [su,par,← mul_assoc,step,mul_assoc (s n*K n),ih]
    simp only [mul_assoc]
    rw [← mul_assoc (K n) (b n),central,mul_assoc]

theorem squaredBias (a b d : ℝ)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) (gap : |a-b| ≤ 2*d) :
    a^2 ≤ b^2+4*d := by
  have h := (abs_add_le a b).trans (add_le_add ha hb)
  have h1 := mul_le_mul gap h (abs_nonneg _) ((abs_nonneg _).trans gap)
  rw [← abs_mul] at h1
  linarith only [(le_abs_self _).trans h1]

end Inside529.Transfer

#print axioms Inside529.Transfer.survival
#print axioms Inside529.Transfer.row
#print axioms Inside529.Transfer.deletion
#print axioms Inside529.Transfer.telescope
#print axioms Inside529.Transfer.squaredBias
