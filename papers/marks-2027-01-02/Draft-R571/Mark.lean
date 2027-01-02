import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Group

namespace Mark
open Finset
section
variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [CommRing R]
open Matrix

theorem clear_trace (D B M : Matrix ι ι R) (inv : D * B = 1) :
    trace (adjugate D * M) = D.det * trace (B * M) := by
  have aux : adjugate D = D.det • B := by
    calc
      _ = adjugate D * (D * B) := by rw [inv, mul_one]
      _ = _ := by rw [← mul_assoc, adjugate_mul, smul_mul_assoc, one_mul]
  rw [aux, smul_mul_assoc, trace_smul, smul_eq_mul]

theorem charge (P Q : Matrix ι ι R) (c : R) (rank : trace P = c + c) :
    trace (P * (1 - Q)) - c = -(trace (P * Q) - c) := by
  rw [mul_sub, mul_one, trace_sub, rank]; ring

theorem graph_readout (P K J W : Matrix ι ι R)
    (right : (1 + J * K) * W = 1) :
    trace (P * (K * W * J + W)) - trace P =
      trace (W * (J * P * K)) - trace (W * (P * J * K)) := by
  have rot : trace (P * (K * W * J)) = trace (W * (J * P * K)) := by
    calc
      _ = trace ((P * K) * (W * J)) := by simp only [mul_assoc]
      _ = _ := by rw [trace_mul_comm (P*K)]; simp only [mul_assoc]
  have extra : trace (P * W) + trace (W * (P * J * K)) = trace P := by
    rw [trace_mul_comm W, ← trace_add]
    have eq : P * W + P * J * K * W = P * ((1 + J * K) * W) := by
      rw [add_mul, one_mul, mul_add]; simp only [mul_assoc]
    rw [eq, right, mul_one]
  rw [mul_add, trace_add, rot, ← extra]; ring
end

section
variable {ι : Type*} [Fintype ι]

theorem paired (w c m : ι → ℝ) (s : ℝ) :
    ∑ i, w i * ((c i * m i) * (s * m i)) =
      s * ∑ i, w i * c i * m i ^ 2 := by
  rw [mul_sum]
  exact sum_congr rfl fun i _ => by ring

theorem detectable (w c m : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hc : ∀ i, 0 < c i)
    (hit : ∃ i, 0 < w i ∧ m i ≠ 0) :
    0 < ∑ i, w i * c i * m i ^ 2 := by
  obtain ⟨i,a,b⟩ := hit
  exact sum_pos' (fun j _ => mul_nonneg (mul_nonneg (hw j) (hc j).le) (sq_nonneg _))
    ⟨i, mem_univ i, mul_pos (mul_pos a (hc i)) (sq_pos_of_ne_zero b)⟩

theorem blind (w m : ι → ℝ) (f : Equiv.Perm ι)
    (hw : ∀ i, w (f i) = w i) (hm : ∀ i, m (f i) = -m i) :
    ∑ i, w i * m i = 0 := by
  have eq := Equiv.sum_comp f (fun i => w i * m i)
  simp only [hw, hm, mul_neg, sum_neg_distrib] at eq
  linarith

theorem redraw (w c m : ι → ℝ) (zero : ∑ i, w i * m i = 0) :
    ∑ i, ∑ j, (w i * c i) * (w j * m j) = 0 := by
  apply sum_eq_zero
  intro i _
  rw [← mul_sum, zero, mul_zero]

theorem best (m x : ℝ) (lo : -1 ≤ x) (hi : x ≤ 1) : x * m ≤ |m| := by
  rcases le_total 0 m with h | h
  · rw [abs_of_nonneg h]; exact mul_le_of_le_one_left h hi
  · rw [abs_of_nonpos h]
    have a := mul_le_mul_of_nonpos_right lo h
    simpa using a
end

section
variable {G : Type*} [Group G]
theorem dressed_history (v : G) (xs : List G) :
    (xs.map fun g => v * g * v⁻¹).prod = v * xs.prod * v⁻¹ := by
  induction xs with
  | nil => simp
  | cons g xs ih =>
    rw [List.map_cons, List.prod_cons, ih, List.prod_cons]; group

theorem echo (x y : ℝ) (unit : x^2 + y^2 = 1) :
    ((1+x)/2)^2 + (y/2)^2 = (1+x)/2 := by nlinarith

theorem quadratures (x y : ℝ) :
    ((1+x)/2 - (1-x)/2, (1+y)/2 - (1-y)/2) = (x,y) := by
  apply Prod.ext <;> simp <;> ring
end

section
variable {F : Type*} [Field F]
theorem launches (g z : F) (hz : z ≠ 0) :
    g * (z - 1) = -z * (g * (z⁻¹ - 1)) := by
  have aux : z * (z⁻¹ - 1) = 1 - z := by rw [mul_sub, mul_inv_cancel₀ hz, mul_one]
  calc
    _ = -g * (1 - z) := by ring
    _ = _ := by rw [← aux]; ring

theorem recover (a b z : F) (ha : a ≠ 0) (hb : b = -z * a) :
    -b / a = z := by
  rw [div_eq_iff ha, hb]; ring

theorem matched {α : Type*} [Fintype α] (a b c w : α → F) (z : F)
    (hb : ∀ i, b i = -z * a i) :
    ∑ i, w i * (-(b i) * c i) = z * ∑ i, w i * (a i * c i) := by
  rw [mul_sum]
  exact sum_congr rfl fun i _ => by rw [hb i]; ring

theorem erase (a b z : F) (hb : b = -z * a) :
    a + -a = 0 ∧ b + -b = 0 ∧
    (-b)*a + (-(-b)) * (-a) = z * (a*a + (-a)*(-a)) := by
  refine ⟨add_neg_cancel _, add_neg_cancel _, ?_⟩
  rw [hb]; ring
end

end Mark

#print axioms Mark.clear_trace
#print axioms Mark.charge
#print axioms Mark.graph_readout
#print axioms Mark.paired
#print axioms Mark.detectable
#print axioms Mark.blind
#print axioms Mark.redraw
#print axioms Mark.best
#print axioms Mark.dressed_history
#print axioms Mark.echo
#print axioms Mark.quadratures
#print axioms Mark.launches
#print axioms Mark.recover
#print axioms Mark.matched
#print axioms Mark.erase
