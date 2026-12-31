import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Inside525.Chance

/-- Shared branch names have the same number in every displayed list. -/
theorem compare (b c x a d z y v w e h : ℝ)
    (b₁ : |b + c - 1| ≤ e) (b₂ : |x + x + c - 1| ≤ e)
    (a₁ : |a + d - 1| ≤ e) (a₂ : |z + z + d - 1| ≤ e)
    (match₁ : |x + y + w - 1| ≤ e) (match₂ : |z + v + w - 1| ≤ e)
    (echo : |y - v| ≤ h) :
    |b - a| ≤ 8 * e + 2 * h := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem low (a b c d e : ℝ)
    (all : |a + b + d - 1| ≤ e) (base : |c + d - 1| ≤ e) :
    |a+b-c| ≤ 2*e := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem high (a b s t c e : ℝ)
    (a₁ : |a + s - 1| ≤ e) (b₁ : |b + t - 1| ≤ e)
    (total : |s + t + c - 1| ≤ e) :
    |a+b-1-c| ≤ 3*e := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem iterate (d : ℕ → ℝ) (h : ℕ) (δ : ℝ)
    (step : ∀ i < h, |2 * d i - d (i+1)| ≤ δ) :
    (2:ℝ)^h * |d 0| ≤ |d h| + (2^h - 1)*δ := by
  induction h with
  | zero => simp
  | succ h ih =>
    have s := step h (by omega)
    have prev := ih (fun i lt => step i (by omega))
    have a : 2 * |d h| ≤ |d (h+1)| + δ := by
      rw [← abs_of_pos (show (0:ℝ)<2 by norm_num), ← abs_mul]
      rw [abs_le]
      rw [abs_le] at s
      constructor <;> linarith [le_abs_self (d (h+1)), neg_le_abs (d (h+1))]
    rw [pow_succ]
    linarith only [prev,a]

theorem finite (d : ℕ → ℝ) (h : ℕ) (δ : ℝ)
    (nonneg : 0 ≤ δ)
    (step : ∀ i < h, |2 * d i - d (i+1)| ≤ δ) (tail : |d h| ≤ 1) :
    |d 0| ≤ δ + 1/2^h := by
  have p : (0:ℝ)<2^h := by positivity
  have v := iterate d h δ step
  rw [add_comm δ,← sub_le_iff_le_add,le_div_iff₀ p]
  linarith only [v,tail,nonneg]

theorem gate (d d₁ d₂ e : ℝ) (i j : ℕ)
    (left : |d₁-(i:ℝ)*d| ≤ ((i:ℝ)-1)*e)
    (right : |d₂-(j:ℝ)*d| ≤ ((j:ℝ)-1)*e)
    (out : ℝ) (shift : |out-d₁-d₂| ≤ e) :
    |out-((i+j:ℕ):ℝ)*d| ≤ (((i+j:ℕ):ℝ)-1)*e := by
  rw [Nat.cast_add]
  simp only [abs_le] at *
  constructor <;> linarith

theorem loop (x y e : ℝ) (q : ℕ) (hq : 0 < q)
    (built : |y-(q:ℝ)*x| ≤ ((q:ℝ)-1)*e) (endValue : |y| ≤ e) :
    |x| ≤ e := by
  have h : 0 < (q:ℝ) := by positivity
  simp only [abs_le] at *
  constructor <;> apply le_of_mul_le_mul_left _ h <;> linarith

theorem finiteBorn (b c x a g z y v w e h t : ℝ)
    (b₁ : |b + c - 1| ≤ e) (b₂ : |x + x + c - 1| ≤ e)
    (a₁ : |a + g - 1| ≤ e) (a₂ : |z + z + g - 1| ≤ e)
    (match₁ : |x + y + w - 1| ≤ e) (match₂ : |z + v + w - 1| ≤ e)
    (echo : |y - v| ≤ h)
    (d : ℕ → ℝ) (m : ℕ) (init : d 0 = a - t)
    (step : ∀ i < m, |2 * d i - d (i+1)| ≤ 3 * e) (tail : |d m| ≤ 1) :
    |b-t| ≤ 11*e + 2*h + 1/2^m := by
  have rel := compare b c x a g z y v w e h b₁ b₂ a₁ a₂ match₁ match₂ echo
  have nn : 0 ≤ e := (abs_nonneg _).trans b₁
  have abs := finite d m (3*e) (by positivity) step tail
  rw [init] at abs
  rw [abs_le] at abs rel ⊢
  constructor <;> linarith only [abs,rel]

end Inside525.Chance

#print axioms Inside525.Chance.compare
#print axioms Inside525.Chance.low
#print axioms Inside525.Chance.high
#print axioms Inside525.Chance.iterate
#print axioms Inside525.Chance.finite
#print axioms Inside525.Chance.gate
#print axioms Inside525.Chance.loop
#print axioms Inside525.Chance.finiteBorn
