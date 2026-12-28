import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-!
# R329. Reconstructing a state between samples

All labels use zero-based indices. The columns of the synthesis matrix
are the phases of the time translates. Its invertibility is proved below.
The physical choice of a spectral branch is a separate premise.
-/

namespace Weights329

open scoped BigOperators ComplexConjugate
open Finset
noncomputable section

variable {p : ℕ}

/-- Inverse finite transform of unit-modulus spectral values, also defined for general input. -/
def coeff (z a : Fin p → ℂ) (j : Fin p) : ℂ :=
  (∑ l, z l ^ j.val * a l) / (p : ℂ)

def synth (z : Fin p → ℂ) : (Fin p → ℂ) →ₗ[ℂ] (Fin p → ℂ) where
  toFun c k := ∑ j : Fin p, (conj (z k)) ^ j.val * c j
  map_add' c d := by
    funext k
    simp only [Pi.add_apply, mul_add, sum_add_distrib]
  map_smul' α c := by
    funext k
    simp only [RingHom.id_apply, Pi.smul_apply, smul_eq_mul, mul_sum]
    exact sum_congr rfl fun j _ => by ring

theorem unit_product {z : ℂ} (h : ‖z‖ = 1) : z * conj z = 1 := by
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, h]
  norm_num

theorem gram (z : Fin p → ℂ) (h : ∀ l, ‖z l‖ = 1)
    (distinct : Function.Injective z) (same : ∀ l k, z l ^ p = z k ^ p)
    (k l : Fin p) :
    (∑ j : Fin p, (conj (z k) * z l) ^ j.val) = if l = k then (p : ℂ) else 0 := by
  by_cases e : l = k
  · subst l
    rw [mul_comm, unit_product (h k)]
    simp
  rw [ite_eq_right e, Fin.sum_univ_eq_sum_range (fun i => (conj (z k) * z l) ^ i)]
  have ne : conj (z k) * z l ≠ 1 := by
    intro hkl
    apply e
    apply distinct
    calc
      z l = (z k * conj (z k)) * z l := by rw [unit_product (h k), one_mul]
      _ = z k := by rw [mul_assoc, hkl, mul_one]
  have hp : (conj (z k) * z l) ^ p = 1 := by
    rw [mul_pow, same l k, ← mul_pow, mul_comm, unit_product (h k), one_pow]
  exact (mul_eq_zero.mp ((geom_sum_mul _ _).trans (sub_eq_zero.mpr hp))).resolve_right
    (sub_ne_zero.mpr ne)

theorem reconstruct [NeZero p] (z a : Fin p → ℂ) (h : ∀ l, ‖z l‖ = 1)
    (distinct : Function.Injective z) (same : ∀ l k, z l ^ p = z k ^ p) :
    synth z (coeff z a) = a := by
  funext k
  change ∑ j : Fin p, (conj (z k)) ^ j.val * coeff z a j = a k
  have hp : (p : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne p
  simp only [coeff, ← mul_div_assoc]
  simp only [div_eq_mul_inv]
  rw [← sum_mul]
  simp only [mul_sum]
  rw [sum_comm]
  have step (l : Fin p) :
      (∑ j : Fin p, conj (z k) ^ j.val * (z l ^ j.val * a l)) =
        (if l = k then (p : ℂ) else 0) * a l := by
    rw [← gram z h distinct same k l, sum_mul]
    simp only [mul_pow, mul_assoc]
  simp only [step, ite_mul, zero_mul, sum_ite_eq', mem_univ, ite_true]
  field_simp

theorem unique [NeZero p] (z a c : Fin p → ℂ) (h : ∀ l, ‖z l‖ = 1)
    (distinct : Function.Injective z) (same : ∀ l k, z l ^ p = z k ^ p)
    (hc : synth z c = a) : c = coeff z a := by
  have hs : Function.Surjective (synth z) := fun y =>
    ⟨coeff z y, reconstruct z y h distinct same⟩
  exact LinearMap.injective_iff_surjective.mpr hs
    (hc.trans (reconstruct z a h distinct same).symm)

theorem normalized [NeZero p] (z a : Fin p → ℂ) (h : ∀ l, ‖z l‖ = 1)
    (distinct : Function.Injective z) (same : ∀ l k, z l ^ p = z k ^ p)
    (ha : ∀ l, ‖a l‖ = 1) :
    ∑ j, Complex.normSq (coeff z a j) = 1 := by
  have hp : (p : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne p
  have hs (l : Fin p) :
      (∑ j : Fin p, (conj (z l)) ^ j.val * coeff z a j) = a l :=
    congrFun (reconstruct z a h distinct same) l
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum, Complex.ofReal_one]
  simp only [Complex.normSq_eq_conj_mul_self]
  have adj (j : Fin p) : conj (coeff z a j) =
      (∑ l, conj (a l) * (conj (z l)) ^ j.val) / (p : ℂ) := by
    simp only [coeff, map_div₀, map_sum, map_mul, map_pow, map_natCast]
    simp only [mul_comm]
  simp only [adj, div_mul_eq_mul_div]
  simp only [div_eq_mul_inv]
  rw [← sum_mul, mul_inv_eq_iff_eq_mul₀ hp, one_mul]
  simp only [sum_mul, mul_assoc]
  rw [sum_comm]
  have step (l : Fin p) :
      (∑ j : Fin p, conj (a l) * (conj (z l) ^ j.val * coeff z a j)) = 1 := by
    rw [← mul_sum, hs, mul_comm, unit_product (ha l)]
  simp [step]

/-- Orthogonal samples force equal total spectral masses on the given nodes. -/
theorem flat_masses [NeZero p] (z b : Fin p → ℂ) (h : ∀ l, ‖z l‖ = 1)
    (distinct : Function.Injective z) (same : ∀ l k, z l ^ p = z k ^ p)
    (mom : ∀ j : Fin p, (∑ l, z l ^ j.val * b l) = if j = 0 then 1 else 0)
    (k : Fin p) : b k = (1 : ℂ) / p := by
  have eq := congrFun (reconstruct z b h distinct same) k
  change (∑ j : Fin p, conj (z k) ^ j.val * coeff z b j) = b k at eq
  rw [← eq]
  simp [coeff, mom, ite_div]

/-- The centered nodes differ by 2π/p. For even p their p-th powers are −1. -/
def theta (l : Fin p) : ℝ :=
  (2 * (l.val : ℝ) + 1 - p) * Real.pi / p

def point (t : ℝ) : ℂ := Complex.exp ((t : ℂ) * Complex.I)

def node (l : Fin p) := point (theta l)

def atTime (s : ℝ) (l : Fin p) := point (-s * theta l)

theorem bounds [NeZero p] (l : Fin p) : -Real.pi < theta l ∧ theta l ≤ Real.pi := by
  have hp : 0 < (p : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne p)
  have hl : (l.val : ℝ)+1 ≤ p := by exact_mod_cast l.isLt
  have hn : 0 ≤ (l.val : ℝ) := Nat.cast_nonneg _
  unfold theta
  constructor
  · rw [lt_div_iff₀ hp, show -Real.pi * (p : ℝ) = -(p : ℝ) * Real.pi by ring]
    apply mul_lt_mul_of_pos_right _ Real.pi_pos
    linarith
  · rw [div_le_iff₀ hp, mul_comm Real.pi]
    apply mul_le_mul_of_nonneg_right _ Real.pi_pos.le
    linarith

theorem node_inj [NeZero p] : Function.Injective (@node p) := by
  intro l k h
  have ha (i : Fin p) : ((theta i : ℂ) * Complex.I).im = theta i := by simp
  have eq := Complex.exp_inj_of_neg_pi_lt_of_le_pi
    (x := (theta l : ℂ) * Complex.I) (y := (theta k : ℂ) * Complex.I)
    (by rw [ha]; exact (bounds l).1) (by rw [ha]; exact (bounds l).2)
    (by rw [ha]; exact (bounds k).1) (by rw [ha]; exact (bounds k).2) h
  have h' := congrArg Complex.im eq
  rw [ha, ha] at h'
  have hp : (p : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne p
  unfold theta at h'
  have hv := mul_right_cancel₀ Real.pi_pos.ne' ((div_left_inj₀ hp).mp h')
  have he : (l.val : ℝ) = k.val := by linarith
  exact Fin.ext (by exact_mod_cast he)

theorem node_pow [NeZero p] (l : Fin p) :
    node l ^ p = Complex.exp ((1-(p : ℂ)) * Real.pi * Complex.I) := by
  have hp : (p : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne p
  unfold node point theta
  rw [← Complex.exp_natCast_mul]
  push_cast
  rw [show (p : ℂ) * (((2 * (l.val : ℂ) + 1 - p) * Real.pi / p) * Complex.I) =
      (1-(p : ℂ)) * Real.pi * Complex.I + l.val * (2 * Real.pi * Complex.I) by
        field_simp
        ring]
  rw [Complex.exp_add, Complex.exp_nat_mul_two_pi_mul_I, mul_one]

theorem node_norm (l : Fin p) : ‖node l‖ = 1 :=
  Complex.norm_exp_ofReal_mul_I _

theorem point_sum (x y : ℝ) : point (x + y) = point x * point y := by
  unfold point
  rw [Complex.ofReal_add, add_mul, Complex.exp_add]

theorem point_pow (x : ℝ) (k : ℕ) : point x ^ k = point (k*x) := by
  unfold point
  rw [Complex.ofReal_mul, Complex.ofReal_natCast, mul_assoc, Complex.exp_natCast_mul]

theorem shifted (s : ℝ) (j : Fin p) : coeff node (atTime s) j =
    (∑ l : Fin p, point ((j.val - s) * theta l)) / (p : ℂ) := by
  unfold coeff node atTime
  congr 1
  apply sum_congr rfl
  intro l _
  rw [point_pow, ← point_sum]
  congr 1
  ring

theorem interpolation [NeZero p] (s : ℝ) :
    ∃! c : Fin p → ℂ, synth node c = atTime s := by
  have same (l k : Fin p) : node l ^ p = node k ^ p := (node_pow l).trans (node_pow k).symm
  exact ⟨coeff node (atTime s), reconstruct node _ node_norm node_inj same,
    fun c hc => unique node _ c node_norm node_inj same hc⟩

theorem centered_norm [NeZero p] (s : ℝ) :
    ∑ j : Fin p, Complex.normSq (coeff node (atTime s) j) = 1 := by
  apply normalized _ _ node_norm node_inj
  · intro l k
    rw [node_pow, node_pow]
  · exact fun _ => Complex.norm_exp_ofReal_mul_I _

/-- Coarse reading of a diagonal label, adding probabilities over equal symbols. -/
def weight {α : Type*} [DecidableEq α] (word : Fin p → α) (a : α) (c : Fin p → ℂ) : ℝ :=
  ∑ j : Fin p, if word j = a then Complex.normSq (c j) else 0

theorem total [NeZero p] {α : Type*} [Fintype α] [DecidableEq α]
    (word : Fin p → α) (s : ℝ) : ∑ a : α, weight word a (coeff node (atTime s)) = 1 := by
  unfold weight
  rw [sum_comm]
  simpa using centered_norm (p := p) s

theorem chord (x : ℝ) :
    Complex.normSq (point (2*x)-1) = 4*Real.sin x ^ 2 := by
  have hu : Complex.normSq (point (2*x)) = 1 := by
    rw [Complex.normSq_eq_norm_sq, point, Complex.norm_exp_ofReal_mul_I, one_pow]
  rw [Complex.normSq_sub, hu, Complex.normSq_one, map_one, mul_one, point,
      Complex.exp_ofReal_mul_I_re, Real.cos_two_mul']
  linear_combination -2 * (Real.sin_sq_add_cos_sq x)

theorem phase_sum [NeZero p] (s : ℝ) (j : Fin p) :
    (p : ℂ) * coeff node (atTime s) j =
      point ((j.val-s)*theta (0 : Fin p)) *
      ∑ i ∈ range p, point (2*((j.val-s)*Real.pi/p)) ^ i := by
  have hp : (p : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne p
  let u := (j.val-s) * Real.pi / p
  have split (l : Fin p) : point ((j.val-s)*theta l) =
      point ((j.val-s)*theta (0 : Fin p)) * point (2*u) ^ l.val := by
    rw [point_pow, ← point_sum]
    congr 1
    unfold u theta
    simp only [Fin.val_zero, Nat.cast_zero]
    ring
  rw [shifted, mul_div_cancel₀ _ hp]
  rw [sum_congr (s₁ := univ) rfl (fun l _ => split l)]
  rw [← mul_sum, Fin.sum_univ_eq_sum_range (fun i => point (2*u) ^ i)]

theorem geometric [NeZero p] (s : ℝ) (j : Fin p) :
    (p : ℂ) * coeff node (atTime s) j * (point (2*((j.val-s)*Real.pi/p))-1) =
    point ((j.val-s)*theta (0 : Fin p)) * (point (2*((j.val-s)*Real.pi))-1) := by
  have hpr : (p : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne p
  let u := (j.val-s) * Real.pi / p
  rw [phase_sum, mul_assoc, geom_sum_mul, point_pow]
  have eq : (p : ℝ)*(2*u) = 2*((j.val-s)*Real.pi) := by
    unfold u
    field_simp
  rw [eq]

theorem sinc_cross [NeZero p] (s : ℝ) (j : Fin p) :
    Complex.normSq (coeff node (atTime s) j) *
       ((p : ℝ) * Real.sin ((j.val-s)*Real.pi/p)) ^ 2 =
    Real.sin ((j.val-s)*Real.pi) ^ 2 := by
  have h := congrArg Complex.normSq (geometric s j)
  have u : Complex.normSq (point ((j.val-s)*theta (0 : Fin p))) = 1 := by
    rw [Complex.normSq_eq_norm_sq, point, Complex.norm_exp_ofReal_mul_I, one_pow]
  rw [Complex.normSq_mul, Complex.normSq_mul, Complex.normSq_natCast, chord,
      Complex.normSq_mul, u, chord] at h
  linear_combination h / 4

theorem sinc_sq [NeZero p] (s : ℝ) (j : Fin p)
    (hn : Real.sin ((j.val-s)*Real.pi/p) ≠ 0) :
    Complex.normSq (coeff node (atTime s) j) =
      (Real.sin ((j.val-s)*Real.pi) /
        ((p : ℝ)*Real.sin ((j.val-s)*Real.pi/p))) ^ 2 := by
  have hp : (p : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne p
  rw [div_pow, eq_div_iff (pow_ne_zero 2 (mul_ne_zero hp hn))]
  exact sinc_cross s j

/-- Removable poles of the real sine quotient have probability one. -/
theorem resonance [NeZero p] (s : ℝ) (j : Fin p)
    (h0 : Real.sin ((j.val-s)*Real.pi/p) = 0) :
    Complex.normSq (coeff node (atTime s) j) = 1 := by
  have hp : (p : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne p
  have hr : point (2*((j.val-s)*Real.pi/p)) = 1 := by
    apply sub_eq_zero.mp
    apply Complex.normSq_eq_zero.mp
    rw [chord, h0]
    norm_num
  have hs := phase_sum s j
  simp only [hr, one_pow, sum_const, card_range, nsmul_eq_mul, mul_one] at hs
  rw [mul_comm] at hs
  rw [mul_right_cancel₀ hp hs, Complex.normSq_eq_norm_sq, point,
      Complex.norm_exp_ofReal_mul_I, one_pow]

theorem at_sample [NeZero p] (k j : Fin p) :
    coeff node (atTime k.val) j = if j = k then 1 else 0 := by
  have same (l t : Fin p) : node l ^ p = node t ^ p := (node_pow l).trans (node_pow t).symm
  let f : Fin p → ℂ := fun i => if i = k then 1 else 0
  have hf : synth node f = atTime k.val := by
    funext l
    change (∑ i : Fin p, conj (node l) ^ i.val * f i) = point (-(k.val:ℝ) * theta l)
    simp [f]
    rw [← map_pow, node, point_pow, point, point, ← Complex.exp_conj]
    simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, neg_mul, Complex.ofReal_neg,
      mul_neg]
  exact congrFun (unique node _ f node_norm node_inj same hf).symm j

theorem point_zero : point 0 = 1 := by simp [point]

theorem point_pi : point Real.pi = -1 := Complex.exp_pi_mul_I

theorem pair (x : ℝ) : point x + point (-x) = 2 * (Real.cos x : ℂ) := by
  unfold point
  rw [Complex.ofReal_neg, Complex.ofReal_cos, Complex.two_cos]

theorem turn (x : ℝ) : point (x + 2 * Real.pi) = point x := by
  rw [point_sum, show 2 * Real.pi = Real.pi + Real.pi by ring, point_sum, point_pi]
  ring

/-- Lift the central frequency by one turn. The sampled phases stay fixed. -/
def raised (l : Fin 3) : ℝ := theta l + if l = 1 then 2 * Real.pi else 0

theorem lifted_tick (l : Fin 3) : point (raised l) = node l := by
  unfold raised node
  split
  · exact turn _
  · rw [add_zero]

theorem lifted_samples (k : ℕ) (l : Fin 3) :
    point (-(k : ℝ) * raised l) = atTime k l := by
  unfold atTime
  rw [neg_mul, neg_mul]
  have e : point ((k : ℝ) * raised l) = point ((k : ℝ) * theta l) := by
    rw [← point_pow, ← point_pow, lifted_tick]
    rfl
  have inv (u : ℝ) : point (-u) = (point u)⁻¹ := by
    unfold point
    rw [Complex.ofReal_neg, neg_mul, Complex.exp_neg]
  rw [inv, inv, e]

theorem lifted_half (j : Fin 3) :
    coeff node (fun l => point (-(1/2) * raised l)) j =
      coeff node (atTime (1/2)) j - 2/3 := by
  have rel : (fun l : Fin 3 => point (-(1/2) * raised l)) =
      fun l => atTime (1/2) l - if l = 1 then 2 else 0 := by
    funext l
    unfold atTime raised
    by_cases e : l = 1
    · subst l
      have t : theta (1 : Fin 3) = 0 := by norm_num [theta]
      simp only [ite_true, t, zero_add, mul_zero, point_zero]
      rw [show -(1/2 : ℝ) * (2 * Real.pi) = -Real.pi by ring]
      unfold point
      rw [Complex.ofReal_neg, neg_mul, Complex.exp_neg_pi_mul_I]
      ring
    · simp only [ite_eq_right e, add_zero, sub_zero]
  rw [rel]
  have one : node (1 : Fin 3) = 1 := by
    unfold node
    rw [show theta (1 : Fin 3) = 0 by norm_num [theta], point_zero]
  unfold coeff
  simp only [Fin.sum_univ_three, one, one_pow, one_mul]
  norm_num
  ring

theorem half_three (j : Fin 3) : coeff node (atTime (1/2)) j =
    if j = 2 then -(1/3 : ℂ) else 2/3 := by
  rw [shifted, Fin.sum_univ_three]
  have zero : theta (0 : Fin 3) = -(2*Real.pi/3) := by norm_num [theta]; ring
  have one : theta (1 : Fin 3) = 0 := by norm_num [theta]
  have two : theta (2 : Fin 3) = 2*Real.pi/3 := by norm_num [theta]
  have pair3 : point (Real.pi/3) + point (-(Real.pi/3)) = 1 := by
    rw [pair, Real.cos_pi_div_three]
    norm_num
  have pairπ : point Real.pi + point (-Real.pi) = -2 := by
    rw [pair, Real.cos_pi]
    norm_num
  rw [zero, one, two, mul_zero, point_zero]
  fin_cases j
  · norm_num
    rw [show (1/2 : ℝ) * (2 * Real.pi / 3) = Real.pi/3 by ring]
    linear_combination pair3
  · norm_num
    rw [show (1/2 : ℝ) * (2 * Real.pi / 3) = Real.pi/3 by ring]
    linear_combination pair3
  · norm_num
    linear_combination pairπ / 3

theorem singleton (j : Fin p) (c : Fin p → ℂ) :
    weight id j c = Complex.normSq (c j) := by
  simp [weight]

theorem half_weights (j : Fin 3) :
    weight id j (coeff node (atTime (1/2))) =
      if j = 2 then (1/9 : ℝ) else 4/9 := by
  rw [singleton, half_three]
  split <;> norm_num [Complex.normSq_eq_norm_sq, norm_div]

theorem raised_weights (j : Fin 3) :
    weight id j (coeff node (fun l => point (-(1/2) * raised l))) =
      if j = 2 then (1 : ℝ) else 0 := by
  rw [singleton, lifted_half, half_three]
  split <;> norm_num [Complex.normSq_eq_norm_sq, norm_div]

#print axioms unit_product
#print axioms gram
#print axioms reconstruct
#print axioms unique
#print axioms normalized
#print axioms flat_masses
#print axioms bounds
#print axioms node_inj
#print axioms node_pow
#print axioms node_norm
#print axioms point_sum
#print axioms point_pow
#print axioms shifted
#print axioms interpolation
#print axioms centered_norm
#print axioms total
#print axioms chord
#print axioms phase_sum
#print axioms geometric
#print axioms sinc_cross
#print axioms sinc_sq
#print axioms resonance
#print axioms at_sample
#print axioms point_zero
#print axioms point_pi
#print axioms pair
#print axioms turn
#print axioms lifted_tick
#print axioms lifted_samples
#print axioms lifted_half
#print axioms half_three
#print axioms singleton
#print axioms half_weights
#print axioms raised_weights

end
end Weights329
