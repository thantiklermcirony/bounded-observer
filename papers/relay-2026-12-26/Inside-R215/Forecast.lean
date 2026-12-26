import Bind
import Mathlib.Tactic.NormNum

namespace Forecast215
noncomputable section
open Bind215

def q0 : ℝ := 537536000/9009
def cost : ℝ := 25000/77 + q0/400
def centre : ℝ := 762742558414/10^12
def error : ℝ := 2/10^6

-- The analytic monotonicity and comparison responses are supplied.
theorem bracket {f : ℝ → ℝ} {g y : ℝ}
    (lo : ∀ x, 0 < x → x ≤ 1/5 → f x ≤ f (1/5))
    (hi : ∀ x, 3/10 ≤ x → x < 1/2 → f (3/10) ≤ f x)
    (l : f (1/5) ≤ 762738222330/10^12) (r : 762746902059/10^12 ≤ f (3/10))
    (gt : 0 < g) (lt : g < 1/2)
    (h : |y - f g| ≤ error) (m : |y - centre| ≤ error) :
    1/5 < g ∧ g < 3/10 := by
  obtain ⟨a,b⟩ := abs_le.mp h
  obtain ⟨d,e⟩ := abs_le.mp m
  unfold centre at d e
  unfold error at a b d e
  constructor
  · by_contra! he
    linarith only [lo g gt he, l, d, b]
  · by_contra! he
    linarith only [hi g he lt, r, a, e]

-- Energies and charges in this file include the common division by 4 pi.
theorem gap_budget {g D : ℝ} (hg : 1/5 < g)
    (hd : g * (40^3/9) - cost ≤ D) : 900 ≤ D := by
  unfold cost q0 at hd
  linarith

theorem tail_budget {g w : ℝ} (hg : g < 3/10) (hw : 0 ≤ w)
    (h : w ≤ 2*(11/5)*119000^2/((17/40)*10000^2)) : g*w ≤ 900/2 := by
  have h1 := mul_le_mul_of_nonneg_right hg.le hw
  linarith

theorem read_tolerance : (75/10000)*q0 < 900/2 := by
  norm_num [q0]

theorem forecast {f : ℝ → ℝ} {g y s x z : ℝ} {inner outer : Region}
    (lo : ∀ a, 0 < a → a ≤ 1/5 → f a ≤ f (1/5))
    (hi : ∀ a, 3/10 ≤ a → a < 1/2 → f (3/10) ≤ f a)
    (l : f (1/5) ≤ 762738222330/10^12) (r : 762746902059/10^12 ≤ f (3/10))
    (gt : 0 < g) (lt : g < 1/2)
    (h : |y - f g| ≤ error) (m : |y - centre| ≤ error)
    (hs : Sign s) (i : Bounds s s inner) (o : Bounds s s outer)
    (hd : g * (40^3/9) - cost ≤ gap g s s (join inner outer))
    (hw : outer.w ≤ 2*(11/5)*119000^2/((17/40)*10000^2))
    (ex : |x-inner.first.Q| ≤ (75/10000)*q0)
    (ez : |z-inner.second.Q| ≤ (75/10000)*q0) :
    readSign x = s ∧ readSign z = s := by
  obtain ⟨a,b⟩ := bracket lo hi l r gt lt h m
  exact read_both hs hs gt lt i o (gap_budget a hd) (tail_budget b o.1 hw)
    (ex.trans_lt read_tolerance) (ez.trans_lt read_tolerance)

end
end Forecast215

#print axioms Forecast215.bracket
#print axioms Forecast215.gap_budget
#print axioms Forecast215.tail_budget
#print axioms Forecast215.read_tolerance
#print axioms Forecast215.forecast
