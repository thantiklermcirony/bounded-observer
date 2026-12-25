import Mathlib.Tactic.Abel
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
namespace RelativeTick

/- Finite sums of distinct exponential samples. No order on the field is needed. -/
theorem gridZero {K : Type*} [Field K] (S : Finset K) (w : K → K)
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



theorem gridWeights {K : Type*} [Field K] (S : Finset K) (p : K → K) (u : K)
    (h : ∀ k : ℕ, k < S.card → (∑ x ∈ S, p x * x^k) = u * ∑ x ∈ S, x^k) :
    ∀ x ∈ S, p x = u := by
  intro x hx
  apply sub_eq_zero.mp
  apply gridZero S (fun y => p y - u) _ x hx
  intro k hk
  simp only [sub_mul, sum_sub_distrib, ← mul_sum, h k hk, sub_self]

theorem shiftFactor {M : Type*} [Monoid M] (w u g s : M)
    (eq : w = u*g) (hc : u*s = s*u) :
    w*s = u*(g*s) ∧ s*w = u*(s*g) := by
  rw [eq, ← mul_assoc, ← mul_assoc, ← hc, mul_assoc u s]
  exact ⟨rfl,rfl⟩

theorem splitSum {R : Type*} [Ring R] (w v s : R) :
    (v*s + s*v)*w = (v*w*s+s*(v*w))-v*(w*s-s*w) := by
  simp only [mul_assoc, add_mul, mul_sub]
  abel

theorem constantSupport (p q : ℝ) (e : p + q = 0) (a : p = q) :
    p = 0 ∧ q = 0 := by constructor <;> linarith

theorem energyPrice (a b δ d E : ℝ) (ha : d*δ ≤ 2*a) (hb : d*δ ≤ 2*b)
    (he : a+b = E) :
    d*δ ≤ E ∧ (E = d*δ → a = b) := by
  constructor
  · linarith
  · intro eq
    linarith

theorem deltaPairs (j k d δ : ℝ) (pos : 0 < δ) (e : j*δ+k*δ = d*δ) :
    k = d-j := by
  rw [← add_mul] at e
  have h := mul_right_cancel₀ pos.ne' e
  linarith

theorem halfPhase (a b c d : ℝ) :
    (a*c+b*d)^2 + (a*d-b*c)^2 = (a*c-b*d)^2 + (a*d+b*c)^2 := by ring

theorem mixture {ι : Type*} (s : Finset ι) (p y : ι → ℝ)
    (prob : ∀ i ∈ s, 0 ≤ p i) (norm : (∑ i ∈ s, p i) = 1) :
    (∑ i ∈ s, p i*y i)^2 ≤ ∑ i ∈ s, p i*(y i)^2 := by
  let m := ∑ i ∈ s, p i*y i
  have h : ∑ i ∈ s, (2*m*(p i*y i)-m^2*p i) ≤ ∑ i ∈ s, p i*(y i)^2 := by
    apply sum_le_sum
    intro i hi
    nlinarith [mul_nonneg (prob i hi) (sq_nonneg (y i-m))]
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, norm] at h
  change 2*m*m - m^2*1 ≤ _ at h
  change m^2 ≤ _
  linarith

theorem bandTest (q c η r β : ℝ) (hη : 1-η ≤ q) (hc : -1 ≤ c)
    (window : q*c - (1-q) ≤ r) (half : r ≤ β) :
    (1-η)*c-η ≤ β := by nlinarith

theorem noiseTest (a b f t c η : ℝ)
    (pt : 0 ≤ t) (ha : a^2 ≤ t^2) (hb : b^2 ≤ t^2) (hf : f^2 ≤ t^2)
    (signal : (1-η)*c - η ≤ a+b+f) :
    (1-η)*c - η ≤ 3*t := by
  have h1 : a ≤ t := by nlinarith
  have h2 : b ≤ t := by nlinarith
  have h3 : f ≤ t := by nlinarith
  linarith

theorem pooledLoss (a b f η : ℝ)
    (signal : (1-η)*(31/32)-η ≤ a+b+f) :
    395/1323 ≤ a^2+b^2+f^2+η := by
  nlinarith [sq_nonneg (a-16/63), sq_nonneg (b-16/63), sq_nonneg (f-16/63)]

theorem trialFloor (loss bias actual : ℝ) (bound : 395/1323 ≤ loss)
    (calib : loss/4 - bias ≤ actual) :
    395/5292 - bias ≤ actual := by linarith

end RelativeTick

#print axioms RelativeTick.gridZero
#print axioms RelativeTick.gridWeights
#print axioms RelativeTick.shiftFactor
#print axioms RelativeTick.splitSum
#print axioms RelativeTick.constantSupport
#print axioms RelativeTick.energyPrice
#print axioms RelativeTick.deltaPairs
#print axioms RelativeTick.halfPhase
#print axioms RelativeTick.mixture
#print axioms RelativeTick.bandTest
#print axioms RelativeTick.noiseTest
#print axioms RelativeTick.pooledLoss
#print axioms RelativeTick.trialFloor
