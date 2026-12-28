import Trial

/-!
Charge weighted crossing action during preparation. A retained outcome i has
discounted weight w i and a memory potential a i. The node inequality is an
input. See Cost.md for the physical argument and limits.
-/
namespace Weighted361
noncomputable section
open Trial361

variable {I : Type} [Fintype I]

inductive Weighted (I : Type) [Fintype I] (t : ℕ) (r : ℝ) :
    ℕ → ℕ → ℝ → ℝ → Prop where
  | stop (k : ℕ) (a : ℝ) (ha : 1 ≤ a) :
      Weighted I t r 0 k a (if k ≤ t then 1 else 0)
  | step {n k : ℕ} {a : ℝ} (w : I → ℝ) (y : I → ℕ) (b u : I → ℝ)
      (pos : ∀ i, 0 ≤ w i)
      (node : ∑ i, w i * r^(y i) * b i ≤ multiplier * a)
      (children : ∀ i, Weighted I t r n (k+y i) (b i) (u i)) :
      Weighted I t r (n+1) k a (∑ i, w i * u i)

theorem discounted {t n k : ℕ} {s a r : ℝ} (tree : Weighted I t r n k a s)
    (pr : 0 < r) (small : r ≤ 1) :
    r^t * s ≤ multiplier^n * r^k * a := by
  have mm : 0 < multiplier := by unfold multiplier; norm_num
  induction tree with
  | stop k a ha =>
    simp only [pow_zero,one_mul]
    have ap : 0 < a := by linarith only [ha]
    split
    · rename_i h
      rw [mul_one]
      exact (pow_le_pow_of_le_one pr.le small h).trans
        (le_mul_of_one_le_right (by positivity) ha)
    · rw [mul_zero]; positivity
  | @step n k a w y b u pos node _ ih =>
    have sub (i : I) : r^t * (w i * u i) ≤
        (multiplier^n*r^k) * (w i * r^(y i) * b i) := by
      have h0 := mul_le_mul_of_nonneg_left (ih i) (pos i)
      rw [pow_add] at h0
      linarith only [h0]
    calc
      _ = ∑ i, r^t*(w i*u i) := Finset.mul_sum _ _ _
      _ ≤ ∑ i, (multiplier^n*r^k) * (w i * r^(y i) * b i) :=
        Finset.sum_le_sum (fun i _ => sub i)
      _ = (multiplier^n*r^k) * (∑ i, w i*r^(y i)*b i) := (Finset.mul_sum _ _ _).symm
      _ ≤ (multiplier^n*r^k) * (multiplier * a) :=
        mul_le_mul_of_nonneg_left node (by positivity)
      _ = _ := by rw [pow_succ]; ring

theorem weighted_risk {n t : ℕ} {s : ℝ}
    (tree : Weighted I (2*t) (Real.sqrt (7/8)) n 0 1 s) :
    s ≤ multiplier^n / (7/8)^t := by
  have h := discounted tree (by positivity) (by
    have sq := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 7/8)
    nlinarith only [sq])
  rw [pow_mul,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 7/8),pow_zero,mul_one,mul_one] at h
  exact (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact h)

theorem budget {s p : ℝ} (tree : Weighted I 2256 (Real.sqrt (7/8)) 48000 0 1 s)
    (hp : p/1000 ≤ s) : p < 48/1000 := by
  have pos : 0 ≤ multiplier := by unfold multiplier; norm_num
  have small : (6605/10000:ℝ)^24 < 48/1000000 := by norm_num
  have h := chunk (m:=2000) (k:=47) (n:=24) (a:=multiplier) (b:=7/8)
    (weighted_risk (n:=2000*24) (t:=47*24) tree) pos (by norm_num) block small
  linarith only [h,hp]

end
end Weighted361

#print axioms Weighted361.discounted
#print axioms Weighted361.weighted_risk
#print axioms Weighted361.budget
