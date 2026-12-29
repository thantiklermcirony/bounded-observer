import Mathlib

/-! R378. Scalar conclusions from the Choi and trace bounds, the
symmetry conflict, and a purity obstruction. The matrix premises
are proved separately in the research notes. -/
namespace Fidelity378

theorem ordinary {d x F : ℝ} (hd : 0 < d)
    (h : d^2 * F ≤ d + x*d*(d-1)) :
    F ≤ x + (1-x)/d := by
  apply (mul_le_mul_iff_right₀ (pow_pos hd 2)).mp
  calc
    _ ≤ d + x*d*(d-1) := h
    _ = _ := by field_simp; ring

theorem spin {d x F : ℝ} (hd : 0 < d)
    (h : d^2 * F ≤ d - 2*d*F + x*d*(d+1)) :
    F ≤ x + (1-x)/(d+2) := by
  apply (mul_le_mul_iff_right₀ (show 0 < d*(d+2) by positivity)).mp
  calc
    _ ≤ d + x*d*(d+1) := by linarith only [h]
    _ = _ := by field_simp; ring

theorem zero_tensor {ι : Type*} (T : ι → ι → ι → ι → ℂ)
    (symm : ∀ a b c d, T a b c d = T b a c d)
    (skew : ∀ a b c d, T a b c d = -T a d c b) (a b c d : ι) :
    T a b c d = 0 := by
  have flip : T a b c d = -T a b c d := by
    calc
      _ = T b a c d := symm _ _ _ _
      _ = -T b d c a := skew _ _ _ _
      _ = -T d b c a := by rw [symm b d]
      _ = T d a c b := by rw [skew d b, neg_neg]
      _ = T a d c b := symm _ _ _ _
      _ = -T a b c d := skew _ _ _ _
  have hz : (2:ℂ) * T a b c d = 0 := by
    rw [two_mul]
    exact eq_neg_iff_add_eq_zero.mp flip
  exact (mul_eq_zero.mp hz).resolve_left (by norm_num)

theorem purity {d r p : ℝ} (hd : 0 < d) (hr : 0 ≤ r)
    (hp : p ≤ 1/d) (h : 1 ≤ r*p) : d ≤ r := by
  have h1 := h.trans (mul_le_mul_of_nonneg_left hp hr)
  rw [← mul_div_assoc, mul_one, le_div_iff₀ hd, one_mul] at h1
  exact h1

theorem storage {D h r n : ℕ} (hr : 1 < r)
    (hi : D*h ≤ r^n) (pos : 0 < D*h) : D*h < r^(n+1) := by
  rw [pow_succ]
  exact lt_of_le_of_lt hi (by simpa using Nat.mul_lt_mul_of_pos_left hr (pos.trans_le hi))

#print axioms ordinary
#print axioms spin
#print axioms zero_tensor
#print axioms purity
#print axioms storage

end Fidelity378
