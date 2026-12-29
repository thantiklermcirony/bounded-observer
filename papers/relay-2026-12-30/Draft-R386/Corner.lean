import Mathlib

/-! Selected algebra and comparison bounds for the corner reader. -/
namespace Corner386
open Real Set
noncomputable section

theorem hop (d x : ℝ) :
    (x+1)*(d-(x+1)) - x*(d-x) = (d-1)-2*x := by ring

theorem countMoment (N p m second : ℝ)
    (h : 0 ≤ N) (mean : m = N*p)
    (fac : second-m = N*(N-1)*p^2) :
    second-m^2 = N*p*(1-p) ∧ second-m^2 ≤ N/4 := by
  have eq : second-m^2 = N*p*(1-p) := by rw [mean] at fac ⊢; linarith
  exact ⟨eq, by rw [eq]; nlinarith [mul_nonneg h (sq_nonneg (p-1/2))]⟩

/-- Distance comparison with a variable source bound. -/
theorem driven (d v F w : ℝ → ℝ) (a : ℝ) (ha : 0 ≤ a)
    (hFd : ∀ t, HasDerivAt F (w t) t) (hf0 : F 0 = 0)
    (hF : ∀ t : ℝ, 0 ≤ t → 0 ≤ F t)
    (hd : Continuous d) (h0 : d 0 = 0)
    (hder : ∀ t : ℝ, 0 < t → 0 < d t → HasDerivAt d (v t) t)
    (bound : ∀ t : ℝ, 0 < t → 0 < d t → d t * v t ≤ 3*a^2*t^5+w t*d t)
    (T : ℝ) (hT : 0 ≤ T) : d T ≤ F T+a*T^3 := by
  let f : ℝ → ℝ := fun t => d t - (F t+a*t^3)
  have cF : Continuous F := continuous_iff_continuousAt.mpr fun t => (hFd t).continuousAt
  have cf : Continuous f := by unfold f; fun_prop
  have hneg (t : ℝ) (ht : 0 < t) (hf : 0 < f t) : v t ≤ w t+3*a*t^2 := by
    have high : (F t+a*t^3) < d t := sub_pos.mp hf
    have hFt := hF t ht.le
    have pos : 0 < d t := lt_of_le_of_lt (by positivity) high
    apply le_of_mul_le_mul_left _ pos
    have h1 := mul_le_mul_of_nonneg_left high.le (show 0 ≤ 3*a*t^2 by positivity)
    have h2 : 0 ≤ 3*a*t^2*F t := by positivity
    linarith only [bound t ht pos, h1, h2]
  by_contra! bad
  have last : 0 < f T := sub_pos.mpr bad
  let B := Icc 0 T ∩ f ⁻¹' Iic (0:ℝ)
  have zero : (0:ℝ) ∈ B := by
    refine ⟨⟨le_rfl,hT⟩,?_⟩
    simp [f,h0,hf0]
  have cp : IsCompact B := isCompact_Icc.inter_right (isClosed_Iic.preimage cf)
  obtain ⟨s,hs,hmax⟩ := cp.exists_isMaxOn (f := id) ⟨0,zero⟩ continuousOn_id
  have hs0 : 0 ≤ s := hs.1.1
  have hsT : s ≤ T := hs.1.2
  have lows : f s ≤ 0 := hs.2
  have mon : AntitoneOn f (Icc s T) := by
    refine antitoneOn_of_hasDerivWithinAt_nonpos (f' := fun t => v t - (w t+3*a*t^2))
      (convex_Icc s T) cf.continuousOn ?_ ?_
    · intro t ht
      rw [interior_Icc] at ht
      have tp := lt_of_le_of_lt hs0 ht.1
      have hf : 0 < f t := by
        by_contra! h
        exact (not_le.mpr ht.1) (hmax (show t ∈ B from ⟨⟨tp.le,ht.2.le⟩,h⟩))
      have hFt := hF t tp.le
      have dp : 0 < d t := lt_of_le_of_lt (by positivity) (sub_pos.mp hf)
      have dy : HasDerivAt (fun x : ℝ => F x+a*x^3) (w t+3*a*t^2) t := by
        convert ((hFd t).add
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



theorem leadWeight (x z k : ℝ) (h : x^2 ≤ 1)
    (hz : 1-x^2/2 ≤ z) (hk : 1-x^2/3 ≤ k) :
    1-(5/6)*x^2+x^4/6 ≤ z*k := by
  have h1 : 0 ≤ 1-x^2/3 := by linarith
  have h2 : 0 ≤ z := by linarith
  convert mul_le_mul hz hk h1 h2 using 1
  ring

theorem localBit (f s y : ℝ)
    (signal : 8/100*(151/100*56/100-13/1000) ≤ y)
    (comparison : y ≤ f + 176/10000 + 21/10000 + 254/10000)
    (slow : s ≤ 3/100000) :
    2/100 < f ∧ 9/1000 < f-s ∧ 4/10000 < f^2 := by
  have pos : 2/100 < f := by linarith
  exact ⟨pos, by linarith, by nlinarith⟩

end
end Corner386
#print axioms Corner386.hop
#print axioms Corner386.countMoment
#print axioms Corner386.driven
#print axioms Corner386.leadWeight
#print axioms Corner386.localBit
