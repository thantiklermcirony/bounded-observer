import Mathlib.Analysis.Analytic.IsolatedZeros

open Set Filter Topology

namespace Buried
variable {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {U : Set V} {g : V → ℝ}

-- A fixed squared mass slice has analytic total and background readings.
-- On the two strict sides of the onset they agree and differ, respectively.
def Slice (g : V → ℝ) (U : Set V) (s : ℝ) : Prop :=
  ∃ f a : V → ℝ, AnalyticOnNhd ℝ f U ∧ AnalyticOnNhd ℝ a U ∧
    (∀ p ∈ U, s < g p → f p = a p) ∧
    (∀ p ∈ U, g p < s → f p ≠ a p)

theorem noSplit (ho : IsOpen U) (hc : IsPreconnected U)
    (hg : ContinuousOn g U) {s : ℝ} (hit : Slice g U s)
    {p q : V} (hp : p ∈ U) (hq : q ∈ U) (lo : g p < s) (hi : s < g q) :
    False := by
  obtain ⟨f,a,hf,ha,before,after⟩ := hit
  have close : ∀ᶠ x in 𝓝 q, s < g x :=
    continuousAt_const.eventually_lt (hg.continuousAt (ho.mem_nhds hq)) hi
  have e : f =ᶠ[𝓝 q] a := by
    filter_upwards [close,ho.eventually_mem hq] with x hx hU
    exact before x hU hx
  exact after p hp lo (hf.eqOn_of_preconnected_of_eventuallyEq ha hc hq e hp)

theorem flat (ho : IsOpen U) (hc : IsPreconnected U) (hg : ContinuousOn g U)
    {I S : Set ℝ} (band : OrdConnected I) (inside : MapsTo g U I) (dense : Dense S)
    (data : ∀ s ∈ S, s ∈ I → Slice g U s)
    {p q : V} (hp : p ∈ U) (hq : q ∈ U) : g p = g q := by
  have le {u v : V} (hu : u ∈ U) (hv : v ∈ U) : g v ≤ g u := by
    by_contra! lt
    obtain ⟨s,hs,ls,us⟩ := dense.exists_between lt
    have hi : s ∈ I := band.out (inside hu) (inside hv) ⟨ls.le,us.le⟩
    exact noSplit ho hc hg (data s hs hi) hu hv ls us
  exact le_antisymm (le hq hp) (le hp hq)

theorem massSquared (ho : IsOpen U) (hc : IsPreconnected U)
    {B K : V → ℝ} (defect : ∀ p ∈ U, g p = (B p)^2 - K p)
    (hg : ContinuousOn g U) {I S : Set ℝ} (band : OrdConnected I)
    (inside : MapsTo g U I) (dense : Dense S)
    (data : ∀ s ∈ S, s ∈ I → Slice g U s)
    {q : V} (hq : q ∈ U) (timelike : 0 < g q) :
    ∃ m : ℝ, 0 < m ∧ ∀ p ∈ U, (B p)^2 = m + K p := by
  refine ⟨g q,timelike,?_⟩
  intro p hp
  have eq := flat ho hc hg band inside dense data hp hq
  rw [defect p hp] at eq
  exact sub_eq_iff_eq_add.mp eq

end Buried

#print axioms Buried.noSplit
#print axioms Buried.flat
#print axioms Buried.massSquared
