import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Triples
open Real
noncomputable section

theorem level {x z : ℝ} (h : cosh z = cosh x + sinh x ^ 2) :
    cosh x + cosh x + cosh (2*x) = cosh 0 + cosh z + cosh z := by
  rw [show 2*x = x+x by ring, cosh_add, cosh_zero]
  nlinarith [cosh_sq_sub_sinh_sq x]

theorem pair {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (h : cosh x = cosh y) :
    x = y := by
  have a : sinh x = sinh y := by
    have b := cosh_sq_sub_sinh_sq x
    rw [h] at b
    have p := sinh_nonneg_iff.mpr hx
    have q := sinh_nonneg_iff.mpr hy
    nlinarith [cosh_sq_sub_sinh_sq y]
  exact sinh_strictMono.injective a

-- Odd powers of the slope are irrational.
theorem odd {n : ℕ} (hn : Odd n) :
    (2:ℝ) + 2^n ≠ 2 * (√3)^n := by
  have r : Irrational (√3) := by
    simpa using Nat.prime_three.irrational_sqrt
  obtain ⟨k,rfl⟩ := hn
  intro he
  rw [pow_succ (√3), pow_mul (√3), Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)] at he
  have h : (√3 : ℝ) = ((2 + 2^(2*k+1) : ℚ) / (2*3^k) : ℚ) := by
    push_cast
    apply (eq_div_iff (by positivity : (2:ℝ)*3^k ≠ 0)).mpr
    rw [he]
    ring
  exact r ⟨_,h.symm⟩

theorem leading {n : ℕ} (hn : Odd n) {b : ℝ} (hb : b ≠ 0) :
    b * (2 + 2^n - 2 * (√3)^n) ≠ 0 :=
  mul_ne_zero hb (sub_ne_zero.mpr (odd hn))

theorem hyper (a b : ℝ) : cosh (2*a)+cosh (2*b)+cosh (2*(a+b))+1 =
    4*cosh a*cosh b*cosh (a+b) := by
  have du (x : ℝ) : cosh (2*x) = 2*cosh x^2-1 := by
    rw [show 2*x = x+x by ring, cosh_add]
    nlinarith [cosh_sq_sub_sinh_sq x]
  rw [du,du,du,cosh_add]
  have hx : sinh a ^ 2 = cosh a ^ 2 - 1 := by linarith [cosh_sq_sub_sinh_sq a]
  have hy : sinh b ^ 2 = cosh b ^ 2 - 1 := by linarith [cosh_sq_sub_sinh_sq b]
  ring_nf
  rw [hx,hy]
  ring

end
end Triples

#print axioms Triples.level
#print axioms Triples.pair
#print axioms Triples.odd
#print axioms Triples.leading
#print axioms Triples.hyper
