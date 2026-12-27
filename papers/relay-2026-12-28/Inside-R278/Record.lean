import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record278
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

section
variable {n d m : ℕ} (X : Matrix (Fin n) (Fin d) ℂ)
    (P E : Matrix (Fin n) (Fin n) ℂ)
    (Y : Matrix (Fin n) (Fin m) ℂ)

theorem code_fixes (hx : Xᴴ * X = 1) : X * Xᴴ * X = X := by
  rw [Matrix.mul_assoc,hx,Matrix.mul_one]

theorem exact_floor (hx : Xᴴ * X = 1) (he : E.IsHermitian) (fix : E * X = X) :
    (1-X*Xᴴ)ᴴ * E * (1-X*Xᴴ) = E-X*Xᴴ := by
  have h1 : E * (X * Xᴴ) = X * Xᴴ := by rw [← Matrix.mul_assoc,fix]
  have h2 := congrArg Matrix.conjTranspose h1
  simp only [conjTranspose_mul,conjTranspose_conjTranspose,he.eq] at h2
  have h3 : (X * Xᴴ) * (X * Xᴴ) = X * Xᴴ := by
    rw [← Matrix.mul_assoc,code_fixes X hx]
  simp only [conjTranspose_sub,conjTranspose_one,conjTranspose_mul,conjTranspose_conjTranspose,
    Matrix.sub_mul,Matrix.one_mul,h2, Matrix.mul_sub,Matrix.mul_one,h1,h3, sub_self,sub_zero]

theorem common_floor (hx : Xᴴ * X = 1) (he : E.PosSemidef) (fix : E * X = X) :
    (Yᴴ * E * Y - (Xᴴ * Y)ᴴ * (Xᴴ * Y)).PosSemidef := by
  have h := (he.conjTranspose_mul_mul_same (1-X*Xᴴ)).conjTranspose_mul_mul_same Y
  rw [exact_floor X E hx he.isHermitian fix] at h
  simpa only [Matrix.mul_sub,Matrix.sub_mul,conjTranspose_mul,
    conjTranspose_conjTranspose,Matrix.mul_assoc] using h

theorem branch_square (hp : P.IsHermitian) :
    (P * X)ᴴ * (X * Xᴴ) * (P * X) = (Xᴴ * P * X) ^ 2 := by
  simp only [pow_two,conjTranspose_mul,hp.eq, Matrix.mul_assoc]

theorem rigid_weight (X Y : Matrix (Fin n) (Fin d) ℂ)
    (A : Matrix (Fin m) (Fin n) ℂ) (h : Aᴴ * A = 1) :
    (A * X)ᴴ * (A * Y) = Xᴴ * Y := by
  rw [conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Aᴴ, h, Matrix.one_mul]
end

def aligned (p w v : ℝ) := 1-(1-p)*(w^2+8/15+4*v^2/5)
def crossed (p w v : ℝ) := (1-p)*((w+v)^2/3+4/15-3*v^2/5)
def reading (r : ℝ) := (1+3*r)/4

theorem response_budget (p w v : ℝ) :
    aligned p w v + 2 * crossed p w v = 1 - (1-p)*(w-2*v)^2/3 := by
  unfold aligned crossed
  ring

theorem half_ceiling (p w v z : ℝ) (hp : p ≤ 1)
    (ha : z ≤ reading (aligned p w v)) (hb : z ≤ reading (crossed p w v)) :
    z ≤ 1/2 := by
  unfold reading at *
  linarith only [ha,hb,response_budget p w v,
    mul_nonneg (sub_nonneg.mpr hp) (sq_nonneg (w-2*v))]

theorem balanced (p v : ℝ) (h : 36*(1-p)*v^2 = 1+4*p) :
    reading (aligned p (2*v) v) = 1/2 ∧ reading (crossed p (2*v) v) = 1/2 := by
  unfold reading aligned crossed
  constructor <;> linarith only [h]

theorem equalize (p w v t : ℝ) (h : w^2+4*v^2/5 = 24*t^2/5)
    (hp : p ≤ 1) :
    aligned p w v = aligned p (2*t) t ∧ crossed p w v ≤ crossed p (2*t) t := by
  have eq : aligned p w v = aligned p (2*t) t := by
    unfold aligned
    linear_combination (p-1)*h
  refine ⟨eq,?_⟩
  linarith only [response_budget p w v,response_budget p (2*t) t,eq,
    mul_nonneg (sub_nonneg.mpr hp) (sq_nonneg (w-2*v))]

theorem clamp_at_cap (p w v W t : ℝ) (hp : p ≤ 1)
    (h : w^2+4*v^2/5 = W^2+4*t^2/5) (hw : w ≤ W) (ht : W ≤ 2*t)
    (hv : t ≤ v) :
    aligned p w v = aligned p W t ∧ crossed p w v ≤ crossed p W t := by
  have eq : aligned p w v = aligned p W t := by
    unfold aligned
    linear_combination (p-1)*h
  have sq : (W-2*t)^2 ≤ (w-2*v)^2 := by
    nlinarith only [mul_nonneg (show 0 ≤ W-w+2*(v-t) by linarith)
      (show 0 ≤ 2*t-W+2*v-w by linarith)]
  refine ⟨eq,?_⟩
  linarith only [response_budget p w v,response_budget p W t,eq,
    mul_le_mul_of_nonneg_left sq (sub_nonneg.mpr hp)]

theorem aligned_decreases (p w x y : ℝ) (hp : p ≤ 1) (h : 0 ≤ x) (k : x ≤ y) :
    aligned p w y ≤ aligned p w x := by
  unfold aligned
  linarith only [mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h k 2) (sub_nonneg.mpr hp)]

theorem crossed_increases (p w x y : ℝ) (hp : p ≤ 1)
    (k : x ≤ y) (h : 4*y ≤ 5*w) : crossed p w x ≤ crossed p w y := by
  unfold crossed
  linarith only [mul_nonneg (sub_nonneg.mpr hp)
    (mul_nonneg (sub_nonneg.mpr k) (show 0 ≤ 10*w-4*(y+x) by linarith))]

theorem crossed_decreases (p w x y : ℝ) (hp : p ≤ 1)
    (k : x ≤ y) (h : 5*w ≤ 4*x) : crossed p w y ≤ crossed p w x := by
  unfold crossed
  linarith only [mul_nonneg (sub_nonneg.mpr hp)
    (mul_nonneg (sub_nonneg.mpr k) (show 0 ≤ 4*(y+x)-10*w by linarith))]

theorem choose_smaller (a b p q t : ℝ) (h : a = b) (hx : t ≤ p) (hy : t ≤ q)
    (cases : p ≤ a ∨ q ≤ b) : t ≤ min a b := by
  rw [h,min_self]
  rcases cases with u|u <;> linarith

theorem two_budget (x y : ℝ) :
    (1-(3*x^2+6*y^2)/4) + (1+(x+2*y)^2)/4 = 5/4-(x-y)^2/2 := by ring

theorem two_ceiling (x y t : ℝ) (h : t ≤ 1-(3*x^2+6*y^2)/4)
    (k : t ≤ (1+(x+2*y)^2)/4) : t ≤ 5/8 := by
  linarith only [h,k,two_budget x y,sq_nonneg (x-y)]

theorem two_equal (x y : ℝ) (h : (2*x+y)^2 = 3-9*y^2) :
    1-(3*x^2+6*y^2)/4 = (1+(x+2*y)^2)/4 := by linarith only [h]

theorem two_boundary (p u x y : ℝ) (hu : u^2=p)
    (h : x = 2*u*y) (k : y^2=4*(1-p)/9) :
    1-(3*x^2+6*y^2)/4 = p^2+(1-p)^2/3 ∧
    (1+(x+2*y)^2)/4 = 1/4+4*(1-p)*(1+u)^2/9 := by
  subst p x
  constructor
  · linear_combination (-3*u^2-3/2)*k
  · linear_combination (1+u)^2*k

theorem crossed_boundary (p u : ℝ) :
    reading (crossed p (4*u/3) (2/3)) = 1/4+(1-p)*(1+2*u)^2/9 := by
  unfold reading crossed
  ring

def fourSigns (x y z : ℝ) :=
  ((x+y+z)/2)^4 + ((x-y-z)/2)^4 + ((-x+y-z)/2)^4 + ((-x-y+z)/2)^4

theorem fourSigns_eq (x y z : ℝ) :
    fourSigns x y z =
      (x^4+y^4+z^4+6*(x^2*y^2+y^2*z^2+z^2*x^2))/4 := by
  unfold fourSigns
  ring

theorem golden_fourth (t x y z : ℝ) (h : t^2 = t+1) :
    x^4+y^4+z^4 +
    fourSigns ((t-1)*x) (t*y) (-z) +
    fourSigns (-t*x) y ((t-1)*z) +
    fourSigns x ((t-1)*y) (t*z) =
      3*(x^2+y^2+z^2)^2 := by
  simp only [fourSigns_eq]
  linear_combination (t^2-t+3)/4 *
    (2*(x^4+y^4+z^4)+6*(x^2*y^2+y^2*z^2+z^2*x^2))*h

theorem golden_orthogonal (t x y z : ℝ) (h : t^2 = t+1) :
    (((t-1)*x - t*y + z)/2)^2 + ((t*x+y+(t-1)*z)/2)^2 +
    ((-x+(t-1)*y+t*z)/2)^2 = x^2+y^2+z^2 := by
  linear_combination (x^2+y^2+z^2-x*y+x*z+y*z)/2*h

theorem aligned_shortfall (p w v : ℝ) :
    1 - reading (aligned p w v) = 3*(1-p)*(w^2+8/15+4*v^2/5)/4 := by
  unfold aligned reading
  ring

end

#print axioms code_fixes
#print axioms exact_floor
#print axioms common_floor
#print axioms branch_square
#print axioms rigid_weight
#print axioms response_budget
#print axioms half_ceiling
#print axioms balanced
#print axioms equalize
#print axioms clamp_at_cap
#print axioms aligned_decreases
#print axioms crossed_increases
#print axioms crossed_decreases
#print axioms choose_smaller
#print axioms two_budget
#print axioms two_ceiling
#print axioms two_equal
#print axioms two_boundary
#print axioms crossed_boundary
#print axioms fourSigns_eq
#print axioms golden_fourth
#print axioms golden_orthogonal
#print axioms aligned_shortfall
end Record278
