import Acoustic
import Index

/-!
# Joining the index and work arguments
Inputs include the determinant-to-slope identification, the constrained
principal symbol and the derivatives along the frozen state path. The
matrix analysis, PDE reduction and path construction are in the paper.
-/
noncomputable section
open Set
namespace ObserverBridge

theorem two_channels {F m g a b c fq fu l w : ℝ → ℝ} {r V : ℝ}
    (hr : 0 < r) (hV : V ≠ 0)
    (gpos : ∀ t ∈ Icc (0 : ℝ) 1, 0 < g t)
    (mpos : ∀ t ∈ Icc (0 : ℝ) 1, 0 < m t)
    (cont : ContinuousOn (fun t => F t / m t) (Icc 0 1))
    (rest : F 0 = 0)
    (df : ∀ t ∈ Ioo (0 : ℝ) 1, HasDerivAt F
      (fq t*(t*V*V/(g t)^2)+fu t*V) t)
    (dm : ∀ t ∈ Ioo (0 : ℝ) 1, HasDerivAt m
      (c t*m t*(t*V*V/(g t)^2)) t)
    (ha : ∀ t ∈ Ioo (0 : ℝ) 1, r*g t*m t*a t = fq t-c t*F t)
    (hb : ∀ t ∈ Ioo (0 : ℝ) 1, r*g t*m t*b t = fu t)
    (trace : ∀ t ∈ Ioo (0 : ℝ) 1, l t+w t = Acoustic.tr (a t) (b t) (g t) (t*V))
    (integer : ∀ t ∈ Ioo (0 : ℝ) 1, ∃ i : ℤ, l t+w t = (i : ℝ))
    (opposite : ∀ t ∈ Ioo (0 : ℝ) 1, l t*w t < 0)
    (bounded : ∀ t ∈ Ioo (0 : ℝ) 1, |l t| ≤ 1 ∧ |w t| ≤ 1) :
    F 1 = 0 := by
  have h : (fun t => F t / m t) 1 = 0 := by
    apply Acoustic.reciprocal (τ := fun t => Acoustic.tr (a t) (b t) (g t) (t*V))
      (V := V) hr.le (by simp [rest]) cont
    · intro t ht
      have hh : t ∈ Icc (0 : ℝ) 1 := Ioo_subset_Icc_self ht
      exact Acoustic.path_derivative (gpos t hh)
        (mul_ne_zero ht.1.ne' hV) (mpos t hh) rfl (df t ht) (dm t ht) (ha t ht) (hb t ht)
    · intro t ht
      obtain ⟨i,hi⟩ := integer t ht
      rw [← trace t ht]
      exact (LaurentIndex.signed_cancellation (opposite t ht) (bounded t ht).1
        (bounded t ht).2 hi).2.1
  exact (div_eq_zero_iff.mp h).resolve_right (mpos 1 (right_mem_Icc.mpr zero_le_one)).ne'

#print axioms two_channels
end ObserverBridge
