import Mathlib

/-! The per-attempt mean inequality, missing sign rule, and observational
    equivalence of two response laws on complementary assignments. -/
namespace FreshAssignment

noncomputable def mean (p q a b : ℝ) :=
    (p*(1+a) + (1-p)*(1-b) + q*(1-a) + (1-q)*(1+b))/2

theorem exact_mean (p q a b : ℝ) :
    mean p q a b = 1 + (a+b)*(p-q)/2 := by
  unfold mean
  ring

theorem null (p q a b : ℝ) (hp : p ≤ q) (h : 0 ≤ a+b) :
    mean p q a b ≤ 1 := by
  rw [exact_mean]
  have t := mul_nonpos_of_nonneg_of_nonpos h (sub_nonpos.mpr hp)
  linarith

/-- r and s are unconditional masses within each arm of erased favourable
    observations. Erasures of the less favourable sign cost nothing further. -/
theorem missing (p q a b r s : ℝ) (hp : p ≤ q) (h : 0 ≤ a+b)
    (hr : 0 ≤ r) (hs : 0 ≤ s) :
    mean (p-r) (q+s) a b ≤ 1 := by
  exact null _ _ _ _ (by linarith) h

def delayed (previousVacuum : Bool) := !previousVacuum
def immediate (nowVacuum : Bool) := nowVacuum

theorem equal_iff_switch (past now : Bool) :
    delayed past = immediate now ↔ past ≠ now := by
  cases past <;> cases now <;> decide

theorem first_disagreement {n : ℕ} (past now : Fin n → Bool) :
    (∃ i, delayed (past i) ≠ immediate (now i)) ↔ ∃ i, past i = now i := by
  simp only [ne_eq, equal_iff_switch, not_not]

end FreshAssignment

#print axioms FreshAssignment.exact_mean
#print axioms FreshAssignment.null
#print axioms FreshAssignment.missing
#print axioms FreshAssignment.equal_iff_switch
#print axioms FreshAssignment.first_disagreement
