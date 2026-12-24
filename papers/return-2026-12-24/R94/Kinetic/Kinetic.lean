import Mathlib

/-! R94. Stress trace at emission, for a distribution with known mean recoil. -/
namespace BO94.Kinetic
noncomputable section

def bonus (m x : ℝ) : ℝ := m*x/(m+x)

theorem event {m k d : ℝ} (hm : 0 < m) (hk : 0 ≤ k) :
    d-k + k*(2*m+k)/(m+k) = d + bonus m k := by
  unfold bonus
  field_simp
  ring

theorem chord {m x b : ℝ} (hm : 0 < m) (hx : 0 ≤ x) (hb : x ≤ b) :
    bonus m x - m*x/(m+b) = m*x*(b-x)/((m+x)*(m+b)) ∧
    m*x/(m+b) ≤ bonus m x := by
  have hp : 0 < m+b := by linarith
  have h : bonus m x - m*x/(m+b) = m*x*(b-x)/((m+x)*(m+b)) := by
    unfold bonus
    field_simp
    ring
  refine ⟨h,sub_nonneg.mp ?_⟩
  rw [h]
  have : 0 ≤ b-x := by linarith
  positivity

theorem tangent {m x k : ℝ} (hm : 0 < m) (hx : 0 ≤ x) (hk : 0 ≤ k) :
    bonus m k + m^2/(m+k)^2*(x-k) - bonus m x =
      m^2*(x-k)^2/((m+k)^2*(m+x)) ∧
    bonus m x ≤ bonus m k + m^2/(m+k)^2*(x-k) := by
  have h : bonus m k + m^2/(m+k)^2*(x-k) - bonus m x =
      m^2*(x-k)^2/((m+k)^2*(m+x)) := by
    unfold bonus
    field_simp
    ring
  refine ⟨h,sub_nonneg.mp ?_⟩
  rw [h]
  positivity

theorem enclosure {ι : Type*} [Fintype ι] (w x : ι → ℝ) {m b k d : ℝ}
    (hm : 0 < m) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i) (hb : ∀ i, x i ≤ b)
    (hn : ∑ i, w i = 1) (he : ∑ i, w i*x i = k) :
    d+m*k/(m+b) ≤ ∑ i, w i*(d+bonus m (x i)) ∧
    ∑ i, w i*(d+bonus m (x i)) ≤ d+bonus m k := by
  have hk : 0 ≤ k := he ▸ Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (hx i)
  constructor
  · calc
      _ = ∑ i, (w i*d + (w i*x i)*(m/(m+b))) := by
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul, he, hn]
        ring
      _ ≤ _ := by
        apply Finset.sum_le_sum
        intro i _
        have h := mul_le_mul_of_nonneg_left (chord hm (hx i) (hb i)).2 (hw i)
        rw [mul_add]
        exact add_le_add (le_refl _) (by convert h using 1; ring)
  · calc
      _ ≤ ∑ i, (w i*(d+bonus m k-m^2/(m+k)^2*k)+(w i*x i)*(m^2/(m+k)^2)) := by
        apply Finset.sum_le_sum
        intro i _
        have h := mul_le_mul_of_nonneg_left (tangent hm (hx i) hk).2 (hw i)
        linarith only [h]
      _ = _ := by
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul, hn, he]
        ring

#print axioms event
#print axioms chord
#print axioms tangent
#print axioms enclosure
end
end BO94.Kinetic
