import Mathlib
noncomputable section
open Finset
namespace Ready

theorem falsePass (p : ℝ) (hp : 0 ≤ p) (hi : p ≤ 1) (k : ℕ) :
    (k+1:ℝ) * p^k * (1-p) ≤ 1-p^(k+1) := by
  induction k with
  | zero => simp
  | succ n ih =>
    have a := mul_le_mul_of_nonneg_right ih hp
    push_cast
    rw [pow_succ p (n+1), pow_succ p n]
    rw [pow_succ p n] at a
    have b : p^(n+1) ≤ 1 := pow_le_one₀ hp hi
    rw [pow_succ p n] at b
    linarith [mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr hi)]

theorem accept (p : ℝ) (hp : 0 ≤ p) (k : ℕ) :
    1 - (k:ℝ)*(1-p) ≤ p^k := by
  induction k with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    push_cast
    nlinarith [mul_nonneg (show (0:ℝ) ≤ n by positivity) (sq_nonneg (1-p))]

variable {ι : Type} [Fintype ι]
def moment (w p : ι → ℝ) (k : ℕ) := ∑ i, w i * p i ^ k

theorem selected (w p : ι → ℝ) (a : ℝ)
    (mass : ∑ i, w i = 1) (mean : ∑ i, w i * p i = a)
    (hw : ∀ i, 0 ≤ w i) (hp : ∀ i, 0 ≤ p i) (ha : 0 ≤ a) (k : ℕ) :
    a * moment w p k ≤ moment w p (k+1) := by
  have mono : ∀ i, 0 ≤ w i * ((p i - a)*(p i^k-a^k)) := by
    intro i
    apply mul_nonneg (hw i)
    rcases le_total a (p i) with h|h
    · exact mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (pow_le_pow_left₀ ha h k))
    · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h)
        (sub_nonpos.mpr (pow_le_pow_left₀ (hp i) h k))
  have h := Finset.sum_nonneg (s := Finset.univ) (fun i _ => mono i)
  have ident : ∀ i, w i * ((p i - a)*(p i^k-a^k)) =
      w i * p i^(k+1) - a*(w i * p i^k) - a^k*(w i * p i) + (a*a^k)*w i :=
      fun i => by ring
  simp only [ident,sum_add_distrib,sum_sub_distrib,← Finset.mul_sum,mass,mean] at h
  unfold moment
  linarith

theorem noTime (w p : ι → ℝ)
    (mass : ∑ i, w i = 1) (hw : ∀ i, 0 ≤ w i)
    (hp : ∀ i, 0 ≤ p i) (hi : ∀ i, p i ≤ 1) (k : ℕ) :
    (k+1:ℝ) * (moment w p k - moment w p (k+1)) ≤ 1 := by
  have h : ∀ i, (k+1:ℝ)*(w i*p i^k-w i*p i^(k+1)) ≤ w i := by
    intro i
    have hs := mul_le_mul_of_nonneg_left (falsePass _ (hp i) (hi i) k) (hw i)
    rw [pow_succ] at hs ⊢
    linarith [mul_nonneg (hw i) (mul_nonneg (pow_nonneg (hp i) k) (hp i))]
  have tot := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [← Finset.mul_sum,sum_sub_distrib,mass] at tot
  exact tot

end Ready

#print axioms Ready.falsePass
#print axioms Ready.accept
#print axioms Ready.selected
#print axioms Ready.noTime
