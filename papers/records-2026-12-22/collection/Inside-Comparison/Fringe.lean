import Evidence
import Peaks
noncomputable section
open Matrix Motion Evidence
namespace Fringe

def darkRate (n m : ℕ) : ℝ := (1-overlap n m)/2

theorem scale {K X : Type*} [Fintype K] [Fintype X]
    (a : ℝ) (L : Matrix K X ℂ) :
    mass ((a:ℂ) • L) = a^2 * mass L := by
  simp only [mass,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,
    Complex.star_def,Complex.conj_ofReal,smul_smul,trace_smul,smul_eq_mul]
  rw [← sq,← Complex.ofReal_pow,Complex.re_ofReal_mul]

theorem rate {K X : Type*} [Fintype K] [Fintype X]
    {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (L R : Matrix K X ℂ)
    (h : (n:ℂ) • L = (m:ℂ) • R) :
    mass (L-R) / 2 = darkRate n m * (mass L + mass R) := by
  have e : (m:ℂ) • (L-R) = (((m:ℝ)-n:ℝ):ℂ) • L := by
    rw [smul_sub,← h,Complex.ofReal_sub,Complex.ofReal_natCast,Complex.ofReal_natCast,sub_smul]
  have d := congrArg mass e
  rw [mass_scale,scale,Evidence.read hn L R h] at d
  unfold darkRate overlap
  unfold fraction at d
  have z : 0 < (n:ℝ)^2+(m:ℝ)^2 := by positivity
  apply mul_left_cancel₀ (show (m:ℝ)^2 ≠ 0 by positivity)
  field_simp at d ⊢
  linarith

theorem onset {n m : ℕ} (hn : 0 < n) (hm : 0 < m) (r : ℕ) (hr : 0 < r) :
    Peaks.mix ((m:ℝ)^2) ((n:ℝ)^2) (2*r) r < Peaks.mix ((m:ℝ)^2) ((n:ℝ)^2) (2*r) (r+1) ↔
      1 < (2*(r:ℝ)+1)*(4 * darkRate n m * (1-darkRate n m)) := by
  have z : ((m:ℝ)^2-(n:ℝ)^2)/((m:ℝ)^2+(n:ℝ)^2) = bias n m := by
    rw [bias,fraction,add_comm ((m:ℝ)^2)]
    field_simp
    ring
  have t : 4 * darkRate n m * (1-darkRate n m) = (bias n m)^2 := by
    unfold darkRate
    linear_combination -(unity hn hm)
  rw [Peaks.correlation _ _ (by positivity) (by positivity) r hr,t,z]

end Fringe

#print axioms Fringe.scale
#print axioms Fringe.rate
#print axioms Fringe.onset
