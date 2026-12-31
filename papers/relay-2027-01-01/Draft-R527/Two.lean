import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside527.Two

def w (r : ℝ) := r*(1-r)
def z (r : ℝ) := 1+2*w r
def four (h r : ℝ) := 4*h*z r
def six (h r : ℝ) := 4*h*(2+w r)^2

theorem scores (h r : ℝ) :
    four h r = 4*(h*(1-r^2)+h*r*(2-r)) ∧
    six h r = 4*h*(2-r)^2*(1+r)^2 := by
  unfold four six z w
  constructor <;> ring

theorem perimeter (h r : ℝ) :
    let A := h*(1-r^2)
    let B := h*r*(2-r)
    let Y := six h r
    (A-B)^2*Y^2 - 8*(2*A-B)*(A-2*B)*(A+B)*Y - 432*A^2*B^2 = 0 := by
  unfold six w
  dsimp
  ring

theorem rangeW (r : ℝ) (a : 0 ≤ r) (b : r ≤ 1/2) :
    0 ≤ w r ∧ w r ≤ 1/4 := by
  unfold w
  exact ⟨mul_nonneg a (by linarith), by nlinarith [sq_nonneg (r-1/2)]⟩

theorem increase (r t : ℝ) (b : t ≤ 1/2) (lt : r < t) :
    w r < w t := by
  have hp : 0 < (t-r)*(1-t-r) := mul_pos (by linarith) (by linarith)
  unfold w
  linarith

theorem identity (h k r t : ℝ) :
    six h r * four k t - six k t * four h r =
      16*h*k*(w t-w r)*(4-w r-w t-2*w r*w t) := by
  unfold four six z
  ring

theorem ratio (h k r t : ℝ) (a : 0 < h) (b : 0 < k)
    (c : 0 ≤ r) (d : t ≤ 1/2) (lt : r < t) :
    six k t * four h r < six h r * four k t := by
  obtain ⟨hx,hy⟩ := rangeW r c (le_trans lt.le d)
  obtain ⟨hu,hv⟩ := rangeW t (le_trans c lt.le) d
  have h1 := sub_pos.mpr (increase r t d lt)
  have h2 : 0 < 4-w r-w t-2*w r*w t := by
    have hh := mul_le_mul_of_nonneg_right hy hu
    linarith
  rw [← sub_pos, identity]
  positivity

theorem identify (h k r t : ℝ) (a : 0 < h) (b : 0 < k)
    (c : 0 ≤ r) (d : r ≤ 1/2) (e : 0 ≤ t) (g : t ≤ 1/2)
    (X : four h r = four k t) (Y : six h r = six k t) :
    r = t ∧ h = k := by
  have ht : r = t := by
    rcases lt_trichotomy r t with hlt|he|hgt
    · have q := ratio h k r t a b c g hlt
      rw [X,Y] at q
      exact False.elim ((lt_irrefl _) q)
    · exact he
    · have q := ratio k h t r b a e d hgt
      rw [X,Y] at q
      exact False.elim ((lt_irrefl _) q)
  subst t
  have hp : 0 < z r := by unfold z; linarith [(rangeW r c d).1]
  unfold four at X
  have := mul_right_cancel₀ hp.ne' X
  exact ⟨rfl, by linarith⟩

theorem shapeRoot (h r : ℝ) (hh : 0 < h) (hr : 0 ≤ r) (hs : r ≤ 1/2) :
    (3+z r)^2 * four h r = 4*z r*six h r ∧
    1 ≤ z r ∧ z r ≤ 3/2 ∧ 0 < four h r := by
  obtain ⟨a,b⟩ := rangeW r hr hs
  unfold four six z
  exact ⟨by ring, by linarith, by linarith, by positivity⟩

theorem gap (h r : ℝ) :
    h*(1-r^2)-h*r*(2-r) = h*(1-2*r) ∧
    3-2*z r = (1-2*r)^2 := by
  unfold z w
  constructor <;> ring

end Inside527.Two

#print axioms Inside527.Two.scores
#print axioms Inside527.Two.perimeter
#print axioms Inside527.Two.rangeW
#print axioms Inside527.Two.increase
#print axioms Inside527.Two.identity
#print axioms Inside527.Two.ratio
#print axioms Inside527.Two.identify
#print axioms Inside527.Two.shapeRoot
#print axioms Inside527.Two.gap
