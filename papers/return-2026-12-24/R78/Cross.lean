import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- The measured quantities are real. The phase branch, the thermal extraction
and control of both instruments are hypotheses, explained in README.md. -/
namespace JointGain

def response (g : ℝ) := g * (1 + g^2)

theorem ordered {x y : ℝ} (h : x < y) : response x < response y := by
  have hq : 0 < 1 + x^2 + x*y + y^2 := by
    nlinarith [sq_nonneg (x+y), sq_nonneg x, sq_nonneg y]
  unfold response
  nlinarith [mul_pos (sub_pos.mpr h) hq]

theorem joint_iff (d b p : ℝ) (hb : 0 < b) :
    d * p * (p^2 + 4*b^2) = 256*b^3 ↔
    ∃ g : ℝ, d * response g = 32 ∧ p = 2*b*g := by
  constructor
  · intro h
    have hn : b ≠ 0 := ne_of_gt hb
    refine ⟨p/(2*b), ?_, ?_⟩
    · unfold response
      field_simp
      nlinarith only [h]
    · field_simp
  · rintro ⟨g, h, rfl⟩
    unfold response at h
    nlinarith only [congrArg (fun z : ℝ => 8*b^3*z) h]

theorem thermal_window (d g : ℝ) (low : 15.79 ≤ d) (high : d ≤ 16.21)
    (model : d * response g = 32) : 0.993 < g ∧ g < 1.007 := by
  have pos : 0 < d := by linarith
  have lo : response 0.993 < response g := by
    apply lt_of_mul_lt_mul_left _ (le_of_lt pos)
    rw [model]
    unfold response
    linarith
  have hi : response g < response 1.007 := by
    apply lt_of_mul_lt_mul_left _ (le_of_lt pos)
    rw [model]
    unfold response
    linarith
  constructor
  · by_contra h
    rcases (not_lt.mp h).eq_or_lt with h'|h'
    · exact (ne_of_lt lo) (congrArg response h'.symm)
    · exact (not_lt_of_ge (le_of_lt lo)) (ordered h')
  · by_contra h
    rcases (not_lt.mp h).eq_or_lt with h'|h'
    · exact (ne_of_lt hi) (congrArg response h'.symm)
    · exact (not_lt_of_ge (le_of_lt hi)) (ordered h')

theorem forecast (d b g p : ℝ) (low : 15.79 ≤ d) (high : d ≤ 16.21)
    (model : d * response g = 32) (bl : 0.690 ≤ b) (bh : b ≤ 0.697)
    (el : -0.000503 ≤ p-2*b*g) (eh : p-2*b*g ≤ 0.000503) :
    1.369837 < p ∧ p < 1.404261 := by
  obtain ⟨gl,gh⟩ := thermal_window d g low high model
  have bp : 0 < b := by linarith
  constructor
  · nlinarith [mul_lt_mul_of_pos_left gl bp]
  · nlinarith [mul_lt_mul_of_pos_left gh bp]

theorem hidden_gain (b : ℝ) :
    16 * response (2 * (1/2)) = 32 ∧ 2*b*(2-1) = 2*b*(1-0) := by
  unfold response
  constructor <;> ring

end JointGain
#print axioms JointGain.ordered
#print axioms JointGain.joint_iff
#print axioms JointGain.thermal_window
#print axioms JointGain.forecast
#print axioms JointGain.hidden_gain
