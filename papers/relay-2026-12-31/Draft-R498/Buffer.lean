import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Buffer498

theorem closure (e w m : ℕ) (added : 2*w ≤ e + 2*m)
    (sparse : 2*e < 3*w) : w < 4*m := by
  omega

theorem removal (e w : ℕ) (sparse : 2*e < 3*w) : e < 2*w := by
  omega

theorem oddShift (w z : ℕ) (hw : w ≤ 4) (hz : z ≤ 4)
    (odd : (w+z)%2=1) : ∃ j : ℕ, j ≤ 4 ∧ 2*j+w=5+z := by
  refine ⟨(5+z-w)/2, ?_, ?_⟩ <;> omega

theorem evenShift (w z : ℕ) (hw : w ≤ 4) (hz : z ≤ 4)
    (even : (w+z)%2=0) : ∃ j : ℕ, j ≤ 4 ∧ 2*j+w=4+z := by
  refine ⟨(4+z-w)/2, ?_, ?_⟩ <;> omega

theorem waiting (p z q : ℝ) (stay : q=p*z) (mass : 3*z+q=1) :
    (1-p)*z+q=z ∧ (1-p)*z+p*z=z ∧ (3+p)*q=p := by
  refine ⟨by linarith, by ring, ?_⟩
  nlinarith only [stay,congrArg (fun x => p*x) mass]

theorem contrast (t x : ℝ) :
    (1/7 : ℝ)*(1/3)*(((1+t^2)/4+t*x/2)-((1+t^2)/4-t*x/2))=t*x/21 := by
  ring

theorem distance (x y q : ℝ) :
    x-y ≤ |x-q|+|y-q| := by
  linarith [le_abs_self (x-q),neg_le_abs (y-q)]

theorem threshold (α M : ℝ) (hm : 0 < M)
    (gain : 1 ≥ α*(2*M+4)) : α ≤ 1/(2*M+4) := by
  exact (le_div_iff₀ (by linarith : 0 < 2*M+4)).mpr gain

end Buffer498

#print axioms Buffer498.closure
#print axioms Buffer498.removal
#print axioms Buffer498.oddShift
#print axioms Buffer498.evenShift
#print axioms Buffer498.waiting
#print axioms Buffer498.contrast
#print axioms Buffer498.distance
#print axioms Buffer498.threshold
