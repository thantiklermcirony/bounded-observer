import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Scale448

-- Combine the alias estimates for successive time increments.
def durations : List ℝ → ℝ
  | [] => 0
  | d::ds => |d| + durations ds

def translationCost (b : ℝ) : List ℝ → ℝ
  | [] => 0
  | d::ds => b * |d| + translationCost b ds

theorem addShifts (b : ℝ) (ds : List ℝ) :
    translationCost b ds = b * durations ds := by
  induction ds with
  | nil => simp [translationCost, durations]
  | cons d ds ih =>
    rw [translationCost, durations, ih, mul_add]

theorem returnTrip (b t : ℝ) (ds : List ℝ)
    (hb : 0 ≤ b) (ht : 0 ≤ t) (hr : t ≤ 1) (hd : durations ds = t) :
    translationCost b ((-t)::ds) ≤ 2*b := by
  rw [addShifts, durations, abs_neg, abs_of_nonneg ht, hd]
  nlinarith

-- h+1 spatial derivatives pay for the factor M in the accumulated error.
theorem cancelGrid (h : ℕ) (M H : ℝ) (hm : 0 < M) (hh : 0 < H) :
    M / (M / H)^(h+1) = H^(h+1) / M^h := by
  rw [div_pow, pow_succ M]
  have hn : M ≠ 0 := hm.ne'
  have hH : H ≠ 0 := hh.ne'
  field_simp

theorem errorScale (h : ℕ) (M H C : ℝ)
    (hm : 0 < M) (hh : 0 < H) (hc : 0 < C)
    (fit : C^h * H^(h+1) ≤ M^h) :
    M / (M / H)^(h+1) ≤ 1 / C^h := by
  rw [cancelGrid h M H hm hh]
  apply (div_le_div_iff₀ (pow_pos hm h) (pow_pos hc h)).mpr
  rw [one_mul, mul_comm]
  exact fit

theorem sectorBound (h j : ℕ) (M H C : ℝ)
    (hm : 0 < M)
    (fit : M^h ≤ C^h * H^(h+1)) :
    (M^j)^h ≤ (C^j)^h * H^(h*j+j) := by
  have a := pow_le_pow_left₀ (pow_pos hm h).le fit j
  rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul, add_mul, one_mul,
      mul_comm h j] at a
  rw [← pow_mul, ← pow_mul, mul_comm h j]
  exact a

theorem totalBudget (a b c d e τ : ℝ)
    (h₁ : a ≤ τ/5) (h₂ : b ≤ τ/5) (h₃ : c ≤ τ/5)
    (h₄ : d ≤ τ/5) (h₅ : e ≤ τ/5) :
    a+b+c+d+e ≤ τ := by
  linarith

theorem tailSlack (T ε τ covered omitted : ℝ)
    (a : covered ≤ (1-T)*τ) (b : omitted ≤ T) (c : 0 ≤ T)
    (d : 0 ≤ τ) (e : τ < ε-T) : covered + omitted < ε := by
  nlinarith

end Scale448

#print axioms Scale448.addShifts
#print axioms Scale448.returnTrip
#print axioms Scale448.cancelGrid
#print axioms Scale448.errorScale
#print axioms Scale448.sectorBound
#print axioms Scale448.totalBudget
#print axioms Scale448.tailSlack
