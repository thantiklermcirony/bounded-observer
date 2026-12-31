import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Inside541
open Finset

theorem row_inverse {T B : Type*} [Fintype T] [Fintype B] [DecidableEq B]
    (p : B → ℝ) (mix : T → ℝ) (gain : T → B → ℝ)
    (A : B) (N c e : ℝ)
    (pm : ∑ b, p b = 1) (mm : ∑ t, mix t = 1)
    (mn : ∀ t, 0 ≤ mix t)
    (rows : ∀ t, -e ≤ ∑ b, p b * gain t b)
    (dual : ∀ b, ∑ t, mix t * gain t b = c * ((if b = A then N else 0) - 1)) :
    c - e ≤ c * N * p A := by
  have h : -e ≤ ∑ b, p b * ∑ t, mix t * gain t b := by
    calc
      _ = ∑ t, mix t * (-e) := by rw [← sum_mul, mm, one_mul]
      _ ≤ ∑ t, mix t * ∑ b, p b * gain t b :=
        sum_le_sum (fun t _ => mul_le_mul_of_nonneg_left (rows t) (mn t))
      _ = _ := by
        simp_rw [mul_sum]
        rw [sum_comm]
        exact sum_congr rfl fun b _ => sum_congr rfl fun t _ => by ring
  simp_rw [dual, ← mul_assoc, mul_sub, mul_one, mul_ite, mul_zero] at h
  rw [sum_sub_distrib, ← sum_mul, pm] at h
  simp at h
  linarith

theorem eight_requires_support (p e : ℝ)
    (budget : 19/20 * e < 405150752523307/1013309916158361600)
    (inverse : 90353/189197868 - e ≤ 90353/189197868 * 1287 * p) :
    0 < p := by
  linarith

theorem independent_record {M : Type*} [Fintype M] (w : M → ℂ)
    (energy : M → ℂ) (distinct : Function.Injective energy)
    (rho : M → M → ℂ) (stationary : ∀ i j, energy i * rho i j = rho i j * energy j)
    (c : ℂ) (flat : ∀ i, w i * star (w i) = c) :
    ∑ i, ∑ j, w i * rho i j * star (w j) = c * ∑ i, rho i i := by
  classical
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  rw [sum_eq_single i]
  · rw [← flat i]
    ring
  · intro j _ ji
    have h : (energy i-energy j)*rho i j = 0 := by
      rw [sub_mul, stationary, mul_comm (energy j), sub_self]
    have z := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr (distinct.ne ji.symm))
    rw [z, mul_zero, zero_mul]
  · simp

theorem collision (a b : ℂ) (full : ∀ x y : ℂ, a*x+b*y = 0 → x = 0 ∧ y = 0) :
    False := by
  have v := full b (-a) (by ring)
  have t := full 0 1 (by rw [v.1]; ring)
  exact one_ne_zero t.2

theorem same_moment {E : Type*} [Fintype E] (w : E → ℂ) (ev : E → ℂ)
    (c : ℂ) (flat : ∀ i, w i * star (w i) = c) :
    ∑ i, w i * ev i * star (w i) = c * ∑ i, ev i := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  rw [← flat i]
  ring

theorem no_leaf (row edge extra : ℝ) (leaf : edge = row)
    (neighbor : edge + extra ≤ row) : extra ≤ 0 := by
  linarith

theorem odd_cycle (w : ℕ → ℝ) (c : ℝ) (d : ℕ)
    (steps : ∀ i, w i + w (i+1) = c)
    (back : w (2*d+1) = w 0) : 2*w 0 = c := by
  have h : ∀ n : ℕ, w (2*n) = w 0 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.mul_succ]
      linarith only [steps (2*n), steps (2*n+1), ih]
  linarith only [h d, steps (2*d), back]

theorem phase_pair (x y : ℂ) (hx : x ≠ 0) (hy : y ≠ 0)
    (eq : x + x⁻¹ = y + y⁻¹) (ne : x ≠ y) : x*y = 1 := by
  have h := congrArg (fun z : ℂ => x*y*z) eq
  change x*y*(x+x⁻¹) = x*y*(y+y⁻¹) at h
  have a : x*y*x⁻¹ = y := by rw [mul_comm x y, mul_assoc, mul_inv_cancel₀ hx, mul_one]
  have b : x*y*y⁻¹ = x := by rw [mul_assoc, mul_inv_cancel₀ hy, mul_one]
  rw [mul_add, mul_add, a, b] at h
  have p : (x-y)*(x*y-1) = 0 := by
    calc
      _ = x*y*x+y-(x*y*y+x) := by ring
      _ = 0 := sub_eq_zero.mpr h
  exact sub_eq_zero.mp ((mul_eq_zero.mp p).resolve_left (sub_ne_zero.mpr ne))

theorem phase_lock (x y z : ℂ) (N : ℕ) (hx : x^N = z) (hy : y^N = z)
    (separate : z*z ≠ 1) : x*y ≠ 1 := by
  intro bad
  apply separate
  calc
    z*z = x^N*y^N := by rw [hx,hy]
    _ = 1 := by rw [← mul_pow,bad,one_pow]

theorem return_scalar (z : ℂ) (unit : z * star z = 1) :
    z*z = 1 ↔ star z = z := by
  constructor
  · intro h
    calc
      star z = (z*z)*star z := by rw [h, one_mul]
      _ = z := by rw [mul_assoc, unit, mul_one]
  · intro h
    rw [h] at unit
    exact unit

theorem stationary_iff {E : Type*} [Fintype E]
    (energy : E → ℂ) (D : E → E → ℂ) :
    (∀ rho : E → E → ℂ,
      (∀ i j, energy i * rho i j = rho i j * energy j) →
      ∑ i, ∑ j, rho i j * D j i = 0) ↔
    (∀ i j, energy i = energy j → D i j = 0) := by
  classical
  constructor
  · intro h i j eq
    let r : E → E → ℂ := fun a b => if a = j then (if b = i then 1 else 0) else 0
    have hr : ∀ a b, energy a * r a b = r a b * energy b := by
      intro a b
      by_cases aeq : a = j
      · subst a
        by_cases beq : b = i
        · subst b
          simp [r,eq]
        · simp [r,beq]
      · simp [r,aeq]
    simpa [r,ite_mul] using h r hr
  · intro h rho eq
    apply sum_eq_zero
    intro i _
    apply sum_eq_zero
    intro j _
    by_cases e : energy j = energy i
    · rw [h j i e, mul_zero]
    · have z : (energy i - energy j)*rho i j = 0 := by
        rw [sub_mul, eq, mul_comm (energy j), sub_self]
      rw [(mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr (Ne.symm e)), zero_mul]

theorem simple_required {E : Type*} [DecidableEq E]
    (energy amp : E → ℂ) (c : ℂ) (positive : c ≠ 0)
    (test : ∀ i j, energy i = energy j →
      amp i * star (amp j) = if i = j then c else 0) : Function.Injective energy := by
  have nz : ∀ i, amp i * star (amp i) ≠ 0 := by
    intro i
    rw [test i i rfl, ite_eq_left rfl]
    exact positive
  intro i j e
  by_contra ne
  have cross := test i j e
  rw [ite_eq_right ne] at cross
  rcases mul_eq_zero.mp cross with a|b
  · exact nz i (by rw [a,zero_mul])
  · exact nz j (by rw [b,mul_zero])

theorem stationary_selection {E L : Type*} [Fintype E] [DecidableEq E] [Nonempty L]
    (energy : E → ℂ) (amp : L → E → ℂ) (c : ℂ) (hc : c ≠ 0) :
    (∀ l, ∀ rho : E → E → ℂ, (∀ i j, energy i * rho i j = rho i j * energy j) →
       ∑ i, ∑ j, rho i j * (amp l j * star (amp l i) - (if j = i then c else 0)) = 0)
      ↔ Function.Injective energy ∧ ∀ l i, amp l i * star (amp l i) = c := by
  constructor
  · intro uniform
    have h : ∀ l i j, energy i = energy j →
        amp l i * star (amp l j) = if i = j then c else 0 := by
      intro l i j e
      exact sub_eq_zero.mp ((stationary_iff energy
        (fun a b => amp l a * star (amp l b) - (if a = b then c else 0))).mp
          (uniform l) i j e)
    obtain ⟨l⟩ := (inferInstance : Nonempty L)
    refine ⟨simple_required energy (amp l) c hc (h l), ?_⟩
    exact fun x i => by simpa using h x i i rfl
  · rintro ⟨inj,flat⟩ l
    apply (stationary_iff energy
      (fun a b => amp l a * star (amp l b) - (if a = b then c else 0))).mpr
    intro i j e
    have eq := inj e
    subst j
    rw [flat l i, ite_eq_left rfl, sub_self]

theorem cannot_store (p c : ℝ) (rare : c < 1) (copy : p = c * p) :
    p = 0 := by
  have z : (1-c)*p = 0 := by rw [sub_mul, one_mul]; exact sub_eq_zero.mpr copy
  exact (mul_eq_zero.mp z).resolve_left (ne_of_gt (sub_pos.mpr rare))

theorem return_variance {E : Type*} [Fintype E] (x : E → ℝ) (c : ℝ)
    (ones : ∑ i, x i = 1) (size : ∑ _i : E, c = 1) :
    ∑ i, (x i - c)^2 = (∑ i, (x i)^2) - c := by
  calc
    _ = ∑ i, ((x i)^2 - x i * (2*c) + c*c) := by
      exact sum_congr rfl fun i _ => by ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, ones, size]
      ring

theorem register_bypass (n : ℕ) (mu f : ℕ → ℂ) (a : ℂ)
    (flat : ∀ i, f i = a * mu i)
    (nonzero : ∀ i, mu i ≠ 0)
    (fixed : f n = mu n) : ∀ j, f j = mu j := by
  have h : (a-1)*mu n = 0 := by rw [sub_mul, one_mul, ← flat, fixed, sub_self]
  have r := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (nonzero n))
  intro j
  rw [flat, r, one_mul]

theorem offset_invariant {A : Type*} [AddCommGroup A] (before after display : A) :
    (display + (after - before)) - after = display - before := by
  rw [← add_sub_assoc, sub_right_comm, add_sub_cancel_right]

theorem anchor {X : Type*} [Fintype X] (p : X → ℝ) (n : ℝ)
    (counts : X → ℝ) (rule : ∀ x, p x = n * counts x) :
    ∑ x, p x = n * ∑ x, counts x := by
  rw [mul_sum]
  exact sum_congr rfl fun i _ => rule i

theorem price_noise (a c q s score fault anchorRate n : ℝ)
    (certificate : a + c*q ≤ score) (reading : score ≤ s + fault)
    (check : fault = n * anchorRate) (hc : 0 < c)
    (threshold : s + n * anchorRate < a + c/20) :
    1 - q/2 > 39/40 := by
  have bound : c*q < c*(1/20) := by linarith
  have h := (mul_lt_mul_iff_right₀ hc).mp bound
  linarith

theorem two_prices (u v s c S C g : ℝ)
    (hu : 0 < u) (hv : 0 < v)
    (hS : 0 ≤ S) (hC : 0 ≤ C)
    (circ : s*s+c*c = 1) (ref : S*S+C*C = 1)
    (balance : u*C = 3*v*S)
    (motion : g ≤ 2*v*s) (memory : g ≤ u*c-v*s) :
    g ≤ 2*v*S ∧ (g = 2*v*S → s = S) := by
  rcases lt_trichotomy s S with h|h|h
  · have t := mul_lt_mul_of_pos_left h hv
    have q : g < 2*v*S := by linarith
    exact ⟨q.le, fun e => False.elim (q.ne e)⟩
  · exact ⟨h ▸ motion, fun _ => h⟩
  · have t : c ≤ C := by
      by_contra! bad
      have a := mul_self_lt_mul_self hS h
      have b := mul_self_lt_mul_self hC bad
      linarith
    have f := mul_le_mul_of_nonneg_left t hu.le
    have d := mul_lt_mul_of_pos_left h hv
    have q : g < 2*v*S := by linarith
    exact ⟨q.le, fun e => False.elim (q.ne e)⟩

theorem triangle_signs (z : ℝ) :
    z^3-7*z+6 = (z+3)*(z-1)*(z-2) ∧
    z^3-7*z-6 = (z-3)*(z+1)*(z+2) := by
  constructor <;> ring

theorem energy_price (bad δ E base : ℝ)
    (gap : 0 < δ) (cost : base + bad * δ ≤ E) :
    bad ≤ (E-base)/δ := by
  exact (le_div_iff₀ gap).mpr (by linarith)

end Inside541

#print axioms Inside541.row_inverse
#print axioms Inside541.eight_requires_support
#print axioms Inside541.independent_record
#print axioms Inside541.collision
#print axioms Inside541.same_moment
#print axioms Inside541.no_leaf
#print axioms Inside541.odd_cycle
#print axioms Inside541.phase_pair
#print axioms Inside541.phase_lock
#print axioms Inside541.return_scalar
#print axioms Inside541.stationary_iff
#print axioms Inside541.simple_required
#print axioms Inside541.stationary_selection
#print axioms Inside541.cannot_store
#print axioms Inside541.return_variance
#print axioms Inside541.register_bypass
#print axioms Inside541.offset_invariant
#print axioms Inside541.anchor
#print axioms Inside541.price_noise
#print axioms Inside541.two_prices
#print axioms Inside541.triangle_signs
#print axioms Inside541.energy_price
