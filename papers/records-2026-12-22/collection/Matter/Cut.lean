import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-!
Small signed orbit cuts in the enumeration order of orbit.py.
The list of orbits, their costs and the restriction equations are inputs.
All multiplicities are integers, and both cost cutoffs are strict.
-/

namespace OrbitCut

def cost4 (a b c d e f : ℤ) : ℤ :=
  |a| + 4*|b| + 11*|c| + 9*|d| + 19*|e| + 16*|f|

def cost5 (a b c d e f g h : ℤ) : ℤ :=
  |a| + 3*|b| + 4*|c| + 16*|d| + 12*|e| + 21*|f| + 9*|g| + 16*|h|

/-- At four slots even a signed multiplicity of two exceeds the budget. -/
theorem four {a b c d e f : ℤ} (ha : a+c-e = 0) (hb : b+c+e = 0)
    (hd : d = 0) (he : e = 0) (hf : f = 0) (cut : cost4 a b c d e f < 22) :
    |a| ≤ 1 ∧ |b| ≤ 1 ∧ |c| ≤ 1 ∧ |d| ≤ 1 ∧ |e| ≤ 1 ∧ |f| ≤ 1 := by
  have aeq : a = -c := by omega
  have beq : b = -c := by omega
  simp only [cost4, aeq, beq, hd, he, hf, abs_neg, abs_zero] at cut ⊢
  omega

/-- At five slots the two coupled high-cost coefficients must both vanish.
The remaining cost is exactly 4|a| + 16|c|. -/
theorem five_reduce {a b c d e f g h : ℤ} (hab : a+b+d = 0) (hcd : c+d+e = 0)
    (hdf : d+f = 0) (hg : g = 0) (hh : h = 0)
    (cut : cost5 a b c d e f g h < 22) :
    a = -b ∧ c = -e ∧ d = 0 ∧ f = 0 ∧ cost5 a b c d e f g h = 4*|a| + 16*|c| := by
  have df : f = -d := by omega
  have hd : d = 0 := by
    rw [cost5, df, abs_neg] at cut
    have u : |d| ≤ 0 := by
      linarith only [cut, abs_nonneg a, abs_nonneg b, abs_nonneg c,
        abs_nonneg e, abs_nonneg g, abs_nonneg h]
    exact abs_nonpos_iff.mp u
  have hf : f = 0 := by omega
  have hb : b = -a := by omega
  have he : e = -c := by omega
  refine ⟨by omega, by omega, hd, hf, ?_⟩
  simp only [cost5, hb, hd, he, hf, hg, hh, abs_neg, abs_zero]
  omega

/-- If any coefficient has magnitude at least three, the only possibility
is the first two signed orbits with equal and opposite multiplicities. -/
theorem five {a b c d e f g h : ℤ} (hab : a+b+d = 0) (hcd : c+d+e = 0)
    (hdf : d+f = 0) (hg : g = 0) (hh : h = 0)
    (cut : cost5 a b c d e f g h < 22)
    (large : 3 ≤ |a| ∨ 3 ≤ |b| ∨ 3 ≤ |c| ∨ 3 ≤ |d| ∨
      3 ≤ |e| ∨ 3 ≤ |f| ∨ 3 ≤ |g| ∨ 3 ≤ |h|) :
    a = -b ∧ 3 ≤ |a| ∧ |a| ≤ 5 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧
      f = 0 ∧ g = 0 ∧ h = 0 := by
  obtain ⟨ha,hc,hd,hf,eq⟩ := five_reduce hab hcd hdf hg hh cut
  rw [eq] at cut
  have hb : b = -a := by omega
  have he : e = -c := by omega
  simp only [hb, he, hd, hf, hg, hh, abs_zero, abs_neg] at large
  have h₁ := abs_nonneg a
  have h₂ := abs_nonneg c
  have hc0 : c = 0 := abs_eq_zero.mp (by omega)
  exact ⟨ha, by omega, by omega, hc0, hd, by omega, hf, hg, hh⟩

/-- Each surviving signed multiplicity attains the cut with these two orbits. -/
theorem five_witness (a : ℤ) (lo : 3 ≤ |a|) (hi : |a| ≤ 5) :
    a + (-a) + 0 = 0 ∧ 3 ≤ |-a| ∧
      cost5 a (-a) 0 0 0 0 0 0 = 4*|a| ∧ cost5 a (-a) 0 0 0 0 0 0 < 22 := by
  simp only [cost5, abs_neg, abs_zero]
  omega

/-- Three complete binary families exceed the strict budget for all L ≥ 7. -/
theorem tail {L : ℕ} (hL : 7 ≤ L) : 11*L ≤ 6*2^(L-3) := by
  induction L, hL using Nat.le_induction with
  | base => decide
  | succ L hL ih =>
    rw [show L+1-3 = L-3+1 by omega, pow_succ]
    omega

/-- A pair of costs each at least 7L/2 exceeds the budget. -/
theorem two_large {L : ℝ} (hL : 6 ≤ L) :
    11*L/2 < 2*L*(7/2) := by linarith

/-- The mixed pair already reaches the strict cutoff. -/
theorem mixed {L : ℝ} (hL : 6 ≤ L) :
    11*L/2 ≤ 4*(L-2) + 7*L/2 := by linarith

end OrbitCut

#print axioms OrbitCut.four
#print axioms OrbitCut.five_reduce
#print axioms OrbitCut.five
#print axioms OrbitCut.five_witness
#print axioms OrbitCut.tail
#print axioms OrbitCut.two_large
#print axioms OrbitCut.mixed

