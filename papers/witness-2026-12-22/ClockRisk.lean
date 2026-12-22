import EchoMean
import PhaseBudget
noncomputable section
open Matrix Real WordClock ClockFrame WeightTest PhaseBudget
namespace ClockRisk

variable {n : ℕ} {p q H : Fin n → ℝ} {c d : ℝ} {U : Mat n}

def agrees (p q : Fin n → ℝ) (U : Mat n) :=
  U * diagonal (fun i => (cost p i : ℂ)) = diagonal (fun j => (cost q j : ℂ)) * U

theorem exactTest (hp : ∀ i, 0 < p i) :
    mismatch p q U = 0 ↔ agrees p q U := by
  rw [detect hp]
  constructor
  · intro h
    ext j i
    rw [Matrix.mul_diagonal,Matrix.diagonal_mul]
    by_cases a : U j i = 0
    · simp [a]
    · rw [h i j a,mul_comm]
  · intro h i j nz
    have e := congrArg (fun X : Mat n => X j i) h
    simp only [Matrix.mul_diagonal,Matrix.diagonal_mul] at e
    rw [mul_comm (U j i)] at e
    exact Complex.ofReal_injective (mul_right_cancel₀ nz e)

/-- Compare actual and predicted steps in the same apparatus coordinates.
    The physical zero of energy is a common phase. -/
def trial (q : Fin n → ℝ) (U : Mat n) (c d t : ℝ) : Mat n :=
  phase 1 t d • (step (cost q) (c*t) * U)

def risk (p H q : Fin n → ℝ) (U : Mat n) (c d t : ℝ) : ℝ :=
  ∑ i, ∑ j, p i * ‖(U * step H t - trial q U c d t) j i‖^2

theorem split (law : ∀ i, H i = d - c*log (p i)) (t : ℝ) (i : Fin n) :
    phase 1 t (H i) = phase 1 t d * phase 1 (c*t) (cost p i) := by
  rw [law,cost,phase,phase,phase,← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem entry (law : ∀ i, H i = d - c*log (p i)) (t : ℝ) (i j : Fin n) :
    (U * step H t - trial q U c d t) j i =
    phase 1 t d * U j i *
      (phase 1 (c*t) (cost p i) - phase 1 (c*t) (cost q j)) := by
  rw [Matrix.sub_apply,step,Matrix.mul_diagonal,trial,Matrix.smul_apply,smul_eq_mul,
    step,Matrix.diagonal_mul,split law]
  ring

theorem predicts (hp : ∀ i, 0 < p i) (law : ∀ i, H i = d - c*log (p i))
    (z : mismatch p q U = 0) (t : ℝ) : U * step H t = trial q U c d t := by
  apply sub_eq_zero.mp
  ext j i
  rw [entry law, Matrix.zero_apply]
  by_cases a : U j i = 0
  · simp [a]
  · rw [(detect hp).mp z i j a, sub_self,mul_zero]

theorem stable (hp : ∀ i, 0 < p i) (law : ∀ i, H i = d - c*log (p i)) (t : ℝ) :
    risk p H q U c d t ≤ factor (c*t) * mismatch p q U := by
  simp only [risk,mismatch,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  apply Finset.sum_le_sum
  intro j _
  rw [entry law,norm_mul,norm_mul,normPhase,one_mul,mul_pow,← mul_assoc]
  rw [mul_left_comm (factor _),w]
  exact mul_le_mul_of_nonneg_left (phaseBound _ _ _)
    (mul_nonneg (hp i).le (sq_nonneg _))

end ClockRisk

#print axioms ClockRisk.exactTest
#print axioms ClockRisk.split
#print axioms ClockRisk.entry
#print axioms ClockRisk.predicts
#print axioms ClockRisk.stable
