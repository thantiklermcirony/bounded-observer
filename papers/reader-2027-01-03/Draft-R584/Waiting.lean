import Mathlib

/-! First failure at j after j successful transitions. The top-left block
of stationarity is sufficient for the adjacent comparison. -/
open Matrix Finset
open scoped ComplexOrder
namespace Waiting
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

def read (X σ : M) : ℝ := (X * σ * X.conjTranspose).trace.re

omit [DecidableEq ι] in
theorem read_nonneg (X σ : M) (pos : σ.PosSemidef) : 0 ≤ read X σ := by
  exact (Complex.nonneg_iff.mp (pos.mul_mul_conjTranspose_same X).trace_nonneg).1

theorem add_branch (X A B σ : M) (r : ℝ)
    (eq : σ = A * σ * A.conjTranspose + (r:ℂ) • (B * σ * B.conjTranspose)) :
    read X σ = read (X*A) σ + r * read (X*B) σ := by
  unfold read
  conv_lhs => rw [eq]
  simp only [conjTranspose_mul, mul_add, add_mul, Matrix.mul_smul, Matrix.smul_mul,
     Matrix.trace_add, Matrix.trace_smul, smul_eq_mul, mul_assoc]
  simp

def first (K B σ : M) (j : ℕ) : ℝ := read (K * B^j) σ

theorem consecutive (A K B σ : M) (r : ℝ)
    (pos : σ.PosSemidef)
    (eq : σ = A * σ * A.conjTranspose + (r:ℂ) • (B * σ * B.conjTranspose)) (j : ℕ) :
    r * first K B σ (j+1) ≤ first K B σ j := by
  unfold first
  rw [pow_succ, ← mul_assoc, add_branch (K * B^j) A B σ r eq]
  exact le_add_of_nonneg_left (read_nonneg _ _ pos)

theorem sum_branches (X K B σ : M)
    (h : K.conjTranspose * K + B.conjTranspose * B = 1) :
    read (K*X) σ + read (B*X) σ = read X σ := by
  unfold read
  have hx (Y : M) : (Y * X * σ * (Y*X).conjTranspose).trace =
      (Y.conjTranspose * Y * (X*σ*X.conjTranspose)).trace := by
    rw [conjTranspose_mul, ← mul_assoc, Matrix.trace_mul_comm]
    simp only [mul_assoc]
  rw [hx, hx, ← Complex.add_re, ← Matrix.trace_add, ← add_mul, h, one_mul]

theorem telescope (K B σ : M)
    (h : K.conjTranspose * K + B.conjTranspose * B = 1) (n : ℕ) :
    ∑ j ∈ range n, first K B σ j = σ.trace.re - read (B^n) σ := by
  have e (j : ℕ) : first K B σ j = read (B^j) σ - read (B^(j+1)) σ := by
    rw [pow_succ', eq_sub_iff_add_eq]
    exact sum_branches _ _ _ _ h
  simp_rw [e]
  rw [sum_range_sub']
  simp [read]

theorem unit_mass (K B σ : M)
    (h : K.conjTranspose * K + B.conjTranspose * B = 1)
    (tr : σ.trace.re = 1) (n : ℕ) (last : B^n = 0) :
    ∑ j ∈ range n, first K B σ j = 1 := by
  rw [telescope K B σ h, tr, last]
  simp [read]

def weight (r : ℝ) (f : ℕ → ℝ) (i : ℕ) : ℝ := r^i * (f i - r * f (i+1))

theorem weights_nonneg (r : ℝ) (hr : 0 ≤ r) (f : ℕ → ℝ)
    (h : ∀ i, r * f (i+1) ≤ f i) (i : ℕ) : 0 ≤ weight r f i :=
  mul_nonneg (pow_nonneg hr i) (sub_nonneg.mpr (h i))

theorem recover (r : ℝ) (hr : 0 < r) (f : ℕ → ℝ) (j n : ℕ)
    (hj : j ≤ n) (hn : f n = 0) :
    (∑ i ∈ Ico j n, weight r f i) / r^j = f j := by
  have t := sum_Ico_sub (fun i => r^i * f i) hj
  have eq (i : ℕ) : weight r f i = -(r^(i+1) * f (i+1) - r^i * f i) := by
    unfold weight
    ring
  simp_rw [eq]
  rw [sum_neg_distrib, t, hn, mul_zero, zero_sub, neg_neg]
  exact mul_div_cancel_left₀ _ (pow_ne_zero _ hr.ne')

end Waiting
#print axioms Waiting.read_nonneg
#print axioms Waiting.add_branch
#print axioms Waiting.consecutive
#print axioms Waiting.sum_branches
#print axioms Waiting.telescope
#print axioms Waiting.unit_mass
#print axioms Waiting.weights_nonneg
#print axioms Waiting.recover
