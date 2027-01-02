import Mathlib
open Matrix
open scoped ComplexOrder

namespace ClockWeight
variable {ι : Type*} [Fintype ι]
local notation "M" => Matrix ι ι ℂ

theorem triangle (A B : M) (r : ℝ) :
    trace ((A - (r:ℂ) • B).conjTranspose*(A - (r:ℂ) • B)) =
    trace (A.conjTranspose*A) - (r:ℂ)*trace (A.conjTranspose*B) -
    (r:ℂ)*trace (B.conjTranspose*A) + (r:ℂ)^2*trace (B.conjTranspose*B) := by
  have t : ((r:ℂ) • B).conjTranspose = (r:ℂ) • B.conjTranspose := by simp
  rw [conjTranspose_sub,t,sub_mul,mul_sub,mul_sub]
  simp only [Matrix.mul_smul, Matrix.smul_mul, trace_sub, trace_smul, smul_eq_mul]
  ring

theorem cyclic (R G : M) (h : R.conjTranspose=R) :
    trace ((R*G).conjTranspose*(G*R))=trace ((G*R).conjTranspose*(R*G)) := by
  rw [conjTranspose_mul,conjTranspose_mul,h, ← mul_assoc,← mul_assoc,
    trace_mul_comm _ R]
  simp only [mul_assoc]

theorem three_readings (R G : M) (h : R.conjTranspose=R) (r : ℝ) :
    trace ((R*G).conjTranspose*(R*G)) - 2*(r:ℂ)*trace ((R*G).conjTranspose*(G*R)) +
    (r:ℂ)^2*trace ((G*R).conjTranspose*(G*R)) = 0 ↔ R*G=(r:ℂ) • (G*R) := by
  conv_rhs => rw [← sub_eq_zero, ← trace_conjTranspose_mul_self_eq_zero_iff]
  rw [triangle,
     ← cyclic R G h]
  ring_nf

theorem split (R G : M) (h : R.conjTranspose=R) (r : ℝ) :
    trace (R*R*(G*G.conjTranspose)) -
      2*(r:ℂ)*trace (R*G*R*G.conjTranspose) +
      (r:ℂ)^2*trace (R*R*(G.conjTranspose*G))=0 ↔ R*G=(r:ℂ) • (G*R) := by
  rw [← three_readings R G h r,conjTranspose_mul,conjTranspose_mul,h]
  have a : trace (G.conjTranspose * R * (R * G)) = trace (R*R*(G*G.conjTranspose)) := by
    rw [mul_assoc,trace_mul_comm G.conjTranspose]
    simp only [mul_assoc]
  have b : trace (G.conjTranspose * R * (G * R)) = trace (R*G*R*G.conjTranspose) := by
    rw [mul_assoc,trace_mul_comm G.conjTranspose]
    simp only [mul_assoc]
  have c : trace (R * G.conjTranspose * (G * R)) = trace (R*R*(G.conjTranspose*G)) := by
    rw [← mul_assoc,trace_mul_comm _ R]
    simp only [mul_assoc]
  rw [a,b,c]

end ClockWeight
#print axioms ClockWeight.triangle
#print axioms ClockWeight.cyclic
#print axioms ClockWeight.three_readings
#print axioms ClockWeight.split
