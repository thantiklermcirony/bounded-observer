import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace ReturnLaw

/- Finite sums of distinct exponential samples. No order on the field is needed. -/
theorem invertSamples {K : Type*} [Field K] (S : Finset K) (w : K → K)
    (seen : ∀ n : ℕ, n < S.card → (∑ x ∈ S, w x * x^n) = 0) :
    ∀ x ∈ S, w x = 0 := by
  classical
  induction S using Finset.induction_on generalizing w with
  | empty => simp
  | @insert a S ha ih =>
    have old : ∀ x ∈ S, w x * (x-a) = 0 := by
      apply ih (fun x => w x * (x-a))
      intro n hn
      have h0 := seen n (by rw [card_insert_of_notMem ha]; omega)
      have h1 := seen (n+1) (by rw [card_insert_of_notMem ha]; omega)
      rw [sum_insert ha] at h0 h1
      have simpEq (x : K) :
          w x * (x-a) * x^n = w x * x^(n+1) - a*(w x*x^n) := by ring
      simp only [simpEq,sum_sub_distrib,← mul_sum]
      rw [pow_succ] at h1
      linear_combination h1 - a*h0
    have zero : ∀ x ∈ S, w x = 0 := by
      intro x hx
      exact (mul_eq_zero.mp (old x hx)).resolve_right
        (sub_ne_zero.mpr (ne_of_mem_of_not_mem hx ha))
    intro x hx
    rcases mem_insert.mp hx with hx|hx
    · subst x
      have t := seen 0 (by simp)
      rw [sum_insert ha, sum_eq_zero (fun y hy => by rw [zero y hy,zero_mul])] at t
      simpa using t
    · exact zero _ hx

/- The imaginary height is held fixed. Each period contributes to the
   positive integer multiples of itself, including the first. -/
def hits (x d : ℝ) : Prop := ∃ n : ℕ, 1 ≤ n ∧ x = n*d

theorem earlier {x d : ℝ} (hd : 0 < d) (h : hits x d) : d ≤ x := by
  obtain ⟨n, hn, rfl⟩ := h
  exact le_mul_of_one_le_left hd.le (by exact_mod_cast hn)

open scoped Classical in
theorem periods (S : Finset ℝ) (w : ℝ → ℝ)
    (pos : ∀ d ∈ S, 0 < d)
    (eq : ∀ x ∈ S, (∑ d ∈ S, if hits x d then w d else 0) = 0) :
    ∀ d ∈ S, w d = 0 := by
  classical
  by_contra! fail
  obtain ⟨d,hd,hw⟩ := fail
  let A := S.filter (fun j => w j ≠ 0)
  have hn : A.Nonempty := ⟨d,mem_filter.mpr ⟨hd,hw⟩⟩
  let x := A.min' hn
  have hx : x ∈ A := min'_mem A hn
  obtain ⟨hs,hne⟩ := mem_filter.mp hx
  have u := eq x hs
  rw [sum_eq_single_of_mem x hs] at u
  · have hitsSelf : hits x x := ⟨1,le_rfl,by simp⟩
    exact hne (by simpa [hitsSelf] using u)
  · intro y hy hyx
    split
    · rename_i h
      by_contra bad
      have l : x ≤ y := min'_le A y (mem_filter.mpr ⟨hy,bad⟩)
      exact hyx (le_antisymm (earlier (pos y hy) h) l)
    · rfl

theorem positiveSlope {x y : ℝ} (hx : 0 < x) (hy : 0 < y)
    (h : x/(1+x) = y/(1+y)) : x = y := by
  have e := (div_eq_div_iff (by positivity : 1+x ≠ 0) (by positivity : 1+y ≠ 0)).mp h
  linarith

theorem recoverCoupling (z b k : ℝ) (hz : 0 < z) (hb : 0 < b) (hk : 0 < k) :
    let r := z*b*k/(1+z*b*k)
    r/((1-r)*z*k) = b := by
  dsimp
  have h : 1 - z*b*k/(1+z*b*k) = 1/(1+z*b*k) := by field_simp; ring
  rw [h]
  field_simp

theorem shapeFactor (r s c : ℝ) (unit : c^2+s^2=1) (h : r^2 ≠ 1) :
    ((1-r^2*(c^2-s^2))^2+(2*r^2*c*s)^2)/(1-r^2)^2 =
      1+4*r^2/(1-r^2)^2*s^2 := by
  have d : (1-r^2)^2 ≠ 0 := pow_ne_zero 2 (sub_ne_zero.mpr h.symm)
  field_simp
  linear_combination (r^4*(c^2+s^2+1)-2*r^2)*unit

theorem collisionExample :
    (1+4*(1/2:ℝ)^2/(1-(1/2:ℝ)^2)^2*(1/2)) = 17/9 ∧
    (1+4*(3/4:ℝ)^2/(1-(3/4:ℝ)^2)^2) = 625/49 := by
  norm_num

/- Uniform inverse-inertia estimate. a=S/M and t=b_max*(p/M)^2. -/
theorem curvature {a t : ℝ} (ha : 0 ≤ a) (ht : 0 ≤ t) :
    (1+t)/(1+t+a) - 1/(1+a) ≤ t/4 := by
  field_simp
  nlinarith [mul_nonneg ht (sq_nonneg (a-1)), mul_nonneg (sq_nonneg t) ha]

theorem foldBound (x : ℝ) (hx : 0 ≤ x) :
    -1/4 ≤ (1-3*x)/(1+x)^3 := by
  rw [le_div_iff₀ (by positivity : 0 < (1+x)^3)]
  nlinarith [mul_nonneg (sq_nonneg (x-1)) (show 0 ≤ x+5 by linarith)]

theorem twoVelocities (y x : ℝ) :
    y*x-x^2/2+y^2/(2*(1+x^2)) =
      (y^2+1)/2-(x^2-y*x+1)^2/(2*(1+x^2)) := by
  field_simp
  ring

/- Matching functions can be arbitrary. These are the three unordered
   lists in the exchange comparison. k0 multiplies all wave numbers. -/
theorem matchedProducts (k : ℝ) (f : ℝ → ℝ) :
    f (k/2*(1/16))+f (k*(1/8))+f (2*k*(1/32)) =
      f (k/2*(1/8))+f (k*(1/32))+f (2*k*(1/16)) := by
  rw [show k/2*(1/16)=k*(1/32) by ring,show k/2*(1/8)=2*k*(1/32) by ring,
      show 2*k*(1/16)=k*(1/8) by ring]
  ring

theorem differentJointMoment (k : ℝ) (hk : 0 < k) :
    k/2*(1/16)^2+k*(1/8)^2+2*k*(1/32)^2 >
    k/2*(1/8)^2+k*(1/32)^2+2*k*(1/16)^2 := by
  linarith

theorem slowResult (s r err : ℝ)
    (hs : 564/1000 ≤ s) (hr : 1414/1000 ≤ r)
    (he : err ≤ 3/100000) :
    1/64 < s*r/29 - (3/5)^2/32 - err := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr hr)]

theorem exchangeStatic (a e : ℝ) (ha : 0 ≤ a)
    (h : a^2 ≤ 93/10000+(7/100)^2/4)
    (he : 0 ≤ e) (ee : e ≤ 51/100000) :
    (a+e/2)^2 < 11/1000 := by
  have b : a < 103/1000 := by nlinarith
  nlinarith

theorem exchangeFeedback (a e : ℝ) (ha : 0 ≤ a)
    (h : a^2 < 11/1000) (he : 0 ≤ e) (ee : e ≤ 84/10000) :
    (a+e)^2 < 15/1000 := by
  have b : a < 105/1000 := by nlinarith
  nlinarith

theorem antiChance (x : ℝ) (hx : 104/1000-8/10000-2*3/100000-2/1000000 < x) :
    1/400 < (1/2)*(1/2)*x^2 := by
  nlinarith

theorem gateDecision (a b : ℝ) (ha : a ≤ 1) (hb : 0 ≤ b)
    (hit : 929/1000 < a) (miss : b < 7/1000) :
    3*(1-a)^2 < 16/1000 ∧ 3*b^2 < 15/100000 := by
  constructor <;> nlinarith

end ReturnLaw
#print axioms ReturnLaw.invertSamples
#print axioms ReturnLaw.earlier
#print axioms ReturnLaw.periods
#print axioms ReturnLaw.positiveSlope
#print axioms ReturnLaw.recoverCoupling
#print axioms ReturnLaw.shapeFactor
#print axioms ReturnLaw.collisionExample
#print axioms ReturnLaw.curvature
#print axioms ReturnLaw.foldBound
#print axioms ReturnLaw.twoVelocities
#print axioms ReturnLaw.matchedProducts
#print axioms ReturnLaw.differentJointMoment
#print axioms ReturnLaw.slowResult
#print axioms ReturnLaw.exchangeStatic
#print axioms ReturnLaw.exchangeFeedback
#print axioms ReturnLaw.antiChance
#print axioms ReturnLaw.gateDecision
