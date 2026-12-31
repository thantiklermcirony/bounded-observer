import Mathlib.Analysis.Normed.Operator.LinearIsometry
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Data.Fin.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Inside545
set_option maxRecDepth 4500
set_option maxHeartbeats 2400000
open Finset

theorem three_links {E : Type*} [NormedAddCommGroup E] (u v x y : E) :
    ‖u - v‖ ≤ ‖u - x‖ + ‖x - y‖ + ‖v - y‖ := by
  simp only [← dist_eq_norm]
  rw [dist_comm v y]
  exact le_trans (dist_triangle u y v)
    (add_le_add_left (dist_triangle u x y) _)

theorem shifted_error {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (T : E →ₗᵢ[ℝ] E) (v : ℕ → E) (step : ∀ i, T (v i) = v (i+1))
    (m : ℕ) (c : Fin m → ℝ) :
    ‖v (m+1) - ∑ i, c i • v (i.val+1)‖ =
      ‖v m - ∑ i, c i • v i.val‖ := by
  have h := T.norm_map (v m - ∑ i, c i • v i.val)
  simpa only [map_sub, map_sum, map_smul, step] using h

theorem path_certificate {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (A B : E →ₗᵢ[ℝ] E) (a b : ℕ → E)
    (stepA : ∀ i, A (a i) = a (i+1)) (stepB : ∀ i, B (b i) = b (i+1))
    (m : ℕ) (c d : Fin m → ℝ) :
    ‖a (m+1) - b (m+1)‖ ≤
    ‖a m - ∑ i, c i • a i.val‖ +
    ‖(∑ i, c i • a (i.val+1)) - ∑ i, d i • b (i.val+1)‖ +
    ‖b m - ∑ i, d i • b i.val‖ := by
  rw [← shifted_error A a stepA m c, ← shifted_error B b stepB m d]
  exact three_links _ _ _ _

theorem quiet_residual {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (A B : E →ₗᵢ[ℝ] E) (a b : ℕ → E)
    (stepA : ∀ i, A (a i) = a (i+1)) (stepB : ∀ i, B (b i) = b (i+1))
    (m : ℕ) (same : ∀ i ≤ m, a i = b i) (c : Fin m → ℝ) :
    ‖a (m+1) - b (m+1)‖^2 / 4 ≤ ‖a m - ∑ i, c i • a i.val‖^2 := by
  have h := path_certificate A B a b stepA stepB m c c
  have e0 : (∑ i, c i • b i.val) = ∑ i, c i • a i.val := by
    apply sum_congr rfl
    intro i _
    rw [same i.val i.isLt.le]
  have e1 : (∑ i, c i • b (i.val+1)) = ∑ i, c i • a (i.val+1) := by
    apply sum_congr rfl
    intro i _
    rw [same (i.val+1) i.isLt]
  rw [e0, e1, sub_self, norm_zero, ← same m le_rfl] at h
  have x : ‖a (m+1)-b (m+1)‖ ≤ 2*‖a m - ∑ i, c i • a i.val‖ := by linarith
  nlinarith [sq_le_sq' (by linarith [norm_nonneg (a (m+1)-b (m+1))]) x]

theorem propagate {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (T : E →ₗᵢ[ℝ] E) (a : ℕ → E) (step : ∀ i, T (a i) = a (i+1))
    (m : ℕ) (c : Fin m → ℝ) (closed : a m = ∑ i, c i • a i.val) :
    ∀ k, a (m+k) = ∑ i, c i • a (i.val+k) := by
  intro k
  induction k with
  | zero => simpa using closed
  | succ k ih =>
    have h := congrArg T ih
    simpa only [map_sum, map_smul, step, Nat.add_assoc] using h

theorem equal_forever {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (A B : E →ₗᵢ[ℝ] E) (a b : ℕ → E)
    (stepA : ∀ i, A (a i) = a (i+1)) (stepB : ∀ i, B (b i) = b (i+1))
    (m : ℕ) (same : ∀ i ≤ m, a i = b i) (c : Fin m → ℝ)
    (closed : a m = ∑ i, c i • a i.val) : ∀ n, a n = b n := by
  have cb : b m = ∑ i, c i • b i.val := by
    rw [← same m le_rfl, closed]
    exact sum_congr rfl fun i _ => by rw [same i.val i.isLt.le]
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases small : n ≤ m
    · exact same n small
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_ge small)
    rw [hk, propagate A a stepA m c closed k, propagate B b stepB m c cb k]
    apply sum_congr rfl
    intro i _
    rw [ih (i.val+k) (by have hi := i.isLt; omega)]

theorem shift_gram {I : Type*} [Fintype I] {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (a b : I → E) (c : I → ℝ)
    (tables : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j)) :
    ‖∑ i, c i • a i‖ = ‖∑ i, c i • b i‖ := by
  have h : inner ℝ (∑ i, c i • a i) (∑ i, c i • a i) =
      inner ℝ (∑ i, c i • b i) (∑ i, c i • b i) := by
    simp only [sum_inner, inner_sum, real_inner_smul_left, real_inner_smul_right, tables]
  rw [real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq] at h
  nlinarith [norm_nonneg (∑ i, c i • a i), norm_nonneg (∑ i, c i • b i)]

theorem gram_respects_relations {I : Type*} [Fintype I] {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (a b : I → E) (c : I → ℝ)
    (tables : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j))
    (rel : ∑ i, c i • a i = 0) : ∑ i, c i • b i = 0 := by
  have h := shift_gram a b c tables
  rw [rel, norm_zero] at h
  exact norm_eq_zero.mp h.symm

theorem paired_orbits {X : Type*} (A B : X → X) (z h : X)
    (a0 : A z=z) (b0 : B z=z) (n : ℕ) :
    Prod.swap (((Prod.map B A)^[n]) (z,h)) = ((A^[n]) h,z) ∧
    ((Prod.map B A)^[n]) (Prod.swap (z,h)) = ((B^[n]) h,z) := by
  have t : ((Prod.map B A)^[n]) (z,h) = (z,(A^[n]) h) ∧
           ((Prod.map B A)^[n]) (h,z) = ((B^[n]) h,z) := by
    induction n with
    | zero => exact ⟨rfl,rfl⟩
    | succ n ih =>
      simp only [Function.iterate_succ_apply', ih.1, ih.2, Prod.map_apply, a0, b0, and_self]
  rw [t.1]
  exact ⟨rfl,t.2⟩

theorem same_projection {E : Type*} [NormedAddCommGroup E]
    (u v w : E) (r : ℝ) (a : ‖u-w‖=r) (b : ‖v-w‖=r) :
    ‖u-v‖^2/4 ≤ r^2 := by
  have h := three_links u v w w
  rw [a, b, sub_self, norm_zero] at h
  have t : ‖u-v‖ ≤ 2*r := by linarith
  nlinarith [sq_le_sq' (by linarith [norm_nonneg (u-v)]) t]

theorem residue_extreme {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℝ E] (w x : E) :
    ‖(w+x)-(w-x)‖^2/4 = ‖x‖^2 := by
  have h : (w+x)-(w-x)=(2:ℝ) • x := by rw [two_smul]; abel
  rw [h,norm_smul,Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)]
  ring

theorem two_directions {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (u v : E) (hu : ‖u‖=1) (hv : ‖v‖=1)
    (p : ℝ) (data : ‖u-v‖^2=4*p) :
    ‖u+v‖^2 = 4*(1-p) := by
  have h := parallelogram_law_with_norm ℝ u v
  rw [hu,hv] at h
  nlinarith

theorem lag_propagation {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (T : E →ₗᵢ[ℝ] E) (a : ℕ → E) (step : ∀ i, T (a i) = a (i+1))
    (m j : ℕ) : inner ℝ (a (m+j)) (a j) = inner ℝ (a m) (a 0) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.add_succ, ← step, ← step j, T.inner_map_map]
    exact ih

theorem mixture_forecast {I : Type*} [Fintype I] (w p m : I → ℝ) (C : ℝ)
    (pos : ∀ i, 0 ≤ w i) (bound : ∀ i, p i ≤ C*m i) :
    ∑ i, w i * p i ≤ C * ∑ i, w i * m i := by
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  have h := mul_le_mul_of_nonneg_left (bound i) (pos i)
  linarith

theorem three_costs (u v w : ℝ) :
    (u+v+w)^2 ≤ 3*(u^2+v^2+w^2) := by
  nlinarith [sq_nonneg (u-v), sq_nonneg (v-w), sq_nonneg (w-u)]

theorem future_by_returns {E : Type*} [NormedAddCommGroup E]
    (u v a b : E) (q : ℝ)
    (tests : ‖u-a‖^2 + ‖a-b‖^2 + ‖v-b‖^2 ≤ 12*q) :
    ‖u-v‖^2/4 ≤ 9*q := by
  have h := three_links u v a b
  have t := three_costs ‖u-a‖ ‖a-b‖ ‖v-b‖
  have k := pow_le_pow_left₀ (norm_nonneg (u-v)) h 2
  linarith

theorem cubic_monotone (x y : ℝ) (hi : y ≤ 1/4) (ord : x ≤ y) :
    x*(3-4*x)^2 ≤ y*(3-4*y)^2 := by
  have a : 0 ≤ 1-4*x := by linarith
  have b : 0 ≤ 1-4*y := by linarith
  have c : 0 ≤ (1-4*x)^2 + (1-4*x)*(1-4*y) + (1-4*y)^2 +
      3*(1-4*x)+3*(1-4*y) := by
    linarith [sq_nonneg (1-4*x),sq_nonneg (1-4*y),mul_nonneg a b]
  linarith [mul_nonneg (sub_nonneg.mpr ord) c]

theorem source_balance (r u v : ℝ) :
    (r^2*u+v)*(u+v) - (1+r)^2*u*v = (r*u-v)^2 := by ring

theorem first_loss (alpha e : ℝ) (loss : alpha^2 ≤ 4*e*alpha)
    (he : 0 ≤ e) : alpha ≤ 4*e := by
  by_contra! h
  nlinarith

theorem adjacent_penalty (m l : ℝ) :
    l*((l+2)*(l+1+m)) - (l+1)*((l+1)*(l+m)) = l*(l+1)-m := by
  ring

theorem bit_threshold (s q0 q1 : ℝ) (pair : 2*s ≤ 1+q0-q1) :
    2*s-1 ≤ q0-q1 := by linarith

theorem residual_bound (s q0 q1 d : ℝ) (pair : 2*s ≤ 1+q0-q1)
    (separation : q0-q1 ≤ 2*d) : s-1/2 ≤ d := by linarith

end Inside545

#print axioms Inside545.three_links
#print axioms Inside545.shifted_error
#print axioms Inside545.path_certificate
#print axioms Inside545.quiet_residual
#print axioms Inside545.propagate
#print axioms Inside545.equal_forever
#print axioms Inside545.shift_gram
#print axioms Inside545.gram_respects_relations
#print axioms Inside545.paired_orbits
#print axioms Inside545.same_projection
#print axioms Inside545.residue_extreme
#print axioms Inside545.two_directions
#print axioms Inside545.lag_propagation
#print axioms Inside545.mixture_forecast
#print axioms Inside545.three_costs
#print axioms Inside545.future_by_returns
#print axioms Inside545.cubic_monotone
#print axioms Inside545.source_balance
#print axioms Inside545.first_loss
#print axioms Inside545.adjacent_penalty
#print axioms Inside545.bit_threshold
#print axioms Inside545.residual_bound
