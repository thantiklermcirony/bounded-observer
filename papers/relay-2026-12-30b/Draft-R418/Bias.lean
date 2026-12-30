import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open scoped RealInnerProductSpace
namespace Bias418

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem second (A B P : E →ₗ[ℝ] E) (v : E) (g : ℝ)
    (bias : ∀ x, B x = A x + g • (P x - x))
    (fix : P v = v) (centered : P (A v) = 0) :
    B (B v) = A (A v) - g • A v := by
  rw [bias v, fix, sub_self, smul_zero, add_zero, bias, centered]
  simp [sub_eq_add_neg]

theorem fourth (A B P : E →ₗ[ℝ] E) (v : E) (g : ℝ)
    (bias : ∀ x, B x = A x + g • (P x - x))
    (fix : P v = v) (centered : P (A v) = 0) :
    ‖B (B v)‖^2 = ‖A (A v)‖^2 - 2*g*⟪A (A v), A v⟫ + g^2*‖A v‖^2 := by
  rw [second A B P v g bias fix centered, norm_sub_sq_real, real_inner_smul_right,
    norm_smul, mul_pow, Real.norm_eq_abs, sq_abs]
  ring

theorem skew (g x y b c : ℝ) (hg : g ≠ 0)
    (h : b - 2*g*x + g^2*c = b - 2*g*y + g^2*c) : x=y := by
  apply mul_left_cancel₀ hg
  linarith

theorem weightCoefficient (n : ℕ) (b u v : ℝ) (hn : 2 ≤ n)
    (h : b - n*b = u) (h' : b - n*b = v) : u = v ∧ b = -u / ((n:ℝ)-1) := by
  have hn' : (2 : ℝ) ≤ n := by exact_mod_cast hn
  refine ⟨h.symm.trans h', (eq_div_iff (by linarith : (n:ℝ)-1 ≠ 0)).mpr ?_⟩
  nlinarith

end Bias418

#print axioms Bias418.second
#print axioms Bias418.fourth
#print axioms Bias418.skew
#print axioms Bias418.weightCoefficient
