import Mathlib

/- A unitary walk U and a Hermitian local involution M. No lattice choice here. -/
noncomputable section
open Matrix Complex
open scoped Matrix ComplexOrder
namespace RestStep
variable {n : Type*} [Fintype n] [DecidableEq n]

def step (a b : ℝ) (U M : Matrix n n ℂ) : Matrix n n ℂ :=
  (a : ℂ) • U + ((b : ℂ) * I) • M

omit [Fintype n] [DecidableEq n] in
theorem adj (a b : ℝ) (U M : Matrix n n ℂ) (hm : Mᴴ = M) :
    (step a b U M)ᴴ = (a : ℂ) • Uᴴ - ((b : ℂ) * I) • M := by
  simp [step,hm,sub_eq_add_neg]

omit [Fintype n] [DecidableEq n] in
theorem cosine (a b : ℝ) (U M : Matrix n n ℂ) (hm : Mᴴ = M) :
    step a b U M + (step a b U M)ᴴ = (a : ℂ) • (U+Uᴴ) := by
  rw [adj a b U M hm,smul_add]
  unfold step
  abel

theorem identity (a b : ℝ) (U M : Matrix n n ℂ)
    (hs : a^2 + b^2 = 1) (hu : Uᴴ * U = 1) (hm : Mᴴ = M) (hi : M*M = 1) :
    (step a b U M)ᴴ * step a b U M =
    1 + ((a : ℂ) * ((b : ℂ) * I)) • (Uᴴ * M - M * U) := by
  have hn : (a : ℂ)*(a : ℂ) - ((b : ℂ)*I)*((b : ℂ)*I) = 1 := by
    rw [show ((b : ℂ)*I)*((b : ℂ)*I) = (b:ℂ)^2 * (I*I) by ring, I_mul_I]
    have h : (a : ℂ)^2 + (b : ℂ)^2 = 1 := by exact_mod_cast hs
    linear_combination h
  rw [adj a b U M hm]
  unfold step
  simp only [sub_mul, mul_add, Matrix.smul_mul, Matrix.mul_smul, smul_smul, hu, hi]
  rw [mul_comm ((b : ℂ) * I) (a : ℂ),smul_sub]
  have ht : ((a : ℂ)*(a : ℂ)) • (1 : Matrix n n ℂ) -
      (((b : ℂ)*I)*((b : ℂ)*I)) • (1 : Matrix n n ℂ) = 1 := by
    rw [← sub_smul,hn,one_smul]
  conv_rhs => rw [← ht]
  abel

theorem forced (a b : ℝ) (U M : Matrix n n ℂ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hs : a^2 + b^2 = 1)
    (hu : Uᴴ * U = 1) (hm : Mᴴ = M) (hi : M*M = 1) :
    (step a b U M)ᴴ * step a b U M = 1 ↔ Uᴴ*M = M*U := by
  have hn : ((a : ℂ) * ((b : ℂ) * I)) ≠ 0 := by
    exact mul_ne_zero (by exact_mod_cast ha) (mul_ne_zero (by exact_mod_cast hb) I_ne_zero)
  rw [identity a b U M hs hu hm hi]
  simp [hn,sub_eq_zero]

theorem commute (U M : Matrix n n ℂ) (he : Uᴴ * M = M * U) (hi : M*M = 1) :
    M * (U+Uᴴ) = (U+Uᴴ) * M := by
  have h : M*Uᴴ = U*M := by
    calc
      M*Uᴴ = M * (Uᴴ * M) * M := by rw [Matrix.mul_assoc,Matrix.mul_assoc,hi,mul_one]
      _ = U*M := by rw [he,← Matrix.mul_assoc,hi,one_mul]
  rw [mul_add,add_mul,h,he,add_comm]

omit [DecidableEq n] in
theorem records (a b : ℝ) (U M T : Matrix n n ℂ) (hu : T*U=U*T) (hm : T*M=M*T) :
    T * step a b U M = step a b U M * T := by
  simp only [step,mul_add,add_mul,Matrix.mul_smul,Matrix.smul_mul,hu,hm]

/-- The unscaled two-path identity residual in a stationary launch block.
Here M is the on-site unitary after dividing out the common factor i b. -/
def miss (M : Matrix n n ℂ) := 1 + 1 - M*M - Mᴴ*Mᴴ

theorem miss_sq (M : Matrix n n ℂ) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1) :
    miss M = (M-Mᴴ)ᴴ * (M-Mᴴ) := by
  rw [conjTranspose_sub,conjTranspose_conjTranspose,sub_mul,mul_sub,mul_sub,h,k]
  unfold miss
  abel

theorem saturation (M : Matrix n n ℂ) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1) :
    (miss M).trace = 0 ↔ Mᴴ = M := by
  rw [miss_sq M h k,trace_conjTranspose_mul_self_eq_zero_iff,sub_eq_zero,eq_comm]

theorem from_two (a b : ℝ) (U M : Matrix n n ℂ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hs : a^2 + b^2 = 1)
    (hu : Uᴴ * U = 1) (h : Mᴴ*M = 1) (k : M*Mᴴ = 1)
    (hw : (step a b U M)ᴴ * step a b U M = 1)
    (hc : (miss M).trace = 0) :
    M*M = 1 ∧ Uᴴ*M = M*U ∧
    step a b U M + (step a b U M)ᴴ = (a : ℂ) • (U+Uᴴ) := by
  have hm := (saturation M h k).mp hc
  rw [hm] at h
  exact ⟨h,(forced a b U M ha hb hs hu hm h).mp hw,cosine a b U M hm⟩

def cosineSteps (T : Matrix n n ℂ) : ℕ → Matrix n n ℂ
  | 0 => 1 + 1
  | 1 => T
  | m+2 => cosineSteps T (m+1) * T - cosineSteps T m

theorem recurrence (W : Matrix n n ℂ) (h : Wᴴ * W = 1) (k : W * Wᴴ = 1)
    (n : ℕ) : W^n + (Wᴴ)^n = cosineSteps (W + Wᴴ) n := by
  induction n using Nat.twoStepInduction with
  | zero => simp [cosineSteps]
  | one => simp [cosineSteps]
  | more n h0 h1 =>
    rw [cosineSteps,← h0,← h1,add_mul,mul_add,mul_add,← pow_succ W,← pow_succ Wᴴ,
      pow_succ W n,pow_succ Wᴴ n,Matrix.mul_assoc,Matrix.mul_assoc,k,h,mul_one,mul_one]
    abel

theorem all_ticks (a b : ℝ) (U M : Matrix n n ℂ)
    (h : Mᴴ*M = 1) (k : M*Mᴴ = 1)
    (hw : (step a b U M)ᴴ * step a b U M = 1)
    (hk : step a b U M * (step a b U M)ᴴ = 1)
    (hc : (miss M).trace = 0) (n : ℕ) :
    (step a b U M)^n + ((step a b U M)ᴴ)^n =
      cosineSteps ((a : ℂ) • (U+Uᴴ)) n := by
  rw [recurrence _ hw hk,cosine a b U M ((saturation M h k).mp hc)]

end RestStep
end
#print axioms RestStep.adj
#print axioms RestStep.cosine
#print axioms RestStep.identity
#print axioms RestStep.forced
#print axioms RestStep.commute
#print axioms RestStep.records

#print axioms RestStep.miss_sq
#print axioms RestStep.saturation
#print axioms RestStep.from_two
#print axioms RestStep.recurrence
#print axioms RestStep.all_ticks
