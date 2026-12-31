import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.ByContra
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Limit482

/-- Total squared overlaps u, triple product v, scale a = 1/D². -/
def Window (_a u v j : ℝ) : Prop :=
  0 ≤ j ∧ j ≤ 2*(1-u/3) ∧ v ≤ u/3 ∧ 2*v ≥ u-1 ∧ 6*v ≥ -u

noncomputable def low (a u : ℝ) := 1+u-6*a + max (-u/3) (u-1)
noncomputable def high (a u : ℝ) := 1+u-6*a + 2*u/3 + 2*a*(1-u/3)
noncomputable def score (a u v j : ℝ) := 1+u-6*a + 2*v+a*j

theorem average (u x y z j : ℝ) (a : u=x+y+z)
    (b : j≤2*(1-x)) (c : j≤2*(1-y)) (d : j≤2*(1-z)) :
    j ≤ 2*(1-u/3) := by linarith

theorem tangent (u v : ℝ) (h : 0 ≤ u) (k : u ≤ 3)
    (gram : u-1 ≤ 2*v) (am : 27*v^2 ≤ u^3) :
    v ≤ u/3 ∧ -u ≤ 6*v := by
  have e : v ≤ u/3 := by
    by_contra! p
    have a := mul_nonneg (sq_nonneg u) (sub_nonneg.mpr k)
    nlinarith [mul_pos (sub_pos.mpr p) (show 0 < v+u/3 by linarith)]
  refine ⟨e,?_⟩
  by_cases g : 3/4 ≤ u
  · linarith
  · by_contra! p
    have a := mul_nonneg (sq_nonneg u) (sub_nonneg.mpr (le_of_not_ge g))
    nlinarith [mul_pos (show 0 < -u-6*v by linarith) (show 0 < u-6*v by linarith)]

theorem bounds (a u v j : ℝ) (p : 0≤a) (w : Window a u v j) :
    low a u ≤ score a u v j ∧ score a u v j ≤ high a u := by
  rcases w with ⟨h,b,c,e,g⟩
  unfold low score high
  have m : max (-u/3) (u-1) ≤ 2*v := max_le (by linarith) e
  constructor
  · linarith [mul_nonneg p h]
  · linarith [mul_le_mul_of_nonneg_left b p]

theorem width (a u : ℝ) (p : 0≤a) (q : a≤1/4) :
    high a u - low a u ≤ 3/4+3*a/2 := by
  unfold high low
  by_cases h : u ≤ 3/4
  · have y := mul_nonneg (show 0≤1-2*a/3 by linarith) (sub_nonneg.mpr h)
    linarith [le_max_left (-u/3) (u-1)]
  · have y := mul_nonneg (show 0≤1/3+2*a/3 by linarith) (sub_nonneg.mpr (le_of_not_ge h))
    linarith [le_max_right (-u/3) (u-1)]

theorem midpoint (a u v j : ℝ) (p : 0≤a) (q : a≤1/4) (w : Window a u v j) :
    |score a u v j - (low a u + high a u)/2| ≤ (3/4+3*a/2)/2 := by
  have r := width a u p q
  rcases bounds a u v j p w with ⟨g,h⟩
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem even (a : ℝ) :
    score a (3/4) (1/4) (3/2)-score a (3/4) (-1/8) 0 = 3/4+3*a/2 := by
  unfold score
  ring

theorem common_pairs (d : ℝ) : 1/4*d^2+3/4*0 = (d/2)^2 := by ring

theorem unavoidable (p q y a : ℝ) (gap : p-q=3/4+3*a/2) :
    (3/4+3*a/2)/2 ≤ max |p-y| |q-y| := by
  linarith [le_abs_self (p-y),neg_le_abs (q-y),le_max_left |p-y| |q-y|,
    le_max_right |p-y| |q-y|]

theorem scale (n : ℝ) (h : 4≤n) :
    (3/4+3*(1/n)/2)/2 = 6*(1-1/n)*((n+2)/(16*(n-1))) := by
  have h1 : 0<n := by linarith
  have h2 : 0<n-1 := by linarith
  field_simp
  ring

end Limit482

#print axioms Limit482.average
#print axioms Limit482.tangent
#print axioms Limit482.bounds
#print axioms Limit482.width
#print axioms Limit482.midpoint
#print axioms Limit482.even
#print axioms Limit482.common_pairs
#print axioms Limit482.unavoidable
#print axioms Limit482.scale
