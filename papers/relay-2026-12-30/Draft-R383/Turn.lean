import Mathlib

/-! Stability of a driven trial vector under a linear error envelope. -/
namespace Turn383
open Real Set
noncomputable section

theorem barrier (d v : ℝ → ℝ) (a w : ℝ) (ha : 0 ≤ a) (hw : 0 ≤ w)
    (hd : Continuous d) (h0 : d 0 = 0)
    (hder : ∀ t : ℝ, 0 < t → 0 < d t → HasDerivAt d (v t) t)
    (bound : ∀ t : ℝ, 0 < t → 0 < d t → d t * v t ≤ a^2*t+w*d t)
    (T : ℝ) (hT : 0 ≤ T) : d T ≤ (w+a)*T := by
  let f : ℝ → ℝ := fun t => d t - (w+a)*t
  have cf : Continuous f := by unfold f; fun_prop
  have hneg (t : ℝ) (ht : 0 < t) (hf : 0 < f t) : v t ≤ w+a := by
    have high : (w+a)*t < d t := sub_pos.mp hf
    have pos : 0 < d t := lt_of_le_of_lt (by positivity) high
    apply le_of_mul_le_mul_left _ pos
    nlinarith only [bound t ht pos, mul_le_mul_of_nonneg_left high.le ha,
      mul_nonneg (mul_nonneg ha hw) ht.le]
  by_contra! bad
  have last : 0 < f T := sub_pos.mpr bad
  let B := Icc 0 T ∩ f ⁻¹' Iic (0:ℝ)
  have zero : (0:ℝ) ∈ B := by
    refine ⟨⟨le_rfl,hT⟩,?_⟩
    simp [f,h0]
  have cp : IsCompact B := isCompact_Icc.inter_right (isClosed_Iic.preimage cf)
  obtain ⟨s,hs,hmax⟩ := cp.exists_isMaxOn (f := id) ⟨0,zero⟩ continuousOn_id
  have hs0 : 0 ≤ s := hs.1.1
  have hsT : s ≤ T := hs.1.2
  have lows : f s ≤ 0 := hs.2
  have mon : AntitoneOn f (Icc s T) := by
    refine antitoneOn_of_hasDerivWithinAt_nonpos (f' := fun t => v t - (w+a))
      (convex_Icc s T) cf.continuousOn ?_ ?_
    · intro t ht
      rw [interior_Icc] at ht
      have tp := lt_of_le_of_lt hs0 ht.1
      have hf : 0 < f t := by
        by_contra! h
        exact (not_le.mpr ht.1) (hmax (show t ∈ B from ⟨⟨tp.le,ht.2.le⟩,h⟩))
      have dp : 0 < d t := lt_of_le_of_lt (by positivity) (sub_pos.mp hf)
      have dx := (hder t tp dp).sub ((hasDerivAt_id' t).const_mul (w+a))
      rw [mul_one] at dx
      exact dx.hasDerivWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      have tp := lt_of_le_of_lt hs0 ht.1
      apply sub_nonpos.mpr
      apply hneg t tp
      by_contra! h
      exact (not_le.mpr ht.1) (hmax (show t ∈ B from ⟨⟨tp.le,ht.2.le⟩,h⟩))
  exact last.not_ge ((mon ⟨le_rfl,hsT⟩ ⟨hsT,le_rfl⟩ hsT).trans lows)

theorem readout (a w r p : ℝ) (hr : 42/100 ≤ r)
    (hw : w ≤ 49/1000) (ha : a ≤ 212/1000) (hp : r ≤ p+w+a) :
    2/100 ≤ p^2 := by
  have low : 159/1000 ≤ p := by linarith
  linarith [pow_le_pow_left₀ (by norm_num) low 2]

end
end Turn383
#print axioms Turn383.barrier
#print axioms Turn383.readout
