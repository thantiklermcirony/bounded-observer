import Mathlib
namespace Activation

/-! Ordered populations of wall and parity sectors. Common normalization omitted. -/
def weight (q r : ℝ) (walls plus : ℕ) := q^walls * r^plus

def ordered (q r : ℝ) (k : ℕ) : Prop :=
  ∀ j l a b : ℕ, j < l → a ≤ k → b ≤ k →
    weight q r l b ≤ weight q r j a

theorem depth (q r : ℝ) (hq : 0 < q) (q1 : q ≤ 1) (hr : 1 ≤ r) (k : ℕ) :
    ordered q r k ↔ q * r^k ≤ 1 := by
  constructor
  · intro h
    simpa [weight] using h 0 1 0 k (by decide) (Nat.zero_le _) le_rfl
  · intro h j l a b jl _ bk
    have r0 : 0 < r := lt_of_lt_of_le zero_lt_one hr
    have lp := pow_le_pow_of_le_one (le_of_lt hq) q1 (show j+1 ≤ l from jl)
    have rb := pow_le_pow_right₀ hr bk
    unfold weight
    calc
      _ ≤ q^(j+1) * r^k := mul_le_mul lp rb (by positivity) (by positivity)
      _ = q^j * (q * r^k) := by rw [pow_succ, mul_assoc]
      _ ≤ q^j * r^a := mul_le_mul_of_nonneg_left
        (h.trans (one_le_pow₀ hr)) (by positivity)

theorem only_extremes (q r : ℝ) (hr : 1 ≤ r) (hq : 0 < q)
    (k j l a b : ℕ) (jl : j < l) (bk : b ≤ k+1)
    (old : ordered q r k)
    (higher : weight q r j a < weight q r l b) : a = 0 ∧ b = k+1 := by
  have r0 := lt_of_lt_of_le zero_lt_one hr
  have lower : weight q r j 0 ≤ weight q r j a := by
    simp only [weight, pow_zero, mul_one]
    exact le_mul_of_one_le_right (by positivity) (one_le_pow₀ hr)
  have be : b = k+1 := by
    by_contra ne
    exact (not_lt_of_ge (old j l 0 b jl (Nat.zero_le _) (by omega))) (lower.trans_lt higher)
  subst b
  refine ⟨?_,rfl⟩
  by_contra ne
  have aa : 1 ≤ a := by omega
  have base := old j l 0 k jl (Nat.zero_le _) le_rfl
  have rise := mul_le_mul_of_nonneg_right base r0.le
  simp only [weight, pow_zero, mul_one] at rise
  simp only [weight, pow_succ, ← mul_assoc] at higher
  have mono := pow_le_pow_right₀ hr aa
  rw [pow_one] at mono
  exact (not_lt_of_ge (rise.trans (mul_le_mul_of_nonneg_left mono (by positivity)))) higher

theorem cannot_jump (q r : ℝ) (hq : 0 < q) (q1 : q ≤ 1) (hr : 1 ≤ r)
    (k : ℕ) (old : ordered q r k) (kp : 1 ≤ k) :
    q^2 * r^(k+1) ≤ 1 := by
  have h := (depth q r hq q1 hr k).mp old
  have s := pow_le_pow_right₀ hr kp
  rw [pow_one] at s
  have qr := (mul_le_mul_of_nonneg_left s hq.le).trans h
  have r0 := lt_of_lt_of_le zero_lt_one hr
  calc
    _ = (q*r^k)*(q*r) := by rw [pow_succ]; ring
    _ ≤ 1*1 := mul_le_mul h qr (by positivity) (by norm_num)
    _ = 1 := by norm_num

theorem swap_gain (gap q r : ℝ) (k : ℕ) (hg : 0 < gap)
    (active : 1 < q*r^k) : 0 < gap * (weight q r 1 k - weight q r 0 0) := by
  apply mul_pos hg
  simpa [weight] using sub_pos.mpr active

theorem example_first : (1:ℚ)/5 * 2^2 ≤ 1 ∧
    1 < (1:ℚ)/5 * 2^3 := by norm_num

end Activation
#print axioms Activation.depth
#print axioms Activation.only_extremes
#print axioms Activation.cannot_jump
#print axioms Activation.swap_gain
#print axioms Activation.example_first
