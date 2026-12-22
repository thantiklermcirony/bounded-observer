import WindowLaw
noncomputable section
open Real
namespace FirstPair

/-- One of two labels is found in at least one independent block. -/
def hit (m : ℝ) (N : ℕ) := 1 - (1-m)^N

def skew (x : ℝ) := (exp |x|-1)/(exp |x|+1)

def disturb (m : ℝ) (N : ℕ) (x : ℝ) := hit m N * skew x

def alarm (m : ℝ) (N : ℕ) (v t : ℝ) := hit m N * sin (t*|v|/2)^2

theorem hitRange {m : ℝ} (a : 0 < m) (b : m ≤ 1) (N : ℕ) :
    0 ≤ hit m N ∧ hit m N ≤ 1 := by
  unfold hit
  exact ⟨sub_nonneg.mpr (pow_le_one₀ (by linarith) (by linarith)),sub_le_self _
    (pow_nonneg (by linarith) _)⟩

theorem enough {m : ℝ} (a : 0 < m) : ∃ N : ℕ, 1/2 < hit m N := by
  obtain ⟨N,h⟩ := exists_pow_lt_of_lt_one (by norm_num : (0:ℝ)<1/2)
    (by linarith : 1-m<1)
  exact ⟨N, by unfold hit; linarith⟩

theorem skewLive (x : ℝ) : 0 ≤ skew x := by
  unfold skew
  have u := add_one_le_exp |x|
  exact div_nonneg (by linarith [abs_nonneg x]) (by positivity)

theorem skewSmall {x δ : ℝ} (hd : 0 < δ) (h : |x| ≤ log (1+δ)) :
    skew x ≤ δ := by
  have q := exp_le_exp.mpr h
  rw [exp_log (by positivity)] at q
  apply (div_le_iff₀ (by positivity : 0 < exp |x| + 1)).mpr
  nlinarith [mul_nonneg hd.le (exp_pos |x|).le]

theorem skewLarge {x : ℝ} (h : skew x ≤ 1/3) : |x| ≤ 1 := by
  have k := (div_le_iff₀ (by positivity : 0 < exp |x| + 1)).mp h
  linarith [add_one_le_exp |x|]

theorem constrain {m x v δ τ : ℝ} (a : 0 < m) (b : m ≤ 1)
    (hd : 0 < δ) (ht : 0 < τ)
    (gate : ∀ (N : ℕ) (t : ℝ), 0 < t → t ≤ τ → disturb m N x ≤ δ →
      alarm m N v t ≤ 1/2) (small : |x| ≤ log (1+δ)) : |v| ≤ π/τ := by
  by_contra! z
  have hv : 0 < |v| := (div_pos pi_pos ht).trans z
  obtain ⟨N,good⟩ := enough a
  have low := mul_le_of_le_one_left (skewLive x) (hitRange a b N).2
  have w := gate N (π/|v|) (by positivity)
    ((div_le_iff₀ hv).mpr (by linarith [(div_lt_iff₀ ht).mp z]))
    (low.trans (skewSmall hd small))
  rw [alarm,div_mul_cancel₀ _ hv.ne',sin_pi_div_two,one_pow,mul_one] at w
  exact good.not_ge w

theorem allow {m v x C t : ℝ} (a : 0 < m) (b : m ≤ 1)
    (law : v = C*x) (N : ℕ) (ht : 0 < t) (short : t ≤ 1/(1+|C|))
    (small : disturb m N x ≤ 1/6) : alarm m N v t ≤ 1/2 := by
  obtain ⟨r,u⟩ := hitRange a b N
  unfold alarm
  by_cases lo : hit m N ≤ 1/2
  · refine (mul_le_of_le_one_right r ?_).trans lo
    simpa using pow_le_pow_left₀ (abs_nonneg _) (abs_sin_le_one (t*|v|/2)) 2
  have h : skew x ≤ 1/3 := by
    unfold disturb at small
    nlinarith
  have w : t*|C| ≤ 1 := by linarith [(le_div_iff₀ (by positivity : 0 < 1+|C|)).mp short]
  have k : t*|v| ≤ 1 := by
    rw [law,abs_mul,← mul_assoc]
    exact (mul_le_of_le_one_right (by positivity) (skewLarge h)).trans w
  have z : |sin (t*|v|/2)| ≤ 1/2 := by
    apply (Real.abs_sin_le_abs).trans
    rw [abs_of_nonneg (by positivity)]
    linarith
  apply (mul_le_of_le_one_left (sq_nonneg _) u).trans
  have p := pow_le_pow_left₀ (abs_nonneg _) z 2
  rw [sq_abs] at p
  linarith

end FirstPair

#print axioms FirstPair.hitRange
#print axioms FirstPair.enough
#print axioms FirstPair.skewLive
#print axioms FirstPair.skewSmall
#print axioms FirstPair.skewLarge
#print axioms FirstPair.constrain
#print axioms FirstPair.allow
