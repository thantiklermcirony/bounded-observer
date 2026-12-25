import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace PairCost
noncomputable section

/-- Any change of the pump count matches the opposite change on either arm. -/
theorem ledger (N k c E w u : ℝ) (balance : c+k=N) (res : E=w+u) :
    E*c+w*k+u*k=E*N := by
  rw [← balance, res]
  ring

/-- Resolving the two paths reads the relative sign whenever their counts differ. -/
theorem cross (r a s : ℝ) (link : a=s*r) : r*a=s*r^2 := by
  rw [link]
  ring

theorem uniqueRead (r a s t : ℝ) (diff : r ≠ 0)
    (p : a=s*r) (q : a=t*r) : s=t :=
  mul_right_cancel₀ diff (p.symm.trans q)

/-- The f factor is the amplitude remaining at pair number k. -/
theorem depletion (N k f : ℝ) (pos : 0 < N) (hk : 0 ≤ k) (fk : 0 ≤ f)
    (eq : f^2=1-k/N) : 0 ≤ 1-f ∧ 1-f ≤ k/N := by
  have h : 0 ≤ k/N := div_nonneg hk pos.le
  have b : 0 ≤ 1-f := by nlinarith [sq_nonneg (f-1)]
  exact ⟨b, by nlinarith [mul_nonneg fk b]⟩

theorem adjacent (N k f : ℝ) (pos : 0 < N) (hk : 0 ≤ k) (fk : 0 ≤ f)
    (eq : f^2=1-k/N) :
    (1-f)*(k+1) ≤ k*(k+1)/N := by
  have h := (depletion N k f pos hk fk eq).2
  calc
    _ ≤ (k/N)*(k+1) := mul_le_mul_of_nonneg_right h (by linarith)
    _ = _ := by ring

theorem moment (k : ℝ) (hk : 0 ≤ k) :
    k^2*(k+1)^2 ≤ (k+1)*(k+2)*(k+3)*(k+4) := by
  have h : 0 ≤ 8*k^3+34*k^2+50*k+24 := by positivity
  linarith

theorem factorial (k : ℝ) :
    (k+1)*(k+2)*(k+3)*(k+4) =
    k*(k-1)*(k-2)*(k-3)+16*k*(k-1)*(k-2)+72*k*(k-1)+96*k+24 := by ring

theorem thermal (m a b c : ℝ) (h2 : a ≤ 2*m^2) (h3 : b ≤ 6*m^3)
    (h4 : c ≤ 24*m^4) :
    c+16*b+72*a+96*m+24 ≤ 24*(1+m)^4 := by linarith

theorem tieFactor (m : ℝ) :
    (1+m)^2-m^2=1+2*m := by ring


/-- An actual cancellation in two independent thermal modes contributes extra mass. -/
theorem cancellation (p q u v : ℝ)
    (hu : 0 < u) (hv : 0 < v) : p*q < p*q+2*u*v := by
  have h : 0 < 2*u*v := by positivity
  linarith

end
end PairCost

#print axioms PairCost.ledger
#print axioms PairCost.cross
#print axioms PairCost.uniqueRead
#print axioms PairCost.depletion
#print axioms PairCost.adjacent
#print axioms PairCost.moment
#print axioms PairCost.factorial
#print axioms PairCost.thermal
#print axioms PairCost.tieFactor
#print axioms PairCost.cancellation
