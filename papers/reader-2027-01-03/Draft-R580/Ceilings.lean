import Mathlib
/-! Scalar and support steps for the small-memory comparison. -/
namespace BellCeiling
theorem minimum (m n u v : ℕ)
    (x : m+1=u ∨ u+1=m) (y : n+1=v ∨ v+1=n) :
    4 ≤ (m+1)*(n+1) + (u+1)*(v+1) := by
  rcases x with h | h <;> rcases y with k | k
  · subst u; subst v; nlinarith
  · subst u; subst n; nlinarith
  · subst m; subst v; nlinarith
  · subst m; subst n; nlinarith

def valid (a b c : ℝ) := 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ a*b - c

theorem caseA (t s : ℝ) (h : t^2+s^2=1) :
    valid (1/2-(t^2/4+1/12+s^2/6)) (1/2-(1/6+1/12)) ((1+s)^2/72) := by
  unfold valid
  refine ⟨by nlinarith [sq_nonneg s], by norm_num, ?_⟩
  have e : (1/2-(t^2/4+1/12+s^2/6))*(1/2-(1/6+1/12))-(1+s)^2/72 =
      (2-s)^2/144 := by linear_combination -h/16
  rw [e]
  positivity

theorem caseB (t s : ℝ) (h : t^2+s^2=1) :
    valid (1/2-(1/16+3/16)) (1/2-(3/16+t^2/16+s^2/4)) (3*(1+t)^2/256) := by
  unfold valid
  refine ⟨by norm_num, by nlinarith [sq_nonneg t], ?_⟩
  have e : (1/2-(1/16+3/16))*(1/2-(3/16+t^2/16+s^2/4))-3*(1+t)^2/256 =
      (1-3*t)^2/256 := by linear_combination -h/16
  rw [e]
  positivity

theorem caseC (t s : ℝ) (h : t^2+s^2=1) :
    valid (1/2-(t^2+s^2)/4) (1/2-(s^2/4+t^2/36+2/9)) ((t*s/3)^2) := by
  unfold valid
  refine ⟨by linarith, by nlinarith [sq_nonneg t], ?_⟩
  have e : (1/2-(t^2+s^2)/4)*(1/2-(s^2/4+t^2/36+2/9))-(t*s/3)^2 =
      (1-4*t^2)^2/144 := by
    rw [h, show s^2=1-t^2 by linarith]
    rw [div_pow, mul_pow, show s^2=1-t^2 by linarith]
    ring
  rw [e]
  positivity

end BellCeiling
#print axioms BellCeiling.minimum
#print axioms BellCeiling.caseA
#print axioms BellCeiling.caseB
#print axioms BellCeiling.caseC
