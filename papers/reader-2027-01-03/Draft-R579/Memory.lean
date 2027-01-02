import Mathlib

/-! Finite-energy comparison, as used after projection onto one integer fibre.
Weights here have total one. No dynamics, tensor factors or entropy axioms
are implicit in the formal statements. -/
namespace ObserverCapacity
open Finset Real
noncomputable section

theorem kink (x z : ℤ) :
    (|((x:ℝ)+1)-z| + |((x:ℝ)-1)-z|)/2 =
    |(x:ℝ)-z| + if x=z then 1 else 0 := by
  rcases lt_trichotomy x z with h|h|h
  · have hx : (x:ℝ)+1 ≤ z := by exact_mod_cast (show x+1 ≤ z by omega)
    rw [ite_eq_right h.ne, abs_of_nonpos (by linarith : (x:ℝ)+1-z ≤ 0),
      abs_of_nonpos (by linarith : (x:ℝ)-1-z ≤ 0),
      abs_of_nonpos (by linarith : (x:ℝ)-z ≤ 0)]
    ring
  · subst x
    simp
  · have hx : (z:ℝ)+1 ≤ x := by exact_mod_cast (show z+1 ≤ x by omega)
    rw [ite_eq_right h.ne', abs_of_nonneg (by linarith : (x:ℝ)+1-z ≥ 0),
      abs_of_nonneg (by linarith : (x:ℝ)-1-z ≥ 0),
      abs_of_nonneg (by linarith : (x:ℝ)-z ≥ 0)]
    ring

theorem fibre {ι : Type*} [Fintype ι] (x : ι → ℤ)
    (p l c r : ι → ℝ) (hl : ∀ i, 0 ≤ l i) (hr : ∀ i, 0 ≤ r i)
    (mass : ∑ i, p i = 1) (same : ∀ i, l i + c i + r i = p i)
    (law : ∀ f : ℤ → ℝ,
      (∑ i, p i * ((f (x i+1)+f (x i-1))/2)) =
      ∑ i, (l i*f (x i-1) + c i*f (x i) + r i*f (x i+1)))
    (z : ℤ) :
    (∑ i, p i * (if x i = z then (1:ℝ) else 0)) ≤ 1 - ∑ i, c i := by
  have h := law (fun y => |(y:ℝ)-z|)
  simp only [Int.cast_add,Int.cast_one,Int.cast_sub,kink] at h
  have e : (∑ i, p i * (|(x i:ℝ)-z| + if x i = z then (1:ℝ) else 0)) ≤
      ∑ i, (p i * (|(x i:ℝ)-z|) + (p i-c i)) := by
    rw [h]
    apply Finset.sum_le_sum
    intro i _
    have hp : |(x i:ℝ)+1-z| ≤ |(x i:ℝ)-z|+1 := by
      rw [show (x i:ℝ)+1-z = ((x i:ℝ)-z)+1 by ring]
      simpa using abs_add_le ((x i:ℝ)-z) 1
    have hm : |(x i:ℝ)-1-z| ≤ |(x i:ℝ)-z|+1 := by
      rw [show (x i:ℝ)-1-z = ((x i:ℝ)-z)-1 by ring]
      simpa using abs_sub ((x i:ℝ)-z) 1
    rw [← same i]
    linarith [mul_le_mul_of_nonneg_left hp (hr i), mul_le_mul_of_nonneg_left hm (hl i)]
  simp only [mul_add,Finset.sum_add_distrib,Finset.sum_sub_distrib,mass] at e
  exact le_of_add_le_add_left e

theorem capacity {ι κ : Type*} [Fintype ι] [Fintype κ]
    (p : ι → ℝ) (g : κ → ι → ℝ)
    (hp : ∀ i, 0 < p i) (hg : ∀ j i, 0 < g j i)
    (mass : ∑ i, p i = 1) (chain : ∀ i, p i ≤ ∏ j, g j i)
    (a : ℝ) (ha : 0 < a)
    (cost : (∑ j, ∑ i, p i*g j i) ≤ Fintype.card κ * a) :
    1 ≤ (Fintype.card ι : ℝ)*a^(Fintype.card κ) := by
  have point (i : ι) : p i - a^(Fintype.card κ) ≤
      (∑ j, p i * g j i)/a - Fintype.card κ * p i := by
    have hl := Real.log_le_log (hp i) (chain i)
    rw [Real.log_prod (fun j _ => (hg j i).ne')] at hl
    have hl' := Real.log_le_sub_one_of_pos (div_pos (pow_pos ha (Fintype.card κ)) (hp i))
    rw [Real.log_div (pow_pos ha _).ne' (hp i).ne',Real.log_pow] at hl'
    have hr : (∑ j, (Real.log (g j i) - Real.log a)) ≤
        ∑ j, (g j i/a-1) := by
      apply Finset.sum_le_sum
      intro j _
      rw [← Real.log_div (hg j i).ne' ha.ne']
      exact Real.log_le_sub_one_of_pos (div_pos (hg j i) ha)
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, Finset.sum_const,
      Finset.sum_const, Finset.card_univ, nsmul_eq_mul, nsmul_eq_mul, mul_one,
      ← Finset.sum_div] at hr
    have adj : 1-a^Fintype.card κ/p i ≤ (∑ j, g j i)/a - Fintype.card κ := by
      linarith
    have e := mul_le_mul_of_nonneg_left adj (hp i).le
    rw [mul_sub,mul_one,mul_div_cancel₀ _ (hp i).ne', mul_sub, ← mul_div_assoc,
      Finset.mul_sum, mul_comm (p i) (Fintype.card κ : ℝ)] at e
    exact e
  have tot := Finset.sum_le_sum (s := univ) (fun i _ => point i)
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, mass,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.sum_div,
    Finset.sum_comm, ← Finset.mul_sum, mass, mul_one] at tot
  have he := (div_le_iff₀ ha).mpr cost
  linarith

theorem one_bit {ι κ : Type*} [Fintype ι] [Fintype κ]
    (p : ι → ℝ) (g : κ → ι → ℝ)
    (hp : ∀ i, 0 < p i) (hg : ∀ j i, 0 < g j i)
    (mass : ∑ i, p i = 1) (chain : ∀ i, p i ≤ ∏ j, g j i)
    (cost : ∀ j, ∑ i, p i*g j i ≤ 1/2) :
    2^Fintype.card κ ≤ Fintype.card ι := by
  have hs := Finset.sum_le_sum (s := univ) (fun j _ => cost j)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at hs
  have h := capacity p g hp hg mass chain (1/2) (by norm_num) hs
  rw [div_pow,one_pow, ← mul_div_assoc,mul_one,le_div_iff₀ (by positivity),one_mul] at h
  exact_mod_cast h

end
end ObserverCapacity
#print axioms ObserverCapacity.kink
#print axioms ObserverCapacity.fibre
#print axioms ObserverCapacity.capacity
#print axioms ObserverCapacity.one_bit
