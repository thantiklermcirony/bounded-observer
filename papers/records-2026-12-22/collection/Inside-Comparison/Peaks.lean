import Cycle
noncomputable section
namespace Peaks

/-- Equal mixture of the two orientations with common
positive normalizer 2 (a+b)^N omitted. -/
def mix (a b : ℝ) (N i : ℕ) : ℝ :=
  (N.choose i : ℝ) * (a^i*b^(N-i) + b^i*a^(N-i))

theorem symmetric (a b : ℝ) (N i : ℕ) (h : i ≤ N) :
    mix a b N (N-i) = mix a b N i := by
  simp only [mix,Nat.choose_symm h,Nat.sub_sub_self h]
  ring

theorem next (a b : ℝ) (r : ℕ) (hr : 0 < r) :
    ((r : ℝ)+1)*(2*a*b) * mix a b (2*r) (r+1) =
      (r : ℝ)*(a^2+b^2) * mix a b (2*r) r := by
  have ch : (((2*r).choose (r+1) : ℝ))*((r:ℝ)+1) = ((2*r).choose r : ℝ)*r := by
    exact_mod_cast (show (2*r).choose (r+1) * (r+1) = (2*r).choose r * r by
      rw [Nat.choose_succ_right_eq,show 2*r-r=r by omega])
  unfold mix
  rw [show 2*r-(r+1)=r-1 by omega,show 2*r-r=r by omega]
  rcases r with _|r
  · omega
  simp only [Nat.succ_sub_one,pow_succ]
  linear_combination 2*a^r*b^r*a*b*(a^2+b^2)*ch

theorem split (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (r : ℕ) (hr : 0 < r) :
    mix a b (2*r) r < mix a b (2*r) (r+1) ↔
      2*a*b < (r:ℝ)*(a-b)^2 := by
  have h : 0 < ((r:ℝ)+1)*(2*a*b) := by positivity
  have c : 0 < mix a b (2*r) r := by
    have e := Nat.choose_pos (show r ≤ 2*r by omega)
    unfold mix
    positivity
  rw [← mul_lt_mul_iff_right₀ h,next a b r hr,mul_lt_mul_iff_left₀ c]
  constructor <;> intro t <;> linarith

theorem adjacent (n r : ℕ) (hn : 0 < n) (hr : 0 < r) :
    mix ((n:ℝ)^2) (((n:ℝ)+1)^2) (2*r) r < mix ((n:ℝ)^2) (((n:ℝ)+1)^2) (2*r) (r+1) ↔
      n*(n+1) ≤ 2*r := by
  rw [split _ _ (by positivity) (by positivity) r hr]
  have p : 0 < (n:ℝ)*((n:ℝ)+1) := by positivity
  constructor
  · intro h
    by_contra! bad
    have l : (2:ℝ)*r+1 ≤ (n:ℝ)*((n:ℝ)+1) := by exact_mod_cast Nat.succ_le_of_lt bad
    have t := mul_le_mul_of_nonneg_right l (show 0 ≤ 4*(n:ℝ)*(n+1)+1 by positivity)
    linarith
  · intro h
    have k : (n:ℝ)*(n+1) ≤ 2*(r:ℝ) := by exact_mod_cast h
    have t := mul_le_mul_of_nonneg_right k p.le
    have u : 0 < (r:ℝ) := by positivity
    linarith

theorem correlation (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (r : ℕ) (hr : 0 < r) :
    mix a b (2*r) r < mix a b (2*r) (r+1) ↔
      1 < (2*(r:ℝ)+1)*((a-b)/(a+b))^2 := by
  rw [split a b ha hb r hr, div_pow, ← mul_div_assoc,
    lt_div_iff₀ (show 0 < (a+b)^2 by positivity)]
  constructor <;> intro t <;> linarith

end Peaks

#print axioms Peaks.symmetric
#print axioms Peaks.next
#print axioms Peaks.split
#print axioms Peaks.adjacent
#print axioms Peaks.correlation
