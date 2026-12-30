import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Window421

theorem commonTailCost (a b L e : ℝ) (ha : |a-L| ≤ e) (hb : |b-L| ≤ e) :
    |a-b| ≤ 2*e := by
  rw [abs_le] at *
  constructor <;> linarith

theorem twoSlopes (d x y : ℝ) (a : x^2=1+d^2) (b : y^2=4+d^2) :
    (y-x)*(x+y)=3 := by nlinarith

theorem noJointReturn (x y T P : ℝ) (i j : ℕ)
    (h : 0 < (y-x)*T) (bound : (y-x)*T < P)
    (a : x*T=P*i) (b : y*T=P*j) : False := by
  have hp : 0 < P := by linarith
  have hi : (i:ℝ) < (j:ℝ) := by
    apply lt_of_mul_lt_mul_left _ hp.le
    linarith
  have hn : i < j := by exact_mod_cast hi
  have hj : (i:ℝ) + 1 ≤ (j:ℝ) := by exact_mod_cast hn
  linarith [mul_le_mul_of_nonneg_left hj hp.le]

theorem offsetRecovered (d h k : ℝ) (p : 0 < h+k) :
    (d*h+d*k)/(h+k)=d := by
  field_simp

theorem affineReadings (d l w c : ℝ) (p : 0 < l) (t : 0 < w) :
    (l*d*(1-c)/w)/l = d*((l^2*(1-c)/w)/l^2) := by
  field_simp

theorem compactCurve (d : ℝ) :
    (1/(1+d^2)-1/2)^2+(d/(1+d^2))^2=(1/2:ℝ)^2 := by
  have h : 0 < 1+d^2 := by positivity
  field_simp
  ring

theorem sameAnswer (d e h k : ℝ) (p : 0 < h) (a : h=k) (b : d*h=e*k) :
    d=e := by
  subst k
  exact mul_right_cancel₀ p.ne' b

theorem chordBound (x y u v : ℝ) (a : x^2+y^2=1) (b : u^2+v^2=1) :
    (x*x-u*u)^2+(x*y-u*v)^2=(x*v-y*u)^2 := by
  linear_combination (x^2-u^2)*a + (u^2-x^2)*b

theorem detFloor (x y u v : ℝ) (a : x^2+y^2=1) :
    (x*v-y*u)^2 ≤ u^2+v^2 := by
  have h : (x*v-y*u)^2 + (x*u+y*v)^2 = u^2+v^2 := by
    linear_combination (u^2+v^2)*a
  nlinarith [sq_nonneg (x*u+y*v)]

end Window421

#print axioms Window421.commonTailCost
#print axioms Window421.twoSlopes
#print axioms Window421.noJointReturn
#print axioms Window421.offsetRecovered
#print axioms Window421.affineReadings
#print axioms Window421.compactCurve
#print axioms Window421.sameAnswer
#print axioms Window421.chordBound
#print axioms Window421.detFloor
