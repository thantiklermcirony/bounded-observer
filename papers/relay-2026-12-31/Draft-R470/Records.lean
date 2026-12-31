import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Algebra behind Records.md. R can be a complex matrix algebra.
 C is the baseline, W the summed rail, T the skew direction iB.
 The projection steps are after rescaling by c so that C = 1. -/
noncomputable section
namespace Records470

section Operators
variable {R : Type*} [Ring R]

def visit (C T : R) := (C-T)*(C+T)

theorem half_turn_expansion (C W : R) :
    C^2 - (C-2*W)^2 = 2*((C-W)*W + W*(C-W)) := by noncomm_ring

theorem extract_projection (W : R) (h : (1-2*W)^2 = 1)
    (four : ∀ x : R, 4*x=0 → x=0) : W^2=W := by
  apply sub_eq_zero.mp
  apply four
  calc
    _ = (1-2*W)^2 - 1 := by noncomm_ring
    _ = 0 := by rw [h, sub_self]

theorem odd_average (C T : R) :
    visit C T + visit C (-T) = 2*(C^2-T^2) := by
  unfold visit
  noncomm_ring

theorem extract_direction (W T : R) (p : W^2=W)
    (h : visit (1-W) T + visit (1-W) (-T)=2)
    (two : ∀ x : R, 2*x=0 → x=0) : T^2 = -W := by
  rw [odd_average] at h
  apply sub_eq_zero.mp
  apply two
  calc
    _ = 2 - 2*((1-W)^2-T^2) + 2*(W^2-W) := by
      rw [show (2 : R) = 1 + 1 from (one_add_one_eq_two).symm]
      noncomm_ring
    _ = 0 := by rw [h,p]; noncomm_ring

def contrast (C T S : R) :=
  visit C (T+S) - visit C (T-S) - visit C (-T+S) + visit C (-T-S)

theorem pair_identity (C T S : R) :
    contrast C T S = 4*(-(T*S+S*T)) := by
  unfold contrast visit
  noncomm_ring

theorem anticommute (C T S : R) (h : contrast C T S=0)
    (four : ∀ x : R, 4*x=0 → x=0) : T*S = -(S*T) := by
  rw [pair_identity] at h
  exact eq_neg_of_add_eq_zero_left (neg_eq_zero.mp (four _ h))

theorem commute_square (T S : R) (a : T*S = -(S*T)) : T*S^2=S^2*T := by
  rw [pow_two, ← mul_assoc, a, neg_mul, mul_assoc, a, mul_neg, neg_neg, mul_assoc]

theorem commute_support (W T S : R) (p : S^2= -W) (a : T*S = -(S*T)) :
    T*W=W*T := by
  have g := commute_square T S a
  rw [p,mul_neg,neg_mul,neg_inj] at g
  exact g

theorem squares_commute (T S : R) (a : T*S = -(S*T)) : T^2*S^2=S^2*T^2 := by
  rw [pow_two T, mul_assoc, commute_square T S a, ← mul_assoc, commute_square T S a, mul_assoc]

theorem pair_mean (C W V T S : R) :
    ((C-W-V)^2 - T^2 - S^2) - ((C-W)^2-T^2) - ((C-V)^2-S^2) + C^2 =
    W*V+V*W := by noncomm_ring

theorem odd_response (T S : R) (h : T*S = -(S*T)) :
    (T+S)^2=T^2+S^2 := by
  calc
    _ = T^2+S^2+(T*S+S*T) := by noncomm_ring
    _ = T^2+S^2 := by rw [h]; noncomm_ring

theorem triple_response (T S U : R) (ts : T*S = -(S*T)) (tu : T*U = -(U*T))
    (su : S*U = -(U*S)) : (T+S+U)^2=T^2+S^2+U^2 := by
  have h : (T+S)*U = -(U*(T+S)) := by
    rw [add_mul, tu, su, mul_add, neg_add]
  rw [odd_response _ _ h, odd_response T S ts]

end Operators

theorem direction_count (c m : ℝ) (h : 2*c*m=1+c) (hm : 2 ≤ m) :
    c = 1/(2*m-1) := by
  have hn : 0 < 2*m-1 := by linarith
  apply (eq_div_iff (ne_of_gt hn)).mpr
  linarith

theorem four_percent (c m : ℝ) (h : 2*c*m=1+c) (hc : c=1/5) : m=3 := by
  rw [hc] at h
  linarith

theorem two_visit_separation (s t : ℝ) (hs : s=(3/25)^2)
    (ht : t=((5/25)^2+(1/25)^2)/2) : t-s=4/625 := by linarith

theorem lower_rail (w g e u : ℝ) (h : g-3*e ≤ 2*w*u) (hu : u ≤ 1)
    (hw : 0 ≤ w) : (g-3*e)/2 ≤ w := by nlinarith

theorem measured_error (w g e h : ℝ) (hw : (g-3*e)/2 ≤ w) (hg : 3*e < g)
    (ha : 0 ≤ h) (he : 2*h*w ≤ e) : h ≤ e/(g-3*e) := by
  apply (le_div_iff₀ (by linarith : 0 < g-3*e)).mpr
  nlinarith

theorem odd_scalar_bound (x y : ℝ) : 2*|x*y| ≤ x^2+y^2 := by
  rw [abs_mul]
  nlinarith [sq_nonneg (|x|-|y|),sq_abs x,sq_abs y]

end Records470

#print axioms Records470.half_turn_expansion
#print axioms Records470.extract_projection
#print axioms Records470.odd_average
#print axioms Records470.extract_direction
#print axioms Records470.pair_identity
#print axioms Records470.anticommute
#print axioms Records470.commute_square
#print axioms Records470.commute_support
#print axioms Records470.squares_commute
#print axioms Records470.pair_mean
#print axioms Records470.odd_response
#print axioms Records470.triple_response
#print axioms Records470.direction_count
#print axioms Records470.four_percent
#print axioms Records470.two_visit_separation
#print axioms Records470.lower_rail
#print axioms Records470.measured_error
#print axioms Records470.odd_scalar_bound
