import AtlasLaw

noncomputable section
open scoped Real

namespace NodeAverage

/-- The K equally spaced nodes centred on zero. -/
def node (K : ℕ) (j : Fin K) : ℝ :=
  (2 * (j.val : ℝ) + 1 - (K : ℝ)) * π / (K : ℝ)

theorem strictMono (K : ℕ) : StrictMono (node K) := by
  intro i j hij
  have lt : (i.val : ℝ) < j.val := Nat.cast_lt.mpr hij
  have pos : 0 < (K : ℝ) := by exact_mod_cast Nat.zero_lt_of_lt j.isLt
  unfold node
  exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_right (by linarith) Real.pi_pos) pos

theorem interior (K : ℕ) (j : Fin K) : -π < node K j ∧ node K j < π := by
  have lo : 0 ≤ (j.val : ℝ) := by positivity
  have hi : (j.val : ℝ) + 1 ≤ K := by exact_mod_cast j.isLt
  have pos : 0 < (K : ℝ) := by linarith
  unfold node
  rw [lt_div_iff₀ pos, div_lt_iff₀ pos]
  constructor
  · rw [neg_mul, mul_comm π, ← neg_mul]
    exact mul_lt_mul_of_pos_right (by linarith) Real.pi_pos
  · rw [mul_comm π]
    exact mul_lt_mul_of_pos_right (by linarith) Real.pi_pos

/-- Every frequency strictly below K cancels in both quadratures.
    The positive half-step sine permits cancellation without taking a limit. -/
theorem mode {K m : ℕ} (hm : 0 < m) (hk : m < K) :
    (∑ j : Fin K, Real.cos (m * node K j)) = 0 ∧
    (∑ j : Fin K, Real.sin (m * node K j)) = 0 := by
  let a : ℝ := 2 * (m : ℝ) * π / (K : ℝ)
  let b : ℝ := (m : ℝ) * (1 - (K : ℝ)) * π / (K : ℝ)
  have pos : 0 < (K : ℝ) := by exact_mod_cast hm.trans hk
  have half : a / 2 = (m : ℝ) * π / (K : ℝ) := by unfold a; ring
  have nz : Real.sin (a / 2) ≠ 0 := by
    rw [half]
    apply ne_of_gt
    apply Real.sin_pos_of_pos_of_lt_pi (by positivity)
    rw [div_lt_iff₀ pos, mul_comm π]
    exact mul_lt_mul_of_pos_right (Nat.cast_lt.mpr hk) Real.pi_pos
  have stop : Real.sin ((K : ℝ) * a / 2) = 0 := by
    rw [show (K : ℝ) * a / 2 = (m : ℝ) * π by unfold a; field_simp, Real.sin_nat_mul_pi]
  have arg (j : Fin K) : (m : ℝ) * node K j = a * (j.val : ℝ) + b := by
    unfold node a b
    ring
  have index (f : ℝ → ℝ) :
      (∑ j : Fin K, f (m * node K j)) =
      ∑ i ∈ Finset.range K, f (a * (i : ℝ) + b) := by
    simp_rw [arg]
    exact Fin.sum_univ_eq_sum_range (fun i => f (a * (i : ℝ) + b)) K
  rw [index Real.cos, index Real.sin]
  constructor
  · apply (mul_eq_zero.mp ?_).resolve_left nz
    rw [Real.sin_mul_sum_cos, stop, zero_mul]
  · apply (mul_eq_zero.mp ?_).resolve_left nz
    rw [Real.sin_mul_sum_sin, stop, zero_mul]

/-- The centred node rule integrates every real trigonometric polynomial
    of degree at most K - 1 against the uniform angular mean. -/
theorem sum_nodes (K : ℕ) (a : ℝ) (C S : ℕ → ℝ) :
    (∑ j : Fin K, (a + ∑ m ∈ Finset.Ico 1 K,
      (C m * Real.cos (m * node K j) + S m * Real.sin (m * node K j)))) = (K : ℝ) * a := by
  rw [Finset.sum_add_distrib, Finset.sum_comm (s := Finset.univ) (t := Finset.Ico 1 K)]
  have vanish (m : ℕ) (hm : m ∈ Finset.Ico 1 K) :
      (∑ j : Fin K, (C m * Real.cos (m * node K j) +
        S m * Real.sin (m * node K j))) = 0 := by
    obtain ⟨lo, hi⟩ := Finset.mem_Ico.mp hm
    obtain ⟨c, s⟩ := mode lo hi
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, c, s, mul_zero,
      mul_zero, add_zero]
  rw [Finset.sum_eq_zero vanish]
  simp

theorem mean_nodes (K : ℕ) (hK : 0 < K) (a : ℝ) (C S : ℕ → ℝ) :
    (∑ j : Fin K, (a + ∑ m ∈ Finset.Ico 1 K,
      (C m * Real.cos (m * node K j) + S m * Real.sin (m * node K j)))) / (K : ℝ) = a := by
  rw [sum_nodes]
  have pos : 0 < (K : ℝ) := by exact_mod_cast hK
  field_simp

end NodeAverage

#print axioms NodeAverage.strictMono
#print axioms NodeAverage.interior
#print axioms NodeAverage.mode
#print axioms NodeAverage.sum_nodes
#print axioms NodeAverage.mean_nodes


