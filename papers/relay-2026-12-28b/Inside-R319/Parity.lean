import Mathlib.LinearAlgebra.Charpoly.Basic
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

namespace Parity319
noncomputable section
open Polynomial Module

variable {𝕜 V W Z : Type*} [Field 𝕜] [AddCommGroup V] [Module 𝕜 V]
  [AddCommGroup W] [Module 𝕜 W] [AddCommGroup Z] [Module 𝕜 Z]

/-- If two readers agree on the first d iterates, they agree on all of them. -/
theorem finite_orbit [FiniteDimensional 𝕜 V]
    (D : End 𝕜 V) (F G : V →ₗ[𝕜] W) (u : V) (hu : u ≠ 0)
    (h : ∀ i < finrank 𝕜 V, F ((D^i) u) = G ((D^i) u)) (j : ℕ) :
    F ((D^j) u) = G ((D^j) u) := by
  have : Nontrivial V := ⟨u, 0, hu⟩
  have hp := Module.finrank_pos (R := 𝕜) (M := V)
  have hne : D.charpoly ≠ 1 := by
    intro he
    have hd := D.charpoly_natDegree
    rw [he, natDegree_one] at hd
    exact hp.ne hd
  have ht := natDegree_modByMonic_lt (X^j) D.charpoly_monic hne
  rw [D.charpoly_natDegree] at ht
  rw [D.pow_eq_aeval_mod_charpoly j, aeval_eq_sum_range' ht,
      LinearMap.sum_apply, map_sum, map_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [LinearMap.smul_apply, map_smul, map_smul, h i (Finset.mem_range.mp hi)]

theorem lift_power (D : End 𝕜 V) (T : End 𝕜 W) (U : V →ₗ[𝕜] W) (u : V)
    (h : ∀ i : ℕ, T (U ((D^i) u)) = U (D ((D^i) u))) (j : ℕ) :
    (T^j) (U u) = U ((D^j) u) := by
  induction j with
  | zero => simp
  | succ i hi =>
    rw [pow_succ', pow_succ' D, mul_apply_eq_comp, mul_apply_eq_comp, hi, h]

theorem lift_polynomial (D : End 𝕜 V) (T : End 𝕜 W) (U : V →ₗ[𝕜] W) (u : V)
    (h : ∀ i : ℕ, T (U ((D^i) u)) = U (D ((D^i) u))) (p : 𝕜[X]) :
    (aeval T p) (U u) = U ((aeval D p) u) := by
  rw [aeval_eq_sum_range T, aeval_eq_sum_range D,
      LinearMap.sum_apply, LinearMap.sum_apply, map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [LinearMap.smul_apply, LinearMap.smul_apply, map_smul, lift_power D T U u h i]

theorem transfer_null [FiniteDimensional 𝕜 V]
    (D : End 𝕜 V) (T : End 𝕜 W) (U : V →ₗ[𝕜] W) (hU : Function.Injective U)
    (u : V) (hu : u ≠ 0)
    (h : ∀ i < finrank 𝕜 V, T (U ((D^i) u)) = U (D ((D^i) u)))
    (p : 𝕜[X]) (hp : aeval T p = 0) : (aeval D p) u = 0 := by
  have ha := finite_orbit D (T.comp U) (U.comp D) u hu h
  apply hU
  rw [← lift_polynomial D T U u ha, hp, LinearMap.zero_apply, map_zero]

theorem coprime_zero (D : End 𝕜 V) (u : V) (p q : 𝕜[X]) (hc : IsCoprime p q)
    (hp : (aeval D p) u = 0) (hq : (aeval D q) u = 0) : u = 0 := by
  obtain ⟨a,b,h⟩ := hc
  have hz := congrArg (fun f : 𝕜[X] => (aeval D f) u) h
  simp only [map_add, map_mul, map_one, LinearMap.add_apply, mul_apply_eq_comp,
    hp, hq, map_zero, add_zero, one_apply_eq_self] at hz
  exact hz.symm

/-- With coprime annihilators, one lift identity fails before the dimension is exhausted. -/
theorem detector_order [FiniteDimensional 𝕜 V]
    (D : End 𝕜 V) (T : End 𝕜 W) (S : End 𝕜 Z)
    (U : V →ₗ[𝕜] W) (J : V →ₗ[𝕜] Z)
    (hU : Function.Injective U) (hJ : Function.Injective J)
    (p q : 𝕜[X]) (hc : IsCoprime p q) (hp : aeval T p = 0) (hq : aeval S q = 0)
    (u : V) (hu : u ≠ 0) :
    ∃ i < finrank 𝕜 V, T (U ((D^i) u)) ≠ U (D ((D^i) u)) ∨
                          S (J ((D^i) u)) ≠ J (D ((D^i) u)) := by
  by_contra! h
  exact hu (coprime_zero D u p q hc
    (transfer_null D T U hU u hu (fun i hi => (h i hi).1) p hp)
    (transfer_null D S J hJ u hu (fun i hi => (h i hi).2) q hq))

theorem crossed_floor (mean int2 half2 : ℝ) (h : 1/4 ≤ int2+half2-2*mean*mean) :
    1/4 ≤ (int2-mean^2)+(half2-mean^2) := by linarith

theorem four_floor (a b x y : ℝ) (h₁ : 1/4 ≤ a+x) (h₂ : 1/4 ≤ b+y) :
    1/2 ≤ a+b+x+y := by linarith

theorem trace_floor {ι : Type*} [Fintype ι] (c : ι → ℝ) (hc : ∀ i, 1/2 ≤ c i) :
    (Fintype.card ι : ℝ) / 2 ≤ ∑ i, c i := by
  calc
    _ = ∑ _i : ι, (1/2:ℝ) := by simp [div_eq_mul_inv]
    _ ≤ _ := Finset.sum_le_sum fun i _ => hc i

theorem radius (R first last m : ℝ) (hf : -R ≤ first) (hl : last ≤ R)
    (h : 2*m*(1/2) ≤ last-first) : m ≤ 2*R := by linarith

end

#print axioms finite_orbit
#print axioms lift_power
#print axioms lift_polynomial
#print axioms transfer_null
#print axioms coprime_zero
#print axioms detector_order
#print axioms crossed_floor
#print axioms four_floor
#print axioms trace_floor
#print axioms radius

end Parity319
