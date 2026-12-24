import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Scalar steps. The exchange blocks and spectral coefficients are checked in check.py. -/
namespace FourGraph

/-- The first-moment test already forces all five relevant binary edges equal. -/
theorem binary (b c d e f : ℝ) (hb : b = 0 ∨ b = 1)
    (hc : c ∈ Set.Icc (0 : ℝ) 1) (hd : d ∈ Set.Icc (0 : ℝ) 1)
    (he : e ∈ Set.Icc (0 : ℝ) 1) (hf : f ∈ Set.Icc (0 : ℝ) 1)
    (hm : c+d+e+f = 4*b) : c=b ∧ d=b ∧ e=b ∧ f=b := by
  rcases hb with rfl | rfl <;> refine ⟨?_,?_,?_,?_⟩ <;>
    linarith only [hc.1,hc.2,hd.1,hd.2,he.1,he.2,hf.1,hf.2,hm]

theorem irrational_ratio (x y : ℚ) (h : x^2 = 2*y^2) : x = 0 ∧ y = 0 := by
  by_cases hy : y = 0
  · subst y
    constructor <;> nlinarith
  · have hq : (x/y)^2 = 2 := by
      field_simp
      nlinarith
    have hr : ((x/y : ℚ) : ℝ)^2 = 2 := by exact_mod_cast hq
    have hh := congrArg Real.sqrt hr
    rw [Real.sqrt_sq_eq_abs] at hh
    exfalso
    apply irrational_sqrt_two.ne_rat |x/y|
    simpa only [Rat.cast_abs] using hh.symm

/-- Commensurate couplings are measured in one common unit. -/
theorem columns (b c d e f : ℚ) (h : c+d+e+f = 4*b)
    (g : (-c+d+e-f)^2 = 2*(c+d-e-f)^2) :
    c = e ∧ d = f ∧ 2*b = c+d := by
  obtain ⟨hx,hy⟩ := irrational_ratio _ _ g
  constructor
  · linarith
  constructor <;> linarith

/-- b is the midpoint of two distinct allowed weights. -/
theorem two_strengths (b c d l h : ℝ) (hl : 0 < l) (hh : l < h)
    (hb : b = 0 ∨ b = l ∨ b = h) (hc : c = 0 ∨ c = l ∨ c = h)
    (hd : d = 0 ∨ d = l ∨ d = h) (hm : 2*b = c+d) (hne : c ≠ d) :
    b = l ∧ h = 2*l := by
  rcases hb with rfl | rfl | rfl <;>
    rcases hc with rfl | rfl | rfl <;>
    rcases hd with rfl | rfl | rfl <;> constructor <;> first | contradiction | linarith

theorem cubic_cap (x : ℝ) (hx : -1 ≤ x) :
    (5 + 3*x^2 - 8*x^3)/18 ≤ 8/9 := by
  have hp : 0 ≤ 8*x^2-11*x+11 := by nlinarith [sq_nonneg (16*x-11)]
  nlinarith [mul_nonneg (show 0 ≤ x+1 by linarith) hp]

theorem compromise (x : ℝ) : min (x/2) (1-3*x/4) ≤ 2/5 := by
  by_cases h : x ≤ 4/5
  · exact le_trans (min_le_left _ _) (by linarith)
  · exact le_trans (min_le_right _ _) (by linarith)

theorem compromise_sharp : min ((4/5 : ℝ)/2) (1-3*(4/5 : ℝ)/4) = 2/5 := by
  norm_num

end FourGraph

#print axioms FourGraph.binary
#print axioms FourGraph.irrational_ratio
#print axioms FourGraph.columns
#print axioms FourGraph.two_strengths
#print axioms FourGraph.cubic_cap
#print axioms FourGraph.compromise
#print axioms FourGraph.compromise_sharp
