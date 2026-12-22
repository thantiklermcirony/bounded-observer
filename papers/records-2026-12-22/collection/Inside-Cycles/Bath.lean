import Balance

noncomputable section
open Real
namespace Bath

def z (n s : ℝ) := 2*n*cosh (s/n) + (n^3 - 2*n)*cosh s
def wrong (n s : ℝ) := n^2*sinh s - 2*n*sinh (s/n)
def fraction (n s : ℝ) := 2*n*cosh (s/n) / z n s
def price (n s : ℝ) := log (1 / fraction n s)

theorem odds (n s : ℝ) (hn : 2 ≤ n) (hs : 0 < s) :
    log (exp (s/n) / exp (-(s/n))) / log (exp s / exp (-s)) = 1/n := by
  rw [← exp_sub,← exp_sub,log_exp,log_exp]
  field_simp

theorem opposite (n s : ℝ) (hn : 2 ≤ n) (hs : 0 < s) :
    0 < z n s ∧ 0 < wrong n s / z n s ∧ -sinh (s/n) / cosh (s/n) < 0 ∧
    0 < fraction n s ∧ fraction n s < 2/n^2 ∧ log (n^2/2) < price n s := by
  have np : 0 < n := by linarith
  have sn := div_pos hs np
  have g : s/n < s := (div_lt_self hs (by linarith))
  have a : 0 < sinh (s/n) := sinh_pos_iff.mpr sn
  have b : sinh (s/n) < sinh s := sinh_strictMono g
  have c : cosh (s/n) < cosh s := cosh_strictMonoOn (le_of_lt sn) (le_of_lt hs) g
  have d : 0 < cosh (s/n) := cosh_pos _
  have f : 0 < cosh s := cosh_pos _
  have k : 0 < n^3-2*n := by
    have t : 2 < n^2 := by nlinarith
    nlinarith [mul_pos np (sub_pos.mpr t)]
  have e : 0 < z n s := by unfold z; positivity
  have u : 0 < wrong n s := by
    unfold wrong
    have l : 0 < n * sinh s - 2 * sinh (s/n) := by nlinarith
    nlinarith [mul_pos np l]
  have j : 0 < fraction n s := by unfold fraction; positivity
  have small : fraction n s < 2/n^2 := by
    rw [fraction,div_lt_div_iff₀ e (by positivity)]
    unfold z
    nlinarith [mul_pos k (sub_pos.mpr c)]
  refine ⟨e,div_pos u e,div_neg_of_neg_of_pos (by linarith) d,j,small,?_⟩
  apply log_lt_log (by positivity)
  rw [div_lt_div_iff₀ (by norm_num) j]
  rw [lt_div_iff₀ (by positivity)] at small
  linarith

end Bath

#print axioms Bath.odds
#print axioms Bath.opposite
