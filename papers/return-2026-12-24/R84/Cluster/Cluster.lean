import Bridge
import Probe
namespace Cluster
noncomputable section

/- If a phase, in units of pi, has no modular defect on a continuum of
   nonnegative level increments, its continuous lift has no defect. -/
theorem no_wrap (f : ℝ → ℝ) (hc : Continuous f) (e0 : f 0 = 0)
    (skip : ∀ a b, 0 ≤ a → 0 ≤ b → |f (a+b)-f a-f b| ≠ 1)
    (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (levels : |f (a+b)-f a-f b| = 0 ∨ 2 ≤ |f (a+b)-f a-f b|) :
    f (a+b) = f a + f b := by
  rcases levels with he|he
  · have eq := abs_eq_zero.mp he
    linarith
  let g := fun t : ℝ => |f (t+b)-f t-f b|
  have cg : Continuous g :=
    ((hc.comp (continuous_id.add continuous_const) |>.sub hc).sub continuous_const).abs
  have e : g 0 = 0 := by simp [g,e0]
  obtain ⟨t,ht,hg⟩ := intermediate_value_Icc ha cg.continuousOn
    (show (1:ℝ) ∈ Set.Icc (g 0) (g a) from ⟨by linarith,by change 1 ≤ |f (a+b)-f a-f b|; linarith⟩)
  exact False.elim (skip t b ht.1 hb hg)

theorem phase_linear (f : ℝ → ℝ) (hc : Continuous f) (ho : ∀ t, f (-t) = -f t)
    (levels : ∀ a b, 0 ≤ a → 0 ≤ b →
      |f (a+b)-f a-f b| = 0 ∨ 2 ≤ |f (a+b)-f a-f b|) :
    ∀ t, f t = t*f 1 := by
  have e0 : f 0 = 0 := by
    have h := ho 0
    rw [neg_zero] at h
    linarith
  have skip : ∀ a b, 0 ≤ a → 0 ≤ b → |f (a+b)-f a-f b| ≠ 1 := by
    intro a b ha hb
    rcases levels a b ha hb with h|h <;> linarith
  apply (Bridge.classification hc ho).mp
  intro a b ha hb
  have eq := no_wrap f hc e0 skip a b ha hb (levels a b ha hb)
  apply sub_eq_zero.mp
  rw [Bridge.contrast,eq]
  ring

theorem local_approximation (p q u e : ℝ) (hp : |p-u| ≤ e)
    (hq : |q-u| ≤ e) (gap : 69/1000 < p-q) : 69/2000 < e := by
  linarith [(abs_le.mp hp).2,(abs_le.mp hq).1]

theorem direct_separation (a r a₀ r₀ u : ℝ)
    (h1 : a₀ ≤ 73038547/100000000) (h2 : 87712762/100000000 ≤ r₀)
    (h3 : a-a₀ ≤ 2*u) (h4 : r₀-r ≤ 2*u) (hu : u ≤ 2/1024) :
    138/1000 < r-a := by
  have e := Probe.finite_separation a (r/2) a₀ (r₀/2) u h1 (by linarith)
    h3 (by linarith) hu
  unfold Probe.contrast at e
  linarith

theorem randomized_product (r a : ℝ) : (r+a)/2-a=(r-a)/2 := by ring

end
end Cluster

#print axioms Cluster.no_wrap
#print axioms Cluster.phase_linear
#print axioms Cluster.local_approximation
#print axioms Cluster.direct_separation
#print axioms Cluster.randomized_product
