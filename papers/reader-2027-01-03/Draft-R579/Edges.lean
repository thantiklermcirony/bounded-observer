import Mathlib

/-! Directional matrix consequences and the scalar obstruction to a common mass shell. -/
namespace MovingEdges
open Matrix
open scoped ComplexOrder
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

theorem square_test (A B : Mat) :
    (A+B)*(A+B) = (A-B)*(A-B) ↔ A*B+B*A = 0 := by
  have e : (A+B)*(A+B) - (A-B)*(A-B) = (2 : ℂ) • (A*B+B*A) := by
    rw [two_smul]
    noncomm_ring
  rw [← sub_eq_zero, e, smul_eq_zero]
  simp

theorem compressed_test (A B : Mat) :
    (1+B)*A*(1+B) = (1-B)*A*(1-B) ↔ A*B+B*A = 0 := by
  have e : (1+B)*A*(1+B) - (1-B)*A*(1-B) = (2 : ℂ) • (A*B+B*A) := by
    rw [two_smul]
    noncomm_ring
  rw [← sub_eq_zero, e, smul_eq_zero]
  simp

theorem calibrated (A B : Mat) (hs : B*B = 1)
    (hp : (1+B)*A*(1+B) = 0) (hm : (1-B)*A*(1-B) = 0) :
    (A+B)*(A+B) = A*A + 1 := by
  have hx := (compressed_test A B).mp (hp.trans hm.symm)
  calc
    _ = A*A+B*B+(A*B+B*A) := by noncomm_ring
    _ = _ := by rw [hx,hs,add_zero]

theorem phase_average (U : Mat) (hu : U.conjTranspose * U = 1)
    (z : ℂ) (hz : star z * z = 1) (hs : trace U = z * Fintype.card ι) :
    U = z • (1 : Mat) := by
  apply sub_eq_zero.mp
  apply trace_conjTranspose_mul_self_eq_zero_iff.mp
  rw [conjTranspose_sub,conjTranspose_smul,conjTranspose_one,sub_mul,mul_sub,mul_sub,
    hu, mul_smul_comm, mul_one, smul_mul_assoc, one_mul,
    smul_mul_assoc, one_mul, smul_smul, hz, one_smul]
  rw [trace_sub,trace_sub,trace_sub,trace_smul,trace_smul,trace_conjTranspose,hs,
    smul_eq_mul,smul_eq_mul,trace_one]
  simp only [star_mul',star_natCast]
  linear_combination -2 * (Fintype.card ι : ℂ) * hz

theorem finite_band (m r g s : ℝ) (hm : m > r) (hr : r ≥ 0)
    (hg : g > 0) (hs : s ≥ 0) :
    m^2+r^2 ≥ 2*Real.sqrt (m^2*r^2+g^2*s^2) ↔
      2*g*s ≤ m^2-r^2 := by
  have hu : m^2-r^2 > 0 := by nlinarith
  have hr2 := Real.sq_sqrt (show 0 ≤ m^2*r^2+g^2*s^2 by positivity)
  have sq : (m^2+r^2)^2-(2*Real.sqrt (m^2*r^2+g^2*s^2))^2 =
      (m^2-r^2)^2-(2*g*s)^2 := by linear_combination -4*hr2
  have ha : m^2+r^2 ≥ 0 := by positivity
  have hb : 2*Real.sqrt (m^2*r^2+g^2*s^2) ≥ 0 := by positivity
  have hc : 2*g*s ≥ 0 := by positivity
  rw [ge_iff_le, ← sq_le_sq₀ hb ha, ← sq_le_sq₀ hc hu.le]
  constructor <;> intro h <;> linarith

end MovingEdges
#print axioms MovingEdges.square_test
#print axioms MovingEdges.compressed_test
#print axioms MovingEdges.calibrated
#print axioms MovingEdges.phase_average
#print axioms MovingEdges.finite_band
