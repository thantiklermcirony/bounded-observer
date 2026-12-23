import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Orientation
open Complex
noncomputable def coeff (a b : ℂ) : ℂ := (a+b)/2-I*(a-b)/2
noncomputable def flow (a b x : ℂ) : ℂ := coeff a b * x

theorem commutingValue (z : ℂ) : coeff z z = z := by unfold coeff; ring

theorem orientationReversal (a b : ℂ) : coeff (-a) (-b) = -coeff a b := by
  unfold coeff
  ring

theorem gainSelection (a b : ℝ) (oddHerm : a = -a) (size : a^2+b^2=1) :
    a=0 ∧ (b=1 ∨ b= -1) := by
  have ha : a=0 := by linarith
  have z : (b-1)*(b+1)=0 := by rw [ha] at size; nlinarith
  exact ⟨ha,(mul_eq_zero.mp z).imp (by intro h;linarith) (by intro h;linarith)⟩

theorem quadraticLoss (x y : ℝ) (ineq : 0 ≤ -(x^2+y^2)) :
    x=0 ∧ y=0 := by
  constructor <;> nlinarith [sq_nonneg x, sq_nonneg y]

theorem offDiagonalSign (a : ℂ) : coeff a (-a) = -I*a := by unfold coeff;ring

theorem doubleSign (a : ℂ) (h : a^2=1) :
    coeff a (-a) * coeff a (-a) = -1 := by
  rw [offDiagonalSign]
  calc
    _ = I^2*a^2 := by ring
    _ = -1 := by rw [Complex.I_sq,h,mul_one]

theorem inverseRule (a b : ℂ) (h1 : a^2=1) (h2 : b^2=1) :
    coeff a b * coeff b a = 1 := by
  unfold coeff
  calc
    _ = ((a+b)^2-I^2*(a-b)^2)/4 := by ring
    _ = 1 := by
      rw [Complex.I_sq]
      linear_combination h1/2 + h2/2

theorem normPair (a b x y : ℂ) (h1 : a^2=1) (h2 : b^2=1) :
    flow a b x * flow b a y = x*y := by
  unfold flow
  calc
    _ = coeff a b * coeff b a * (x*y) := by ring
    _ = _ := by rw [inverseRule _ _ h1 h2, one_mul]

theorem uniqueSplit (a b h l r : ℂ) (ha : a^2=1) (hb : b^2=1)
    (hs : l+r=h) (hp : flow a b l + flow (-a) (-b) r=0) :
    l=h/2 ∧ r=h/2 := by
  unfold flow at hp
  rw [orientationReversal] at hp
  have hh : coeff a b*(l-r)=0 := by linear_combination hp
  have neq : coeff a b ≠ 0 := by
    intro bad
    have ht := inverseRule a b ha hb
    rw [bad,zero_mul] at ht
    exact zero_ne_one ht
  have eq := sub_eq_zero.mp ((mul_eq_zero.mp hh).resolve_left neq)
  constructor
  · linear_combination hs/2 + eq/2
  · linear_combination hs/2 - eq/2

theorem currentResponse (a l u h : ℂ) (step : u-l=2*a) :
    flow a (-a) (h/2)=I*(h*l-u*h)/4 := by
  unfold flow
  rw [offDiagonalSign]
  linear_combination I*h*step/4

theorem activeCancellation (x y a b : ℂ) :
    flow a b (x/2)+flow (-a) (-b) (y/2)=flow a b ((x-y)/2) := by
  unfold flow
  rw [orientationReversal]
  ring

theorem ringStep (a b c l r u v : ℂ)
    (left : u=flow (-a) (-b) (l/2))
    (right : v=flow a c (r/2)) :
    v-u=flow a c (r/2)+flow a b (l/2) := by
  rw [left,right]
  unfold flow
  rw [orientationReversal]
  ring

#print axioms commutingValue
#print axioms orientationReversal
#print axioms gainSelection
#print axioms quadraticLoss
#print axioms offDiagonalSign
#print axioms doubleSign
#print axioms inverseRule
#print axioms normPair
#print axioms uniqueSplit
#print axioms currentResponse
#print axioms activeCancellation
#print axioms ringStep
end Orientation
