import Mathlib
noncomputable section
namespace Pulse

/-- c is the mean cosine after phase shift. u and v are the means
of cos^2 on two independent intervals, x and y the means of sin(2t). -/
def hit (c u v x y : ℝ) :=
  (1 + u + (u*v + (1-u)*(1-v) - c*x*y/2))/3

def fixed (c : ℝ) := hit c (1/2) (1/2) 1 1
def timed (c : ℝ) := hit c (3/4) (3/4) (1/2) (1/2)
def support (c : ℝ) := 4*(1-c)/9

theorem threeReadings (c : ℝ) :
    4 - 6*fixed c = c ∧ 19 - 24*timed c = c ∧
    fixed c = 1/2 + 3*support c/8 ∧ timed c = 3/4 + 3*support c/32 := by
  unfold fixed timed hit support
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem spread (x y : ℝ) (unit : x^2 + y^2 = 1) :
    1 - (((2+x)/3)^2 + (y/3)^2) = support x := by
  unfold support
  linear_combination -unit/9

theorem disk (x y : ℝ) (h : x^2 + y^2 ≤ 1) :
    (4-6*fixed x)^2+(4-6*fixed y)^2 ≤ 1 ∧
    (19-24*timed x)^2+(19-24*timed y)^2 ≤ 1 := by
  rw [(threeReadings x).1,(threeReadings y).1,(threeReadings x).2.1,(threeReadings y).2.1]
  exact ⟨h,h⟩

theorem endpoints :
    fixed 1 = 1/2 ∧ fixed (-1) = 5/6 ∧ timed 1 = 3/4 ∧ timed (-1) = 5/6 ∧
    timed 0 = 19/24 := by norm_num [fixed,timed,hit]

/-- A chord through any point in the disk. -/
theorem realize (x y : ℝ) (h : x^2 + y^2 ≤ 1) :
    ∃ a b c d : ℝ, a^2+b^2=1 ∧ c^2+d^2=1 ∧ (a+c)/2=x ∧ (b+d)/2=y := by
  let r := x^2+y^2
  have nr : 0 ≤ r := by unfold r; positivity
  by_cases z : r = 0
  · unfold r at z
    have hx : x = 0 := by nlinarith [sq_nonneg y]
    have hy : y = 0 := by nlinarith [sq_nonneg x]
    exact ⟨1,0,-1,0,by norm_num [hx,hy]⟩
  let k := Real.sqrt ((1-r)/r)
  have u : k^2 * r = 1-r := by
    unfold k
    rw [Real.sq_sqrt (div_nonneg (sub_nonneg.mpr h) nr),div_mul_cancel₀ _ z]
  unfold r at u
  refine ⟨x-k*y,y+k*x,x+k*y,y-k*x,?_,?_,?_,?_⟩
  · linear_combination u
  · linear_combination u
  · ring
  · ring

end Pulse

#print axioms Pulse.threeReadings
#print axioms Pulse.spread
#print axioms Pulse.disk
#print axioms Pulse.endpoints
#print axioms Pulse.realize
