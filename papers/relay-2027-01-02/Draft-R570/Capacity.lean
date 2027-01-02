import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Group

namespace Capacity
open Finset

variable {G : Type*} [Group G]
def edge (v : ℕ → G) (t : ℕ) : G := v (t+1) * (v t)⁻¹
def walk (v : ℕ → G) : ℕ → G
  | 0 => 1
  | n+1 => edge v n * walk v n
theorem history (v : ℕ → G) (n : ℕ) : walk v n = v n * (v 0)⁻¹ := by
  induction n with
  | zero => simp [walk]
  | succ n ih => rw [walk, ih, edge]; group

theorem reverse_return (v : ℕ → G) (n : ℕ) :
    (v 0 * (v n)⁻¹) * walk v n = 1 := by
  rw [history]
  group

theorem frame (g v : ℕ → G) (n : ℕ) :
    edge (fun i => g i * v i) n = g (n+1) * edge v n * (g n)⁻¹ := by
  simp only [edge]
  group

theorem anchored (g v : ℕ → G) (n : ℕ) (h : g 0 = 1) (k : g n = 1) :
    walk (fun i => g i * v i) n = walk v n := by
  rw [history, history]
  simp [h,k]

theorem same_dark {α : Type*} (a b : α → α) (x : α) (p : α → Prop)
    (start : p x) (stable : ∀ y, p y → p (a y)) (agree : ∀ y, p y → a y = b y)
    (n : ℕ) : p (a^[n] x) ∧ a^[n] x = b^[n] x := by
  induction n with
  | zero => exact ⟨start, rfl⟩
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact ⟨stable _ ih.1, (agree _ ih.1).trans (congrArg b ih.2)⟩

variable {ι : Type*} [Fintype ι]
theorem casimir (l h m : ι → ℝ) :
    ∑ i, (l i ^2 - 2*h i*m i + h i^2) =
    ∑ i, ((l i - h i)^2 + 2*h i*(l i - m i)) := by
  exact sum_congr rfl fun i _ => by ring

theorem hand_defect (a b m n x y s t hi lo : ℝ)
    (total : a+b+x+y = m+n+s+t) :
    hi*(a-m) + hi*(b-n) + lo*(x-s) + lo*(y-t) =
    (hi-lo)*(a+b-m-n) := by
  have w : x+y-s-t = -(a+b-m-n) := by linarith
  calc
   _ = hi*(a+b-m-n)+lo*(x+y-s-t) := by ring
   _ = _ := by rw [w]; ring

theorem slice (g k K N : ℝ) (gap : N ≤ 2*g) (positive : 0<N)
    (hk : 0 ≤ k) (cost : 2*g*k ≤ K*N) : k ≤ K := by
  apply le_of_mul_le_mul_right _ positive
  nlinarith [mul_le_mul_of_nonneg_right gap hk]

theorem one_band (D s h r z : ℕ) (top : s ≤ h*z)
    (room : r*(h*z) ≤ D) : r*s ≤ D :=
  (Nat.mul_le_mul_left r top).trans room

theorem clock_margin (l overhead : ℕ) (enough : 2*overhead < 23*l) :
    97*l + 8*l + 2*overhead < 128*l := by omega

theorem aggregate (p d b : ι → ℝ) (M : ℝ)
    (eff : ∀ i, p i * M ≤ d i * b i) :
    (∑ i, p i)*M ≤ ∑ i, d i * b i := by
  rw [sum_mul]
  exact sum_le_sum fun i _ => eff i

end Capacity
#print axioms Capacity.history
#print axioms Capacity.reverse_return
#print axioms Capacity.frame
#print axioms Capacity.anchored
#print axioms Capacity.same_dark
#print axioms Capacity.casimir
#print axioms Capacity.hand_defect
#print axioms Capacity.slice
#print axioms Capacity.one_band
#print axioms Capacity.clock_margin
#print axioms Capacity.aggregate
