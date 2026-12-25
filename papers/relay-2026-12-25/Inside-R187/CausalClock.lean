import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Finset
namespace CausalClock
set_option maxHeartbeats 3200000
set_option maxRecDepth 8000


/- The two equations are the retained-work cross term at two remote inputs. -/
theorem vanish {K : Type} [Field K] (a b p q : K)
    (h : a = p*b) (g : a = q*b) (w : p ≠ q) : a = 0 ∧ b = 0 := by
  have e : (p-q)*b = 0 := by rw [sub_mul, ← h, ← g, sub_self]
  have hb := (mul_eq_zero.mp e).resolve_left (sub_ne_zero.mpr w)
  exact ⟨by rw [h,hb,mul_zero],hb⟩

/- v and w can be a nonzero conditional packet and its complex conjugate.
   No inner-product convention is needed. -/
theorem packetBound {K I P : Type} [Field K] [Fintype I] [Fintype P]
    (v w : I → P → K)
    (diag : ∀ i, (∑ p, v i p * w i p) ≠ 0)
    (off : ∀ i j, i ≠ j → (∑ p, v i p * w j p) = 0) :
    Fintype.card I ≤ Fintype.card P := by
  classical
  have indep : LinearIndependent K v := by
    rw [Fintype.linearIndependent_iff]
    intro g h i
    have e : ∑ j, g j * (∑ p, v j p * w i p) = 0 := by
      simp_rw [mul_sum, ← mul_assoc]
      rw [sum_comm]
      apply sum_eq_zero
      intro p _
      have hp := congrFun h p
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hp
      rw [← sum_mul, hp, zero_mul]
    rw [sum_eq_single i] at e
    · exact (mul_eq_zero.mp e).resolve_right (diag i)
    · intro j _ hji
      rw [off j i hji, mul_zero]
    · simp
  simpa only [Module.finrank_fintype_fun_eq_card] using indep.fintype_card_le_finrank

theorem roundTrip {K I P Q : Type} [Field K] [Fintype I] [Fintype P] [Fintype Q]
    (v w : I → P → K) (r s : I → Q → K) (p q : I → I → K)
    (din : ∀ i, (∑ t, v i t * w i t) ≠ 0)
    (dout : ∀ i, (∑ t, r i t * s i t) ≠ 0)
    (a : ∀ i j, (∑ t, v i t * w j t) = p i j * (∑ t, r i t * s j t))
    (b : ∀ i j, (∑ t, v i t * w j t) = q i j * (∑ t, r i t * s j t))
    (diff : ∀ i j, i ≠ j → p i j ≠ q i j) :
    Fintype.card I ≤ Fintype.card P ∧ Fintype.card I ≤ Fintype.card Q := by
  constructor
  · apply packetBound v w din
    intro i j h
    exact (vanish _ _ _ _ (a i j) (b i j) (diff i j h)).1
  · apply packetBound r s dout
    intro i j h
    exact (vanish _ _ _ _ (a i j) (b i j) (diff i j h)).2

theorem pairPhase (u v t s x y z : ℝ) :
    let q := fun (a b c : ℝ) => u + v*a + t*b + s*c + x*a*b + y*b*c + z*a*c
    let f := fun b c => q 1 b c - q (-1) b c
    f 1 1 + f (-1) (-1) - f 1 (-1) - f (-1) 1 = 0 := by
  dsimp
  ring

theorem cubicResponse (a b c d : ℝ) :
    let f := fun x => a + b*x + c*x^2 + d*x^3
    f 3 - 3*f 1 + 3*f (-1) - f (-3) = 48*d := by
  dsimp
  ring

theorem phaseModulus (a b c d : ℂ) (h : a*b = c*d) :
    (a*b*star (c*d)).re = Complex.normSq (c*d) := by
  rw [h]
  simp [Complex.normSq_apply]
  ring

theorem causalGap (d e f : ℝ) (h : 0.99995 < d) (tri : d ≤ e+f) :
    0.499975 < e ∨ 0.499975 < f := by
  by_contra! bad
  linarith

theorem testSigns (a b u v : ℝ) (x : a < -0.999) (y : 0.999 < b)
    (hu : u - a ≤ 0.48) (hv : b - v ≤ 0.24) :
    u < -1/2 ∧ 1/2 < v := by constructor <;> linarith

theorem gramCost : (0.866 : ℝ) * (1+(22/7)^2/64) < 1 := by norm_num


theorem linearField (v a b c d : ℂ) :
    ((v*a*c)*(v*b*d)*star ((v*a*d)*(v*b*c))).re ≥ 0 := by
  rw [phaseModulus _ _ _ _ (by ring)]
  exact Complex.normSq_nonneg _

theorem pulseSafety : (4:ℝ) - (4+16*(3/2)+24*(3/2)^2)/36 > 0 ∧
    (8:ℝ) - (8+4*(3/2)+24*(3/2)^2)/36 > 0 := by norm_num

theorem patchTest (p q : ℝ) :
    q*(1-2*p+q)-(p-q)^2 = q-p^2 := by ring

theorem patchThreshold (q r z : ℝ) (h : 0 < q*z + 2*r^2) :
    (1:ℝ)/3 < q*z/(q*z+2*r^2) ↔ r^2 < q*z := by
  rw [lt_div_iff₀ h]
  constructor <;> intro e <;> linarith

theorem patchNoise (p q a b : ℝ) :
    a^2+2*a*(b-a)*p+(b-a)^2*q - (a+(b-a)*p)^2 = (b-a)^2*(q-p^2) := by ring

theorem fieldGram {I : Type} (s : Finset I) (x : I → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, (x i - x j)^2) =
      2 * ((s.card : ℝ) * (∑ i ∈ s, x i ^ 2) - (∑ i ∈ s, x i)^2) := by
  simp_rw [sub_sq, sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul]
  rw [← sum_mul, ← mul_sum, ← mul_sum]
  ring

theorem recordFloor (p q t : ℝ) (hp : 0.55277 < p) (hq : q < 0.000000023)
    (ht : t ≤ 0.0000105) : 0.55275 < (p-q)-t := by linarith


theorem varianceStep (x y r : ℝ) (h : r^2 ≤ (1-x^2)*(1-y^2)) (s : x*y ≤ 1) :
    r ≤ 1-x*y := by
  by_contra! w
  have hp := mul_pos (sub_pos.mpr w) (show 0 < r + (1-x*y) by linarith)
  nlinarith [sq_nonneg (x-y)]

theorem driftBound (x y z t r s d : ℝ)
    (h : r^2 ≤ (1-x^2)*(1-y^2)) (g : s^2 ≤ (1-z^2)*(1-t^2))
    (p : x*y ≤ 1) (q : z*t ≤ 1) (w : d ≤ r+s) :
    (d+x*y+z*t)/2 ≤ 1 := by
  linarith [varianceStep x y r h p,varianceStep z t s g q]

theorem extreme (x y d t : ℝ) (a : d ≤ x+y) (b : d+x+y ≤ 2) (c : 0 ≤ d)
    (h : 2*t = x^2+y^2-d^2) : -(1:ℝ)/4 ≤ t := by
  by_cases s : x+y ≤ 1
  · nlinarith [sq_nonneg (x-y),mul_nonneg (show 0 ≤ 1-d by linarith) (show 0 ≤ 1+d by linarith)]
  · nlinarith [sq_nonneg (x-y),mul_nonneg (show 0 ≤ 1-d by linarith) (show 0 ≤ 1+d by linarith),
      mul_nonneg (show 0 ≤ x+y-1 by linarith) (show 0 ≤ x+y+1 by linarith)]

theorem robustDecision (x y d t : ℝ) (w : t < -0.999) (h : 2*t = x^2+y^2-d^2)
    (p : -t ≤ x*y) (a : 0 ≤ d) (b : 0 ≤ x+y) : 1.998 < (d+x+y)/2 := by
  have z : 1.998 < d := by
    by_contra! r
    nlinarith [sq_nonneg (x-y)]
  have u : 1.998 < x+y := by
    by_contra! r
    nlinarith [sq_nonneg (x-y),
      mul_nonneg (show 0 ≤ 1.998-(x+y) by linarith) (show 0 ≤ 1.998+(x+y) by linarith)]
  linarith


/- Squared row difference w, total row sum s, determinant modulus d. -/
theorem forcedInfluence (w s d r x : ℝ) (hw : 0 ≤ w) (budget : w+s ≤ 8)
    (det : 4*d^2 ≤ w*s) (score : 1 ≤ r) (upper : 2*(r-1) ≤ d)
    (dist : w ≤ 8*x) (branch : x ≤ 1/2) :
    (r-1)^2 ≤ 4*x*(1-x) := by
  have h1 : 4*(r-1)^2 ≤ d^2 := by
    nlinarith [mul_nonneg (show 0 ≤ d-2*(r-1) by linarith)
      (show 0 ≤ d+2*(r-1) by linarith)]
  have h2 : w*s ≤ w*(8-w) := by
    exact mul_le_mul_of_nonneg_left (by linarith) hw
  have h3 : w*(8-w) ≤ 64*x*(1-x) := by
    nlinarith [mul_nonneg (show 0 ≤ 8*x-w by linarith)
      (show 0 ≤ 8-8*x-w by linarith)]
  linarith

theorem forcedFloors :
    (4:ℝ)*0.6843^2*(1-0.6843^2) < 0.998^2 ∧
    (4:ℝ)*0.2588^2*(1-0.2588^2) < 0.5^2 ∧
    (4:ℝ)*0.01^2*(1-0.01^2) < 0.02^2 := by norm_num

theorem hiddenChoice (a b c d : ℂ) (h : a=c) (k : b=d) :
    a*d - b*c = 0 := by rw [h,k]; ring

end CausalClock

#print axioms CausalClock.vanish
#print axioms CausalClock.packetBound
#print axioms CausalClock.roundTrip
#print axioms CausalClock.pairPhase
#print axioms CausalClock.cubicResponse
#print axioms CausalClock.phaseModulus
#print axioms CausalClock.causalGap
#print axioms CausalClock.testSigns
#print axioms CausalClock.gramCost
#print axioms CausalClock.linearField
#print axioms CausalClock.pulseSafety
#print axioms CausalClock.patchTest
#print axioms CausalClock.patchThreshold
#print axioms CausalClock.patchNoise
#print axioms CausalClock.fieldGram
#print axioms CausalClock.recordFloor
#print axioms CausalClock.varianceStep
#print axioms CausalClock.driftBound
#print axioms CausalClock.extreme
#print axioms CausalClock.robustDecision
#print axioms CausalClock.forcedInfluence
#print axioms CausalClock.forcedFloors
#print axioms CausalClock.hiddenChoice
