import Mathlib
/- The input endpoints are fixed-point integer enclosures from helix.py.
   This file verifies the consequences of the intervals, not the ODE integrator. -/
namespace Marks
set_option maxRecDepth 12000
set_option maxHeartbeats 2500000
def band : Fin 5 → ℕ × ℕ :=
  ![(221884270626028109113956, 221884271764646328784820),
    (221877210654448486886346, 221877211788495354414342),
    (221870134845273056319706, 221870135974818613601401),
    (221863043203765504562311, 221863044328875586128076),
    (221855935735188747038248, 221855936855946137507270)]

def separated (i j : Fin 5) (e : ℕ) : Bool :=
  decide ((band i).2+2*e < (band j).1 ∨ (band j).2+2*e < (band i).1)

theorem all : ∀ i j : Fin 5, i ≠ j →
    separated i j 3000000000000000000 = true := by decide

def compatible (i : Fin 5) (e : ℕ) (y : ℝ) : Prop :=
    (↑(band i).1 : ℝ) - ↑e ≤ y ∧ y ≤ (↑(band i).2 : ℝ) + ↑e

theorem disjoint {i j : Fin 5} {e : ℕ} {y : ℝ}
    (h : separated i j e = true)
    (u : compatible i e y) (v : compatible j e y) : False := by
  unfold separated at h
  rcases of_decide_eq_true h with h | h
  · have h' : (↑(band i).2 : ℝ)+2*↑e < ↑(band j).1 := by exact_mod_cast h
    linarith [u.2,v.1]
  · have h' : (↑(band j).2 : ℝ)+2*↑e < ↑(band i).1 := by exact_mod_cast h
    linarith [v.2,u.1]

theorem unique {i j : Fin 5} {y : ℝ} (u : compatible i 3000000000000000000 y)
    (v : compatible j 3000000000000000000 y) : i=j :=
  Classical.byContradiction fun h => disjoint (all i j h) u v


theorem observed {i : Fin 5} {x r t e : ℝ}
    (hx : compatible i 0 x)
    (hr : |r| ≤ 10^18) (ht : |t| ≤ 10^18) (he : |e| ≤ 10^18) :
    compatible i 3000000000000000000 (x+r+t+e) := by
  rw [abs_le] at hr ht he
  unfold compatible at *
  norm_num at hx ⊢
  constructor <;> linarith

theorem input : 3*(9/8:ℝ)^2 - (3/4)^2 = (1/3)*(9+45/64) := by norm_num

theorem constraint (b d x y z : ℝ)
    (h : b = x*y+y*z+z*x) :
    (x+y+z)^2-(x^2+y^2+z^2)-d^2/2 = 2*(b-d^2/4) := by rw [h];ring

theorem transport (l m r x y z u k : ℝ) :
    l*x*(k*r*y*z*u)+m*y*(-k*r*x*z*u)+r*z*(k*(m-l)*x*y*u) = 0 := by ring

theorem control (x y m l k u z r : ℝ) :
    (-k*r*y*z*u,k*r*x*z*u,k*(l-m)*y*x*u) =
    (-k*r*z*y*u,k*r*z*x*u,-k*(m-l)*x*y*u) := by
  ext <;> ring

theorem shifted (c s d : ℝ) (unit : c^2+s^2=1) :
    (d^2*c^2-d^2*s^2)*(d*(c^2-s^2)) +
      2*(d*c)*(d*s)*(d*2*s*c) = d^3 := by
  calc _ = d^3*(c^2+s^2)^2 := by ring
       _ = d^3 := by rw [unit];ring

theorem twist (s q a k b : ℝ) :
    k*b*s*q*(1+a)/2 - (-k*b*s*q*(1-a)/2) = k*b*s*q := by ring

def extended : Fin 6 → ℕ × ℕ :=
  ![band 0, band 1, (221874853810862714759529, 221874854943402510405254), band 2, band 3, band 4]

theorem union_gap : ∀ i j : Fin 6, i ≠ j →
    (extended i).2 + 2 * 10^18 < (extended j).1 ∨
    (extended j).2 + 2 * 10^18 < (extended i).1 := by decide

theorem original_gap : ∀ i j : Fin 6, i ≠ 1 → j ≠ 1 → i ≠ j →
    (extended i).2 + 4 * 10^18 < (extended j).1 ∨
    (extended j).2 + 4 * 10^18 < (extended i).1 := by decide

end Marks
#print axioms Marks.union_gap
#print axioms Marks.original_gap
#print axioms Marks.all
#print axioms Marks.disjoint
#print axioms Marks.unique
#print axioms Marks.observed
#print axioms Marks.input
#print axioms Marks.constraint
#print axioms Marks.transport
#print axioms Marks.control
#print axioms Marks.shifted
#print axioms Marks.twist
