import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Edge
open Real
noncomputable section

-- Arbitrary finite joint law. The index may contain a path, a guess,
-- and any additional classical labels. Independence is not required.
section Pairs
variable {ι : Type*} (I : Finset ι) (p : ι → ℝ) (correct : ι → Prop)
    [DecidablePred correct]

def error := ∑ i ∈ I, if correct i then 0 else p i

theorem errorRange (pos : ∀ i ∈ I, 0≤p i) (mass : ∑ i ∈ I, p i=1) :
    0≤error I p correct ∧ error I p correct≤1 := by
  unfold error
  constructor
  · apply Finset.sum_nonneg
    intro i hi
    split
    · exact le_rfl
    · exact pos i hi
  · rw [← mass]
    apply Finset.sum_le_sum
    intro i hi
    split
    · exact pos i hi
    · exact le_rfl

theorem weightedWitness (U L : ℝ) (score : ι → ℝ)
    (pos : ∀ i ∈ I, 0≤p i) (mass : ∑ i ∈ I, p i=1)
    (localBound : ∀ i ∈ I, (if correct i then U else L) ≤ score i) :
    (1-error I p correct)*U + error I p correct*L ≤ ∑ i ∈ I, p i*score i := by
  calc
    _ = (∑ i ∈ I, p i)*U + error I p correct*(L-U) := by rw [mass]; ring
    _ = ∑ i ∈ I, (p i*U+(if correct i then 0 else p i)*(L-U)) := by
      rw [Finset.sum_add_distrib,← Finset.sum_mul,← Finset.sum_mul]
      rfl
    _ = ∑ i ∈ I, p i*(if correct i then U else L) := by
      apply Finset.sum_congr rfl
      intro i _
      split <;> ring
    _ ≤ _ := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (localBound i hi) (pos i hi)

end Pairs

-- No sign assumption on the leftover coordinate D is needed.
theorem residual (a b v D : ℝ) (cap : (a+b)^2+2*v^2+D^2≤2) :
    D≤sqrt (2-(a+b)^2-2*v^2) := by
  calc
    D ≤ |D| := le_abs_self _
    _ = sqrt (D^2) := (Real.sqrt_sq_eq_abs D).symm
    _ ≤ _ := Real.sqrt_le_sqrt (by linarith only [cap])

theorem robustness (a b v D c U L e : ℝ) (sep : L<U)
    (witness : (1-e)*U+e*L ≤ c*v+D) (cap : (a+b)^2+2*v^2+D^2≤2) :
    (U-c*v-sqrt (2-(a+b)^2-2*v^2))/(U-L) ≤ e := by
  apply (div_le_iff₀ (sub_pos.mpr sep)).2
  linarith only [witness,residual a b v D cap]

theorem tetrahedral (q D c U L e : ℝ) (sep : L<U) (unit : 3*q^2=1)
    (witness : (1-e)*U+e*L ≤ c*q+D) (cap : (q+q)^2+2*q^2+D^2≤2) :
    D=0 ∧ (U-c*q)/(U-L) ≤ e := by
  have vanish : D=0 := by nlinarith only [unit,cap,sq_nonneg D]
  have bound := robustness q q q D c U L e sep witness cap
  have eq : 2-(q+q)^2-2*q^2=0 := by linarith only [unit]
  rw [eq,Real.sqrt_zero,sub_zero] at bound
  exact ⟨vanish,bound⟩

theorem pairedBound {ι : Type*} (I : Finset ι) (p score : ι → ℝ)
    (correct : ι → Prop) [DecidablePred correct] (a b v D c U L : ℝ)
    (pos : ∀ i ∈ I, 0≤p i) (mass : ∑ i ∈ I, p i=1)
    (localBound : ∀ i ∈ I, (if correct i then U else L)≤score i)
    (mean : (∑ i ∈ I, p i*score i)≤c*v+D)
    (sep : L<U) (cap : (a+b)^2+2*v^2+D^2≤2) :
    (U-c*v-sqrt (2-(a+b)^2-2*v^2))/(U-L) ≤ error I p correct :=
  robustness a b v D c U L _ sep
    ((weightedWitness I p correct U L score pos mass localBound).trans mean) cap

-- The exact derivative of the scalar supporting-line parameter.
def numerator (z : ℝ) := 1-cos z*cosh z+sin z*sinh z
def denominator (z : ℝ) := sin z*cosh z+cos z*sinh z
def ratio (z : ℝ) := numerator z / denominator z

theorem numeratorSlope (z : ℝ) :
    HasDerivAt numerator (2*sin z*cosh z) z := by
  have h := ((((Real.hasDerivAt_cos z).mul (Real.hasDerivAt_cosh z)).const_sub 1).add
    ((Real.hasDerivAt_sin z).mul (Real.hasDerivAt_sinh z)))
  convert h using 1 <;> first | rfl | ring

theorem denominatorSlope (z : ℝ) :
    HasDerivAt denominator (2*cos z*cosh z) z := by
  have h := ((Real.hasDerivAt_sin z).mul (Real.hasDerivAt_cosh z)).add
    ((Real.hasDerivAt_cos z).mul (Real.hasDerivAt_sinh z))
  convert h using 1 <;> first | rfl | ring

theorem ratioSlope (z : ℝ) (nz : denominator z≠0) :
    HasDerivAt ratio (2*cosh z*(cosh z-cos z)/(denominator z)^2) z := by
  have h := (numeratorSlope z).div (denominatorSlope z) nz
  convert h using 1 <;> try rfl
  apply congrArg (fun n : ℝ => n / (denominator z)^2)
  unfold numerator denominator
  linear_combination -2*(cosh z)^2*(Real.sin_sq_add_cos_sq z)

theorem strictlyRising (z : ℝ) (nz : denominator z≠0) : 0<deriv ratio z := by
  have active : z≠0 := by
    intro hz
    exact nz (by simp [denominator,hz])
  have larger : 1<cosh z := by
    have h := Real.cosh_lt_cosh.mpr (show |(0:ℝ)| < |z| by
      rw [abs_zero]; exact abs_pos.mpr active)
    rwa [Real.cosh_zero] at h
  rw [(ratioSlope z nz).deriv]
  exact div_pos (mul_pos (mul_pos (by norm_num) (Real.cosh_pos z))
    (sub_pos.mpr ((Real.cos_le_one z).trans_lt larger))) (sq_pos_of_ne_zero nz)

#print axioms errorRange
#print axioms weightedWitness
#print axioms residual
#print axioms robustness
#print axioms tetrahedral
#print axioms pairedBound
#print axioms numeratorSlope
#print axioms denominatorSlope
#print axioms ratioSlope
#print axioms strictlyRising

end
end Edge
