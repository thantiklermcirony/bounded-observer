import Mathlib

/-! Stability of a driven trial vector under a mixed quadratic and cubic envelope. -/
namespace Scale384
open Real Set
noncomputable section

theorem envelope (d v : ℝ → ℝ) (a w : ℝ) (ha : 0 ≤ a) (hw : 0 ≤ w)
    (hd : Continuous d) (h0 : d 0 = 0)
    (hder : ∀ t : ℝ, 0 < t → 0 < d t → HasDerivAt d (v t) t)
    (bound : ∀ t : ℝ, 0 < t → 0 < d t → d t * v t ≤ 3*a^2*t^5+2*w*t*d t)
    (T : ℝ) (hT : 0 ≤ T) : d T ≤ w*T^2+a*T^3 := by
  let f : ℝ → ℝ := fun t => d t - (w*t^2+a*t^3)
  have cf : Continuous f := by unfold f; fun_prop
  have hneg (t : ℝ) (ht : 0 < t) (hf : 0 < f t) : v t ≤ 2*w*t+3*a*t^2 := by
    have high : (w*t^2+a*t^3) < d t := sub_pos.mp hf
    have pos : 0 < d t := lt_of_le_of_lt (by positivity) high
    apply le_of_mul_le_mul_left _ pos
    have h1 := mul_le_mul_of_nonneg_left high.le (show 0 ≤ 3*a*t^2 by positivity)
    have h2 : 0 ≤ 3*a*w*t^4 := by positivity
    linarith only [bound t ht pos, h1, h2]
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
    refine antitoneOn_of_hasDerivWithinAt_nonpos (f' := fun t => v t - (2*w*t+3*a*t^2))
      (convex_Icc s T) cf.continuousOn ?_ ?_
    · intro t ht
      rw [interior_Icc] at ht
      have tp := lt_of_le_of_lt hs0 ht.1
      have hf : 0 < f t := by
        by_contra! h
        exact (not_le.mpr ht.1) (hmax (show t ∈ B from ⟨⟨tp.le,ht.2.le⟩,h⟩))
      have dp : 0 < d t := lt_of_le_of_lt (by positivity) (sub_pos.mp hf)
      have dy : HasDerivAt (fun x : ℝ => w*x^2+a*x^3) (2*w*t+3*a*t^2) t := by
        convert ((((hasDerivAt_id' t).pow 2).const_mul w).add
          (((hasDerivAt_id' t).pow 3).const_mul a)) using 1
        ring
      exact ((hder t tp dp).sub dy).hasDerivWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      have tp := lt_of_le_of_lt hs0 ht.1
      apply sub_nonpos.mpr
      apply hneg t tp
      by_contra! h
      exact (not_le.mpr ht.1) (hmax (show t ∈ B from ⟨⟨tp.le,ht.2.le⟩,h⟩))
  exact last.not_ge ((mon ⟨le_rfl,hsT⟩ ⟨hsT,le_rfl⟩ hsT).trans lows)


theorem transverse (x z : ℝ) (hx : 0 ≤ x)
    (total : 98/100 ≤ 2*x^2+z)
    (rot : z - x^2 ≤ 2*(861/100)*x+1/1000) :
    1/20 ≤ x := by
  by_contra! e
  have h := pow_le_pow_left₀ hx e.le 2
  linarith

theorem budget (r q d : ℝ) (hr : 0 ≤ r) (hq : r ≤ q)
    (hc : d ≤ 59/100 * √r + 20*q) (success : 9/1000 ≤ d) :
    1/10000 ≤ q := by
  by_contra! h
  have a : √r ≤ 1/100 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [sq_sqrt hr]
    linarith
  linarith

theorem separation (fast slow turn err : ℝ)
    (ht : 218/10000 ≤ turn) (he : err ≤ 117/10000)
    (hs : slow ≤ 354/1000000) (h : turn ≤ fast+err) :
    9/1000 ≤ fast-slow ∧ 1/10000 ≤ fast^2 := by
  have hf : 1/100 ≤ fast := by linarith
  constructor
  · linarith
  · linarith [pow_le_pow_left₀ (by norm_num) hf 2]

end
end Scale384
#print axioms Scale384.envelope
#print axioms Scale384.transverse
#print axioms Scale384.budget
#print axioms Scale384.separation
