import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Balanced comparison of two permanently coupled paths. -/
namespace Lag390
variable {E : Type*} [NormedAddCommGroup E]

def run (T : E → E) (v : E) : ℕ → E
  | 0 => v
  | n+1 => T (run T v n)

theorem through (T M : E → E) (v : E) (k : ℕ)
    (quiet : ∀ j < k, M (run T v j) = 0) {n : ℕ} (h : n ≤ k) :
    run (fun x => T x + M x) v n = run T v n ∧
    run (fun x => T x - M x) v n = run T v n := by
  induction n with
  | zero => exact ⟨rfl,rfl⟩
  | succ n ih =>
    obtain ⟨a,b⟩ := ih (Nat.le_of_succ_le h)
    simp only [run,a,b,quiet n h,add_zero,sub_zero,and_self]

theorem first (T M : E → E) (v : E) (k : ℕ)
    (quiet : ∀ j < k, M (run T v j) = 0) :
    run (fun x => T x + M x) v (k+1) = run T v (k+1) + M (run T v k) ∧
    run (fun x => T x - M x) v (k+1) = run T v (k+1) - M (run T v k) := by
  obtain ⟨a,b⟩ := through T M v k quiet le_rfl
  simp only [run,a,b,and_self]

variable [InnerProductSpace ℝ E]

theorem contrast (T M : E → E) (v : E) (k : ℕ)
    (quiet : ∀ j < k, M (run T v j) = 0) :
    (‖run (fun x => T x + M x) v (k+1)‖^2 +
      ‖run (fun x => T x - M x) v (k+1)‖^2)/2 - ‖run T v (k+1)‖^2 =
      ‖M (run T v k)‖^2 := by
  obtain ⟨a,b⟩ := first T M v k quiet
  rw [a,b]
  linarith [parallelogram_law_with_norm ℝ (run T v (k+1)) (M (run T v k))]

theorem signed (T M : E → E) (v : E) (k : ℕ)
    (quiet : ∀ j < k, M (run T v j) = 0) :
    ‖run (fun x => T x + M x) v (k+1)‖^2 -
      ‖run (fun x => T x - M x) v (k+1)‖^2 =
      4 * inner ℝ (run T v (k+1)) (M (run T v k)) := by
  obtain ⟨a,b⟩ := first T M v k quiet
  rw [a,b,norm_add_sq_real,norm_sub_sq_real]
  ring

end Lag390
#print axioms Lag390.through
#print axioms Lag390.first
#print axioms Lag390.contrast
#print axioms Lag390.signed
