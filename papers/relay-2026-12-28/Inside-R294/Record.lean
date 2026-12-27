import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

import Mathlib.Tactic.NormNum
open Finset
namespace Record294
noncomputable section
set_option maxHeartbeats 1000000

section Operators
variable {R : Type*} [Ring R]

theorem two_lifts (P Q : R) (hp : P*P=P) (hq : Q*Q=Q) :
    (1-2*P+2*Q)*(1-2*P+2*Q)=1+4*((1-P)*Q+Q*(1-P)) := by
  have hp1 := congrArg (fun x : R => (4:R)*x) hp
  have hq1 := congrArg (fun x : R => (4:R)*x) hq
  change 4*(P*P)=4*P at hp1
  change 4*(Q*Q)=4*Q at hq1
  calc
    _ = 1+4*((1-P)*Q+Q*(1-P))+(4*(P*P)-4*P)+(4*(Q*Q)-4*Q) := by noncomm_ring
    _ = _ := by rw [hp1,hq1,sub_self,sub_self,add_zero,add_zero]

theorem halves (X Z : R) (hx : X*X=1) (hz : Z*Z=1)
    (ha : X*Z+Z*X=0) :
    (Z-X)*(Z-X)=2 ∧ (Z+X)*(Z+X)=2 := by
  constructor
  · calc
      _ = X*X+Z*Z-(X*Z+Z*X) := by noncomm_ring
      _ = _ := by rw [hx,hz,ha]; norm_num
  · calc
      _ = X*X+Z*Z+(X*Z+Z*X) := by noncomm_ring
      _ = _ := by rw [hx,hz,ha]; norm_num

theorem sign_squares (B D : R) (hb : B*B=1) (hd : D*D=1) :
    (B+D)*(B+D)+(B-D)*(B-D)=4 := by
  calc
    _ = 2*(B*B)+2*(D*D) := by noncomm_ring
    _ = _ := by rw [hb,hd]; norm_num

end Operators

section Counts

theorem no_fourth_lift (n j l : ℤ) (hn : 4 ≤ n) (hj : 2 ≤ j) (hl : 1 ≤ l) :
    n+2 ≤ j+n*l := by nlinarith

theorem four_splits (j h : ℤ) (hj : 3 ≤ j) (hh : 1 ≤ h) : 7 ≤ j+4*h := by omega

theorem deficit (a b c d : ℝ) (h : a+b=2) (k : c+d=2) (hc : c ≤ a)
    (hd : d ≤ b) : c=a ∧ d=b := by constructor <;> linarith

theorem unpaired (d : ℕ) : d-2*(d/2)=d%2 := by omega

theorem one_axis (x y z w : ℝ) (hx : x ≤ 1+y) (hz : z ≤ 1-y)
    (hw : w=x+z) : w ≤ 2 := by linarith

theorem two_norms (x y : ℝ) (h : x^2+y^2=4) : (x+y)^2 ≤ 8 := by
  nlinarith [sq_nonneg (x-y)]

theorem unpaired_norms (x y : ℝ) (h : x^2+y^2=4) (hz : x*y=0) :
    (x+y)^2=4 := by nlinarith

theorem weight_floor (d w q b : ℝ) (hd : 0<d) (h : d*q ≥ (d-w)*b) :
    q ≥ (1-w/d)*b := by
  field_simp
  linarith

end Counts

section Stability

theorem phase_safe (a b s k y z : ℝ) (ha : 0 < a) (h1 : 2 ≤ k)
    (h2 : (k+1)*a ≤ b) (h3 : -3*s ≤ y) (h4 : y ≤ a-s)
    (h5 : 0 ≤ z) (h6 : z ≤ b+2*a-4*s) :
    |z-(y+k*a)| ≤ b-s := by
  rw [abs_le]
  constructor <;> nlinarith

theorem phase_one (a b s y z : ℝ) 
    (h3 : b+4*s ≤ 7*a) (h4 : b/2-a/2-s ≤ y) (h5 : y ≤ b/2+a/2+s)
    (hz : 0 ≤ z) (hu : z ≤ b) : |z-y| ≤ 4*a-s := by
  rw [abs_le]
  constructor <;> linarith

theorem mixed_defect (x y : ℝ) : (4*x+y)^2 ≤ 17*(x^2+y^2) := by
  nlinarith [sq_nonneg (x-4*y)]

theorem trace_defect (x y s : ℝ) (h : s^2=2) :
    (4*s*x+y)^2 ≤ 34*(x^2+y^2/2) := by
  have h1 := congrArg (fun z : ℝ => z*x^2) h
  have h2 := congrArg (fun z : ℝ => z*y^2) h
  nlinarith [sq_nonneg (x-2*s*y)]

theorem scalar_loss (x y r : ℝ) (hx : 0 ≤ x) 
    (hr : 0 ≤ r) (h : x^2 ≥ y^2-r*y) : x ≥ y-r := by
  by_contra! bad
  nlinarith

theorem patch_loss (S g n c M D E L : ℝ) 
    (h : n*g ≤ S+M*D*E) (h1 : c*(1-D*E)-L*E ≤ n*g) :
    c-((c+M)*D+L)*E ≤ S := by linarith

theorem pooled_quadratic (x y : ℝ) :
    (9*x+y)^2 ≤ 100*((9*x^2+y^2)/10) := by
  nlinarith [sq_nonneg (x-y)]

theorem test_floor (x y : ℝ) (h : 27/100 ≤ 9*x+y) :
    729/1000000 ≤ (9*x^2+y^2)/10 := by
  nlinarith [pooled_quadratic x y]

theorem square_cut (x r : ℝ) (hx : 0 ≤ x) (hr : r^2 ≤ 81)
    (h : 27/100 ≤ r*x) : 9*x ≥ 27/100 := by
  nlinarith [mul_nonneg (show 0 ≤ 9-r by nlinarith) hx]

end Stability
end

#print axioms two_lifts
#print axioms halves
#print axioms sign_squares
#print axioms no_fourth_lift
#print axioms four_splits
#print axioms deficit
#print axioms unpaired
#print axioms one_axis
#print axioms two_norms
#print axioms unpaired_norms
#print axioms weight_floor
#print axioms phase_safe
#print axioms phase_one
#print axioms mixed_defect
#print axioms trace_defect
#print axioms scalar_loss
#print axioms patch_loss
#print axioms pooled_quadratic
#print axioms test_floor
#print axioms square_cut
end Record294
