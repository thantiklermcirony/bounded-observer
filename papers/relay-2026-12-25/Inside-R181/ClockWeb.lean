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
namespace ClockWeb

/- Finite history spaces. The span argument works over an arbitrary field. -/
section Histories
variable {𝕜 A V : Type*} [Field 𝕜] [AddCommGroup V] [Module 𝕜 V]
variable (op : A → V →ₗ[𝕜] V) (v : V)

def state : List A → V
  | [] => v
  | a :: w => op a (state w)

def seen (n : ℕ) : Submodule 𝕜 V :=
  Submodule.span 𝕜 { x | ∃ w : List A, w.length ≤ n ∧ state op v w = x }

theorem occurs (n : ℕ) (w : List A) (h : w.length ≤ n) :
    state op v w ∈ seen op v n := Submodule.subset_span ⟨w,h,rfl⟩

theorem nextSpan (a : A) (n : ℕ) :
    seen op v n ≤ (seen op v (n+1)).comap (op a) := by
  apply Submodule.span_le.mpr
  rintro x ⟨w,hw,rfl⟩
  change state op v (a::w) ∈ seen op v (n+1)
  exact occurs op v _ _ (by simpa using hw)

theorem plateau (n : ℕ) (h : seen op v (n+1) = seen op v n) (w : List A) :
    state op v w ∈ seen op v n := by
  induction w with
  | nil => exact occurs op v _ _ (by simp)
  | cons a w ih =>
    rw [← h]
    exact nextSpan op v a n ih

variable {W : Type*} [AddCommGroup W] [Module 𝕜 W]
variable (other : A → W →ₗ[𝕜] W) (u : W) (j : V →ₗ[𝕜] W)

theorem predicts (n : ℕ) (h : seen op v (n+1) = seen op v n)
    (fit : ∀ w : List A, w.length ≤ n+1 → j (state op v w) = state other u w)
    (w : List A) : j (state op v w) = state other u w := by
  induction w with
  | nil => exact fit [] (by simp)
  | cons a w ih =>
    have eq : seen op v n ≤ LinearMap.ker ((j.comp (op a)) - (other a).comp j) := by
      apply Submodule.span_le.mpr
      rintro x ⟨l,hl,rfl⟩
      change ((j.comp (op a)) - (other a).comp j) (state op v l) = 0
      rw [LinearMap.sub_apply,LinearMap.comp_apply,LinearMap.comp_apply,
        sub_eq_zero,fit l (by omega)]
      exact fit (a::l) (by simpa using hl)
    have hh := LinearMap.mem_ker.mp (eq (plateau op v n h w))
    rw [LinearMap.sub_apply,LinearMap.comp_apply,LinearMap.comp_apply,sub_eq_zero,ih] at hh
    exact hh

end Histories

/- Cycle count once the rank bounds of Signs §2 have been supplied. -/
theorem halfSites {ι : Type*} (freq : Finset ι) (r k : ι → ℕ) (m n : ℕ)
    (dim : ∑ i ∈ freq, r i = n)
    (rank : ∀ i ∈ freq, k i ≤ r i)
    (twice : 2*m ≤ ∑ i ∈ freq, k i) : m ≤ n/2 := by
  have h := sum_le_sum rank
  omega

theorem orientation (a b c : ℝ) (ha : a^2=1) (hb : b^2=1) (hc : c^2=1) :
    (a*b)*(b*c)*(c*a)=1 := by
  calc
    _ = a^2*b^2*c^2 := by ring
    _ = _ := by rw [ha,hb,hc]; ring

theorem loopDiff (common sign product : ℝ) :
    (common+2*sign*product)-(common-2*sign*product)=4*sign*product := by ring

theorem localPair (x y z : ℝ) (h : y^2 < z^2) :
    x-z^2 < x-y^2 := by linarith

theorem splitPlane (p q : ℝ) :
    (3*p/5+4*q/5)^2+(-4*p/5+3*q/5)^2=p^2+q^2 := by ring

/- Positive spring residual in an unknown site basis. -/
theorem springThreshold (a b w x y : ℝ) (ha : 0 < a) (hw : 0 ≤ w)
    (hw' : w ≤ b) (hx : a ≤ x) (hy : a ≤ y) (sep : b^2 < 2*a^2) :
    w^2 < x^2+y^2 := by nlinarith

theorem singleNeighbour {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i)
    (eq : (∑ i ∈ s, w i)^2 = ∑ i ∈ s, w i^2) :
    ∀ i ∈ s, ∀ j ∈ s, w i > 0 → w j > 0 → i = j := by
  classical
  have aux : ∀ i ∈ s, w i^2 ≤ w i * ∑ k ∈ s, w k := by
    intro i hi
    rw [sq]
    exact mul_le_mul_of_nonneg_left (single_le_sum pos hi) (pos i hi)
  intro i hi j hj pi pj
  by_contra ne
  have lt : w i^2 < w i * ∑ k ∈ s, w k := by
    have sub : ({i,j} : Finset ι) ⊆ s := by
      intro k hk
      rw [mem_insert, mem_singleton] at hk
      rcases hk with rfl | rfl
      · exact hi
      · exact hj
    have h := sum_le_sum_of_subset_of_nonneg sub (f := w) (fun t ht _ => pos t ht)
    rw [sum_pair ne] at h
    rw [sq]
    exact mul_lt_mul_of_pos_left (by linarith) pi
  have q := sum_lt_sum aux ⟨i,hi,lt⟩
  rw [← sum_mul,← sq,eq] at q
  exact (lt_irrefl _ q)

theorem kineticError (v p b x : ℝ) :
    -(v-p)^2/2 + b*x*(v-p)/2 ≤ b^2*x^2/8 := by
  nlinarith [sq_nonneg (2*(v-p)-b*x)]

theorem squeeze (r : ℝ) (h : r = 1/2) :
    (1-2*r/(1+r^2))^3 = 1/125 := by rw [h]; norm_num

theorem echoMargin (a e r : ℝ) (ha : 894/10000 ≤ a)
    (he : e ≤ 81/10000) (hr : r ≤ 17/100000) : 8/100 < a-e-r := by linarith

theorem earlyLate (x : ℝ) : ((x-2*x)-x)^2/4 = x^2 := by ring

end ClockWeb

#print axioms ClockWeb.occurs
#print axioms ClockWeb.nextSpan
#print axioms ClockWeb.plateau
#print axioms ClockWeb.predicts
#print axioms ClockWeb.halfSites
#print axioms ClockWeb.orientation
#print axioms ClockWeb.loopDiff
#print axioms ClockWeb.localPair
#print axioms ClockWeb.splitPlane
#print axioms ClockWeb.springThreshold
#print axioms ClockWeb.singleNeighbour
#print axioms ClockWeb.kineticError
#print axioms ClockWeb.squeeze
#print axioms ClockWeb.echoMargin
#print axioms ClockWeb.earlyLate
