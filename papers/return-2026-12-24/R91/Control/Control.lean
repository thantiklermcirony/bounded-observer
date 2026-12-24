import Mathlib

namespace Inside91.Control
open Matrix

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem firstLink (U : Submodule ℝ V) (a r : V)
    (h : a + r ∈ U) (hf : -a + r ∈ U) : a ∈ U := by
  have h2 : (2 : ℝ) • a ∈ U := by
    convert U.sub_mem h hf using 1
    module
  exact (U.smul_mem_iff (by norm_num : (2 : ℝ) ≠ 0)).mp h2

theorem twoQuadratures (U : Submodule ℝ V) (a b : V) (c s : ℝ)
    (hc : c ≠ 1) (hs : s ≠ 0)
    (h : (c-1) • a + s • b ∈ U)
    (hh : (2*c^2-2) • a + (2*s*c) • b ∈ U) : a ∈ U ∧ b ∈ U := by
  have ha : (2*(c-1)) • a ∈ U := by
    convert U.sub_mem hh (U.smul_mem (2*c) h) using 1
    module
  have ha' := (U.smul_mem_iff (mul_ne_zero (by norm_num : (2:ℝ) ≠ 0)
    (sub_ne_zero.mpr hc))).mp ha
  have hb : s • b ∈ U := by
    convert U.sub_mem h (U.smul_mem (c-1) ha') using 1
    module
  exact ⟨ha', (U.smul_mem_iff hs).mp hb⟩

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
def rot (i j : ι) : Matrix ι ι ℂ := single i j 1 - single j i 1
def mix (i j : ι) : Matrix ι ι ℂ := single i j Complex.I + single j i Complex.I
def br (X Y : Matrix ι ι ℂ) := X * Y - Y * X

theorem nextRotation (i j k : ι) (h : i ≠ j) (g : j ≠ k) (f : i ≠ k) :
    br (rot i j) (rot j k) = rot i k := by
  simp [br, rot, mul_sub, sub_mul, single_mul_single_same,
    single_mul_single_of_ne _ _ _ _ h, single_mul_single_of_ne _ _ _ _ g,
    single_mul_single_of_ne _ _ _ _ f, single_mul_single_of_ne _ _ _ _ h.symm,
    single_mul_single_of_ne _ _ _ _ g.symm, single_mul_single_of_ne _ _ _ _ f.symm]

theorem nextMix (i j k : ι) (h : i ≠ j) (g : j ≠ k) (f : i ≠ k) :
    br (rot i j) (mix j k) = mix i k := by
  simp [br, rot, mix, mul_add, add_mul, mul_sub, sub_mul, single_mul_single_same,
    single_mul_single_of_ne _ _ _ _ h, single_mul_single_of_ne _ _ _ _ g,
    single_mul_single_of_ne _ _ _ _ f, single_mul_single_of_ne _ _ _ _ h.symm,
    single_mul_single_of_ne _ _ _ _ g.symm, single_mul_single_of_ne _ _ _ _ f.symm]

theorem diagonal (i j : ι) (h : i ≠ j) :
    br (rot i j) (mix i j) = (2 : ℝ) •
      (single i i Complex.I - single j j Complex.I) := by
  simp [br, rot, mix, mul_add, add_mul, mul_sub, sub_mul, single_mul_single_same,
    single_mul_single_of_ne _ _ _ _ h, single_mul_single_of_ne _ _ _ _ h.symm, two_smul]
  abel

theorem splitPair (z w : ℂ) (hz : star z = z) (hw : star w = w) :
    Complex.normSq (z + Complex.I * w) = Complex.normSq (z - Complex.I * w) := by
  have h : star (z + Complex.I * w) = z - Complex.I * w := by
    rw [star_add, star_mul, hz, hw, Complex.star_def, Complex.conj_I, mul_neg, mul_comm w, sub_eq_add_neg]
  rw [← h, Complex.star_def, Complex.normSq_conj]

end Inside91.Control
open Inside91.Control
#print axioms firstLink
#print axioms twoQuadratures
#print axioms nextRotation
#print axioms nextMix
#print axioms diagonal
#print axioms splitPair
