import Mathlib

namespace RecordLaw

open Finset

/-- A faithful real pairing suffices for exact membership from a finite table. -/
theorem projection {ι V : Type*} [Fintype ι] [AddCommGroup V] [Module ℝ V]
    (g : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (faith : ∀ z, g z z = 0 → z = 0)
    (sym : ∀ v w, g v w = g w v)
    (p : ι → V) (x : V) (unit : g x x = 1)
    (coords : ∀ i, g (p i) (∑ j, g (p j) x • p j) = g (p i) x) :
    (∑ i, (g (p i) x)^2) = 1 ↔ x = ∑ j, g (p j) x • p j := by
  let y := ∑ j, g (p j) x • p j
  have hxy : g x y = ∑ i, (g (p i) x)^2 := by
    unfold y
    rw [map_sum]
    apply sum_congr rfl
    intro i _
    rw [map_smul, smul_eq_mul, sym x, pow_two]
  have hz : g y (x-y) = 0 := by
    have h : ∀ i, g (p i) (x-y) = 0 := by
      intro i
      rw [map_sub, show g (p i) y = g (p i) x from coords i, sub_self]
    conv_lhs =>
      arg 1
      unfold y
    simp [map_sum, map_smul, LinearMap.sum_apply, h]
  constructor
  · intro h
    apply sub_eq_zero.mp
    apply faith
    change g (x-y) (x-y) = 0
    rw [map_sub g, LinearMap.sub_apply, hz, sub_zero, map_sub, unit, hxy, h, sub_self]
  · intro he
    have h : y = x := he.symm
    rw [← hxy, h, unit]

/-- Scalar coefficients of a mirrored echo, formed by the Cauchy product. -/
def echo (u : ℕ → ℝ) (n : ℕ) :=
  ∑ i ∈ range (n+1), ((-1:ℝ)^i * u i)*u (n-i)

theorem noEarlier (u : ℕ → ℝ) (d n : ℕ)
    (h : ∀ k < d, u k = 0) (hn : n < 2*d) : echo u n = 0 := by
  unfold echo
  apply sum_eq_zero
  intro i hi
  by_cases hh : i < d
  · rw [h i hh, mul_zero, zero_mul]
  · rw [h (n-i) (by omega), mul_zero]

theorem first (u : ℕ → ℝ) (d : ℕ) (h : ∀ k < d, u k = 0) :
    echo u (2*d) = (-1:ℝ)^d * (u d)^2 := by
  unfold echo
  rw [sum_eq_single d]
  · rw [show 2*d-d=d by omega]
    ring
  · intro i hi ne
    have ile := mem_range.mp hi
    by_cases hh : i < d
    · rw [h i hh, mul_zero, zero_mul]
    · rw [h (2*d-i) (by omega), mul_zero]
  · intro h'
    exact (h' (mem_range.mpr (by omega))).elim

theorem detects {ι : Type*} [Fintype ι] (u : ι → ℕ → ℝ) (d : ℕ)
    (h : ∀ i, ∀ k < d, u i k = 0) (a : ι) (ha : u a d ≠ 0) :
    (∀ n < 2*d, (∑ i, echo (u i) n) = 0) ∧
    (∑ i, echo (u i) (2*d)) ≠ 0 := by
  constructor
  · intro n hn
    exact sum_eq_zero fun i _ => noEarlier _ d n (h i) hn
  · have hp : 0 < ∑ i, (u i d)^2 :=
      lt_of_lt_of_le (sq_pos_of_ne_zero ha)
        (single_le_sum (f:=fun i => (u i d)^2)
          (fun i _ => sq_nonneg (u i d)) (mem_univ a))
    simp_rw [fun i => first (u i) d (h i)]
    rw [← mul_sum]
    exact mul_ne_zero (pow_ne_zero d (by norm_num)) hp.ne'

end RecordLaw
#print axioms RecordLaw.projection
#print axioms RecordLaw.noEarlier
#print axioms RecordLaw.first
#print axioms RecordLaw.detects
