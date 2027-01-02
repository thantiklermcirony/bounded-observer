import Mathlib

/-! Algebra of the actual comparison map. No nilpotence assumption. -/
open Matrix Finset
namespace Embedding
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

theorem shift (σ B : M) (r : ℂ) (h : σ*B = r • (B*σ)) (n : ℕ) :
    σ*B^n = r^n • (B^n * σ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,pow_succ,← mul_assoc,ih,Matrix.smul_mul,mul_assoc,h,
       Matrix.mul_smul,smul_smul,← mul_assoc]

omit [DecidableEq ι] in
theorem reverse (σ B : M) (r : ℝ) (hσ : σ.conjTranspose = σ)
    (h : σ*B = (r:ℂ) • (B*σ)) : B.conjTranspose * σ = (r:ℂ) • (σ*B.conjTranspose) := by
  simpa [hσ] using congrArg Matrix.conjTranspose h

theorem reversePow (σ B : M) (r : ℂ)
    (h : B * σ = r • (σ * B)) (n : ℕ) :
    B^n*σ = r^n • (σ * B^n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,pow_succ,mul_assoc,h,Matrix.mul_smul,← mul_assoc,ih,
       Matrix.smul_mul,smul_smul,mul_assoc,mul_comm r]

theorem row (σ B : M) (r : ℝ) (hr : 0 < r) (hσ : σ.conjTranspose = σ)
    (h : σ*B = (r:ℂ) • (B*σ)) (j : ℕ) :
    ((r:ℂ)^j)⁻¹ • (B.conjTranspose^j * (σ*(1-B.conjTranspose*B)) * B^j)
    = σ * (B.conjTranspose^j * B^j) - σ * (B.conjTranspose^(j+1) * B^(j+1)) := by
  have nz : (r:ℂ) ≠ 0 := by exact_mod_cast hr.ne'
  rw [← mul_assoc,reversePow σ _ _ (reverse σ B r hσ h),Matrix.smul_mul,Matrix.smul_mul,
      inv_smul_smul₀ (pow_ne_zero _ nz),pow_succ B.conjTranspose,pow_succ' B]
  simp only [mul_sub, sub_mul, mul_one, mul_assoc]

theorem comparison (σ B : M) (r : ℝ) (hr : 0 < r) (hσ : σ.conjTranspose = σ)
    (h : σ*B = (r:ℂ) • (B*σ)) (n : ℕ) :
    ∑ j ∈ range n, ((r:ℂ)^j)⁻¹ • (B.conjTranspose^j * (σ*(1-B.conjTranspose*B)) * B^j)
      = σ * (1 - B.conjTranspose^n * B^n) := by
  simp_rw [row σ B r hr hσ h]
  rw [sum_range_sub' (fun j => σ * (B.conjTranspose^j * B^j))]
  simp [mul_sub]

theorem mixed (σ B L : M) (r : ℝ) (hσ : σ.conjTranspose = σ)
    (h : σ*B = (r:ℂ) • (B*σ)) (hl : L*σ=σ*L)
    (i j : ℕ) (hne : (r:ℂ)^i ≠ (r:ℂ)^j) :
    (B.conjTranspose^i * (σ*L) * B^j).trace = 0 := by
  have a : B.conjTranspose^i * (σ * L) * B^j =
      (r:ℂ)^i • (σ * (B.conjTranspose^i * L * B^j)) := by
    rw [← mul_assoc,reversePow σ _ _ (reverse σ B r hσ h)]
    simp only [Matrix.smul_mul, mul_assoc]
  have b : B.conjTranspose^i * (σ * L) * B^j =
      (r:ℂ)^j • ((B.conjTranspose^i * L * B^j) * σ) := by
    rw [← hl]
    simp only [mul_assoc,shift σ B _ h, Matrix.mul_smul]
  have t := congrArg Matrix.trace (a.symm.trans b)
  simp only [Matrix.trace_smul, smul_eq_mul] at t
  rw [Matrix.trace_mul_comm σ] at t
  rw [b,Matrix.trace_smul,smul_eq_mul]
  have z := (mul_eq_zero.mp (show ((r:ℂ)^i-(r:ℂ)^j) * ((B.conjTranspose^i * L * B^j) * σ).trace = 0 by
     rw [sub_mul,t,sub_self])).resolve_left (sub_ne_zero.mpr hne)
  rw [z,mul_zero]

end Embedding
#print axioms Embedding.shift
#print axioms Embedding.reverse
#print axioms Embedding.reversePow
#print axioms Embedding.row
#print axioms Embedding.comparison
#print axioms Embedding.mixed
