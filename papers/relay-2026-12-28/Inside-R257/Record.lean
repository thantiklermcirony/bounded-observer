import Mathlib.Tactic.NoncommRing
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record257
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- Finite checks for the graph, delay, neutral crossing and filtered reading. -/
open Finset

theorem complete_square (u v d : ℝ) :
    u^2+2*u*v+(1-d)*v^2=(u+v)^2-d*v^2 := by ring

theorem port_pole (x : ℝ) (hx : x ≠ 0) :
    (-(1-x))/((1:ℝ)*(1-x)-1)=1/x-1 := by
  rw [show (1:ℝ)*(1-x)-1 = -x by ring]
  field_simp


theorem port_zero (x : ℝ) : -x/(0*x-1)=x := by ring

theorem signs (x : ℝ) (hx : x ≠ 0) (h : x < 1) :
    0 < x*(1/x-1) := by
  rw [mul_sub, mul_one_div_cancel hx]
  linarith

theorem double_extension (A : Type*) [DivisionRing A] (g : A) :
    -(-g⁻¹)⁻¹ = g := by simp

theorem leaf_ratio (d : ℝ) (hd : 1 < d) :
    (d^2-1)/32 * (2/(d^2-1)) = 1/16 := by
  have hp : 0 < d^2-1 := by nlinarith
  field_simp
  ring

theorem residue_bound :
    (44:ℝ)/100 < 1/(2+(2^2+1)/(16*(2^2-1))+(5^2+1)/(16*(5^2-1))+
    (8^2+1)/(16*(8^2-1))) := by norm_num

theorem leaf_inverse_bound :
    ( (2+1)/(16*(2-1))+(5+1)/(16*(5-1))+(8+1)/(16*(8-1)) : ℝ) < (61/100)^2 := by
  norm_num

theorem zero_gap (x : ℝ) (h : x ≤ (1+61/100)^2*(1+11/100)) : x < 3 := by linarith

theorem port_projection (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hn : a^2+b^2+c^2=1) (h1 : b ≤ a+11/100) (h2 : c ≤ 11/100+61*b/100) :
    1/2 < a := by
  by_contra! h
  have hv : b ≤ 61/100 := by linarith
  have hw : c ≤ 49/100 := by linarith
  nlinarith [mul_nonneg ha (sub_nonneg.mpr h), mul_nonneg hb (sub_nonneg.mpr hv),
    mul_nonneg hc (sub_nonneg.mpr hw)]

theorem lifted_pair (w : ℝ) (hw : 1/16 ≤ w) : 1/32 ≤ 1-Real.sqrt (1-w) := by
  by_cases hi : 0 ≤ 1-w
  · nlinarith [Real.sq_sqrt hi]
  · rw [Real.sqrt_eq_zero_of_nonpos (by linarith : 1-w ≤ 0)]
    norm_num

theorem extra_charge (m : ℝ) (h : 3 ≤ m) : 1/64 ≤ m-2-(m-1)/64 := by linarith

def filterWeight (η x : ℝ) := η^2/(η^2+x^2)

theorem filter_bound (η δ x : ℝ) (he : 0 < η) (hd : 0 < δ) (h : δ ≤ |x|) :
    filterWeight η x ≤ filterWeight η δ := by
  unfold filterWeight
  apply div_le_div_of_nonneg_left (sq_nonneg _) (by positivity)
  nlinarith [sq_abs x, mul_nonneg (sub_nonneg.mpr h) (by positivity : 0 ≤ |x|+δ)]

theorem filter_max (η x : ℝ) (he : 0 < η) : filterWeight η x ≤ 1 := by
  unfold filterWeight
  exact (div_le_one (by positivity : 0 < η^2+x^2)).mpr (by nlinarith [sq_nonneg x])

variable {ι : Type*} [Fintype ι] (w t : ι → ℝ)
def low (δ : ℝ) := ∑ i, if |t i| < δ then w i else 0

theorem finite_readout (η δ : ℝ) (he : 0 < η) (hd : 0 < δ)
    (hw : ∀ i, 0 ≤ w i) (hn : ∑ i, w i = 1) :
    (∑ i, w i*filterWeight η (t i)) ≤
    filterWeight η δ + (1-filterWeight η δ)*low w t δ := by
  unfold low
  calc
    _ ≤ ∑ i, (filterWeight η δ*w i+(1-filterWeight η δ)*
        (if |t i| < δ then w i else 0)) := by
      apply sum_le_sum
      intro i _
      split
      · linarith [mul_le_mul_of_nonneg_left (filter_max η (t i) he) (hw i)]
      · next h => linarith [mul_le_mul_of_nonneg_left (filter_bound η δ (t i) he hd (le_of_not_gt h)) (hw i)]
    _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, hn, mul_one]

theorem threshold :
    filterWeight (1/10) (1/3)+2/100+5/100 < 1/4 ∧
    (1:ℝ)/4 < 44/100-2/100-5/100 := by norm_num [filterWeight]

theorem schur_shift {R : Type*} [Ring R] (A V C W J : R) (h : J*C=1) :
    (A-V*J*W)+(V*J)*C*(J*W)=A := by
  rw [mul_assoc V J C,h,mul_one,← mul_assoc V J W]
  exact sub_add_cancel _ _

theorem row_reduction {R : Type*} [Ring R] (A V C W J x y : R) (h : J*C=1) :
    (A*x+V*y)-V*J*(W*x+C*y)=(A-V*J*W)*x := by
  have hk : V*J*C=V := by rw [mul_assoc,h,mul_one]
  rw [mul_add (V*J),← mul_assoc (V*J) C y,hk]
  noncomm_ring

theorem rank_one_identity (x a b : ℂ) (h : a*b=1) :
    a*(b*x)=x := by rw [← mul_assoc,h,one_mul]

theorem delayed_first (d k : ℕ) (h : k ≤ 2*d) : ¬(d+1+d ≤ k) := by omega

end

#print axioms complete_square
#print axioms port_pole
#print axioms port_zero
#print axioms signs
#print axioms double_extension
#print axioms leaf_ratio
#print axioms residue_bound
#print axioms leaf_inverse_bound
#print axioms zero_gap
#print axioms port_projection
#print axioms lifted_pair
#print axioms extra_charge
#print axioms filter_bound
#print axioms filter_max
#print axioms finite_readout
#print axioms threshold
#print axioms schur_shift
#print axioms row_reduction
#print axioms rank_one_identity
#print axioms delayed_first
end Record257
