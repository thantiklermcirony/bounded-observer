import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace FourPaths

section Algebra
variable {R : Type*} [Ring R]

def gap (a b : R) := a*b - b*a

theorem swap (a b : R) : gap b a = -gap a b := by
  unfold gap
  noncomm_ring

/-- The odd term in one pulse reverses sign across the commutator. -/
theorem sandwich (a b c : R) (left : a*c=1) (right : c*a=1)
    (central : (a+c)*b=b*(a+c)) :
    a * gap a b * a = gap a b := by
  have h : a*b-b*a = b*c-c*b := by
    rw [add_mul,mul_add] at central
    exact sub_eq_sub_iff_add_eq_add.mpr (by rw [add_comm (b*c)]; exact central)
  unfold gap
  rw [h, mul_sub, sub_mul, ← mul_assoc a c b, left, one_mul, mul_assoc a (b*c) a,
    mul_assoc b c a, right, mul_one]
  exact h

theorem reverseHold (a b c : R) (left : b*c=1) (right : c*b=1)
    (central : (b+c)*a=a*(b+c)) :
    b * gap a b * b = gap a b := by
  have h := sandwich b a c left right central
  rw [swap, mul_neg, neg_mul, neg_inj] at h
  exact h

theorem four (a b c d : R)
    (ac : a*c=1) (ca : c*a=1) (bd : b*d=1) (db : d*b=1)
    (first : (a+c)*b=b*(a+c)) (second : (b+d)*a=a*(b+d)) :
    a*a*b*a-a*b*a*a = b*a*b*b-b*b*a*b := by
  calc
    _ = a * gap a b * a := by unfold gap; noncomm_ring
    _ = gap a b := sandwich a b c ac ca first
    _ = b * gap a b * b := (reverseHold a b d bd db second).symm
    _ = _ := by unfold gap; noncomm_ring

end Algebra

theorem threeSquares (x y z : ℝ) :
    (x+y+z)^2 ≤ 3*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (x-y), sq_nonneg (x-z), sq_nonneg (y-z)]

theorem floorBound (x y z t : ℝ) (ht : 0 ≤ t) (h : t ≤ x+y+z) :
    t^2/9 ≤ (x^2+y^2+z^2)/3 := by
  nlinarith [threeSquares x y z, mul_nonneg (sub_nonneg.mpr h)
    (show 0 ≤ x+y+z+t by linarith)]

section Vectors
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem overlaps (a b c d : E) (rel : a-b=c-d) (unit : ‖a‖=1) :
    1 ≤ ‖inner ℂ a b‖ + ‖inner ℂ a c‖ + ‖inner ℂ a d‖ := by
  have eq : a = b + c - d := by
    rw [add_sub_assoc, ← rel, add_sub_cancel]
  calc
    (1:ℝ) = ‖inner ℂ a a‖ := by simp [inner_self_eq_norm_sq_to_K, unit]
    _ = ‖inner ℂ a b + inner ℂ a c - inner ℂ a d‖ := by
      rw [← inner_add_right, ← inner_sub_right, ← eq]
    _ ≤ _ := (norm_sub_le _ _).trans (add_le_add_left (norm_add_le _ _) _)

theorem ninth (a b c d : E) (rel : a-b=c-d) (unit : ‖a‖=1) :
    1/9 ≤ (‖inner ℂ a b‖^2 + ‖inner ℂ a c‖^2 + ‖inner ℂ a d‖^2)/3 := by
  simpa using floorBound _ _ _ 1 (by norm_num) (overlaps a b c d rel unit)

theorem against (x a b c d : E) (rel : a-b=c-d) :
    ‖inner ℂ x a‖ ≤ ‖inner ℂ x b‖ + ‖inner ℂ x c‖ + ‖inner ℂ x d‖ := by
  have eq : a = b + c - d := by rw [add_sub_assoc, ← rel, add_sub_cancel]
  rw [eq, inner_sub_right, inner_add_right]
  exact (norm_sub_le _ _).trans (add_le_add_left (norm_add_le _ _) _)

theorem slide (x y z : E) (e : ℝ) (hx : ‖x‖=1) (hz : ‖y-z‖ ≤ e) :
    ‖inner ℂ x y‖ ≤ ‖inner ℂ x z‖ + e := by
  have h : ‖inner ℂ x (y-z)‖ ≤ ‖x‖ * ‖y-z‖ := norm_inner_le_norm x (y-z)
  rw [inner_sub_right, hx, one_mul] at h
  exact sub_le_iff_le_add'.mp ((norm_sub_norm_le _ _).trans (h.trans hz))

/-- Directly from the two ring identities and inverses to the measured bound. -/
theorem law (a b c d : Module.End ℂ E) (x : E)
    (ac : a*c=1) (ca : c*a=1) (bd : b*d=1) (db : d*b=1)
    (first : (a+c)*b=b*(a+c)) (second : (b+d)*a=a*(b+d))
    (unit : ‖(a*a*b*a) x‖=1) :
    1/9 ≤ (‖inner ℂ ((a*a*b*a) x) ((a*b*a*a) x)‖^2 +
             ‖inner ℂ ((a*a*b*a) x) ((b*a*b*b) x)‖^2 +
             ‖inner ℂ ((a*a*b*a) x) ((b*b*a*b) x)‖^2)/3 := by
  apply ninth _ _ _ _ _ unit
  exact DFunLike.congr_fun (four a b c d ac ca bd db first second) x

end Vectors

theorem parallel (a b c d : ℝ) (eq : a-b=c-d) (ha : 1 ≤ a)
    (x y z : ℝ) (hb : b ≤ x) (hc : c ≤ y) (hd : -d ≤ z) :
    1 ≤ x+y+z := by linarith

theorem imperfect (x y z r e : ℝ) (h : 0 ≤ 1-3*e-e^2/2)
    (own : 1-e^2/2 ≤ r) (others : r ≤ (x+e)+(y+e)+(z+e)) :
    (1-3*e-e^2/2)^2 /9 ≤ (x^2+y^2+z^2)/3 :=
  floorBound x y z _ h (by linarith)

theorem decision (a b c : ℝ) (h : 1/9 ≤ (a+b+c)/3) :
    ((1-a)/2+(1-b)/2+(1-c)/2)/3 ≤ 4/9 := by linarith

end FourPaths
#print axioms FourPaths.swap
#print axioms FourPaths.sandwich
#print axioms FourPaths.reverseHold
#print axioms FourPaths.four
#print axioms FourPaths.threeSquares
#print axioms FourPaths.floorBound
#print axioms FourPaths.overlaps
#print axioms FourPaths.ninth
#print axioms FourPaths.against
#print axioms FourPaths.slide
#print axioms FourPaths.law
#print axioms FourPaths.parallel
#print axioms FourPaths.imperfect
#print axioms FourPaths.decision
