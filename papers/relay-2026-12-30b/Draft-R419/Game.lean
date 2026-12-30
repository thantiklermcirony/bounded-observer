import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Game419

open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Read the complex output space as a real inner product space. -/
theorem signs (a b c d : E) :
    2*(‖(1/2:ℝ) • ((a+b)+(c+d))‖^2 + ‖(1/2:ℝ) • ((a+b)-(c+d))‖^2) =
    ‖a+b‖^2 + ‖c+d‖^2 := by
  rw [norm_smul, norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0:ℝ)<1/2),
    mul_pow, mul_pow, norm_add_sq_real (a+b), norm_sub_sq_real (a+b)]
  ring

theorem remainder (a b : E) :
    ‖a+b‖^2 + ‖a-b‖^2 = 2*(‖a‖^2 + ‖b‖^2) := by
  rw [norm_add_sq_real, norm_sub_sq_real]
  ring

theorem pairBudget (a b c d : E) :
    2*(‖(1/2:ℝ) • ((a+b)+(c+d))‖^2 + ‖(1/2:ℝ) • ((a+b)-(c+d))‖^2) +
    ‖a-b‖^2 + ‖c-d‖^2 = 2*(‖a‖^2 + ‖b‖^2 + ‖c‖^2 + ‖d‖^2) := by
  rw [signs]
  linarith [remainder a b, remainder c d]

/-- x,y,z are the sums of the two sign returns for each unordered pair.
    t,u,v are the two directional transfer probabilities added per pair. -/
theorem shared (a b c x y z t u v : ℝ)
    (xy : x ≤ a+b+t) (yz : y ≤ b+c+u) (zx : z ≤ c+a+v)
    (capacity : a+b+c+t+u+v ≤ 3) :
    (x+y+z + (3-a-b-c))/9 ≤ 2/3 := by
  linarith

theorem loss (a b x t : ℝ) (pair : x ≤ a+b+t) (mass : a+b+t ≤ 2) :
    2-t ≤ a+b+2*(2-x) := by
  linarith

theorem trials : (2/3:ℝ)^12 < 1/100 := by norm_num

noncomputable def signedReturns (a b c d : E) : ℝ :=
  ‖(1/2:ℝ) • ((a+b)+(c+d))‖^2 + ‖(1/2:ℝ) • ((a+b)-(c+d))‖^2

noncomputable def score (a b c ij ji jk kj ki ik : E) : ℝ :=
  (3 - ‖a‖^2 - ‖b‖^2 - ‖c‖^2 +
    signedReturns a b ij ji + signedReturns b c jk kj + signedReturns c a ki ik)/9

theorem deficit (a b c ij ji jk kj ki ik : E) (leak : ℝ)
    (total : ‖a‖^2+‖b‖^2+‖c‖^2+‖ij‖^2+‖ji‖^2+‖jk‖^2+‖kj‖^2+‖ki‖^2+‖ik‖^2+leak=3) :
    6-9*score a b c ij ji jk kj ki ik = leak +
    (‖a-b‖^2+‖b-c‖^2+‖c-a‖^2+‖ij-ji‖^2+‖jk-kj‖^2+‖ki-ik‖^2)/2 := by
  unfold score signedReturns
  linarith only [total,pairBudget a b ij ji,pairBudget b c jk kj,pairBudget c a ki ik]

theorem ceiling (a b c ij ji jk kj ki ik : E) (leak : ℝ)
    (nonnegative : 0 ≤ leak)
    (total : ‖a‖^2+‖b‖^2+‖c‖^2+‖ij‖^2+‖ji‖^2+‖jk‖^2+‖kj‖^2+‖ki‖^2+‖ik‖^2+leak=3) :
    score a b c ij ji jk kj ki ik ≤ 2/3 := by
  linarith only [deficit a b c ij ji jk kj ki ik leak total, nonnegative,
    sq_nonneg ‖a-b‖,sq_nonneg ‖b-c‖,sq_nonneg ‖c-a‖,
    sq_nonneg ‖ij-ji‖,sq_nonneg ‖jk-kj‖,sq_nonneg ‖ki-ik‖]

theorem achieved (z : E) (unit : ‖z‖ = 1) :
    score z z z 0 0 0 0 0 0 = 2/3 := by
  have h := deficit z z z 0 0 0 0 0 0 0 (by simp [unit]; norm_num)
  simp only [sub_self, norm_zero] at h
  linarith only [h]

end Game419

#print axioms Game419.signs
#print axioms Game419.remainder
#print axioms Game419.pairBudget
#print axioms Game419.shared
#print axioms Game419.loss
#print axioms Game419.trials
#print axioms Game419.deficit
#print axioms Game419.ceiling
#print axioms Game419.achieved
