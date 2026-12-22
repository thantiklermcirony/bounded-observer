import Mathlib.Analysis.Normed.Module.FiniteDimension

/-!
A finite observation map and three point evaluations. Evaluation need not be
continuous. A sequence of spikes with vanishing response is an input to the
argument. Positivity and the integral bounds for a specific survey are separate.
-/

namespace Trace

open Filter Topology

variable {X Y : Type*} [AddCommGroup X] [Module ℝ X]
  [NormedAddCommGroup Y] [NormedSpace ℝ Y] [FiniteDimensional ℝ Y]
  (T : X →ₗ[ℝ] Y)

/-- Three linear constraints can fix the two outer values and the centre. -/
def fixed (L E R : X →ₗ[ℝ] ℝ) : Submodule ℝ X := L.ker ⊓ E.ker ⊓ R.ker

theorem fixed_iff (L E R : X →ₗ[ℝ] ℝ) (g : X) :
    g ∈ fixed L E R ↔ L g = 0 ∧ E g = 0 ∧ R g = 0 := by
  simp only [fixed, Submodule.mem_inf, LinearMap.mem_ker, and_assoc]

/-- Approximate compensation implies exact compensation in a finite target. -/
theorem compensate (W : Submodule ℝ X) (f : X)
    (h : T f ∈ closure (W.map T : Set Y)) : ∃ g ∈ W, T g = T f := by
  rw [(W.map T).isClosed_of_finiteDimensional.closure_eq] at h
  exact Submodule.mem_map.mp h

omit [FiniteDimensional ℝ Y] in
/-- Subtract spikes from a fixed profile with their prescribed trace. -/
theorem spike_limit (W : Submodule ℝ X) (f : X) (s : ℕ → X)
    (hw : ∀ n, f - s n ∈ W) (hs : Tendsto (fun n => T (s n)) atTop (𝓝 0)) :
    T f ∈ closure (W.map T : Set Y) := by
  have h : Tendsto (fun n => T f - T (s n)) atTop (𝓝 (T f)) := by
    simpa only [sub_zero] using (tendsto_const_nhds (x := T f)).sub hs
  exact mem_closure_of_tendsto h (Eventually.of_forall fun n =>
    Submodule.mem_map.mpr ⟨_, hw n, map_sub T f (s n)⟩)

theorem spike_compensation (L E R : X →ₗ[ℝ] ℝ) (f : X) (s : ℕ → X)
    (hf : L f = 0 ∧ E f = 1 ∧ R f = 0)
    (he : ∀ n, L (s n) = 0 ∧ E (s n) = 1 ∧ R (s n) = 0)
    (hs : Tendsto (fun n => T (s n)) atTop (𝓝 0)) :
    ∃ g ∈ fixed L E R, T g = T f := by
  apply compensate T
  refine spike_limit T _ f s (fun n => ?_) hs
  rw [fixed_iff]
  simp [map_sub, hf, he n]

omit [FiniteDimensional ℝ Y] in
theorem invisible_shift (L E R : X →ₗ[ℝ] ℝ) (f g P : X) (c : ℝ)
    (hf : L f = 0 ∧ E f = 1 ∧ R f = 0)
    (hg : g ∈ fixed L E R) (ht : T g = T f) :
    let Q := P + c • (f - g)
    T Q = T P ∧ L Q = L P ∧ E Q = E P + c ∧ R Q = R P := by
  rw [fixed_iff] at hg
  simp [map_add, map_smul, map_sub, hf, hg, ht]

/-- A single invisible direction moves the centre for all base spectra
and all real increments while preserving every measured component. -/
theorem unidentifiable (L E R : X →ₗ[ℝ] ℝ) (s : ℕ → X)
    (he : ∀ n, L (s n) = 0 ∧ E (s n) = 1 ∧ R (s n) = 0)
    (hs : Tendsto (fun n => T (s n)) atTop (𝓝 0)) :
    ∃ d : X, ∀ (P : X) (c : ℝ),
      let Q := P + c • d
      T Q = T P ∧ L Q = L P ∧ E Q = E P + c ∧ R Q = R P := by
  obtain ⟨g, hg, ht⟩ := spike_compensation T L E R (s 0) s (he 0) he hs
  exact ⟨s 0 - g, fun P c => invisible_shift T L E R _ _ P c (he 0) hg ht⟩

variable [TopologicalSpace X] [IsTopologicalAddGroup X] [ContinuousSMul ℝ X]

/-- A right inverse on the achievable response space is continuous because
that space is finite-dimensional. Use the desired topology on X. -/
theorem lift_small (W : Submodule ℝ X) (y : ℕ → Y) (hy : ∀ n, y n ∈ W.map T)
    (h0 : Tendsto y atTop (𝓝 0)) :
    ∃ g : ℕ → X, (∀ n, g n ∈ W ∧ T (g n) = y n) ∧ Tendsto g atTop (𝓝 0) := by
  let F := T.domRestrict W
  have hF : Function.Surjective F.rangeRestrict := by
    rintro ⟨z, w, rfl⟩
    exact ⟨w, rfl⟩
  obtain ⟨G, hG⟩ := F.rangeRestrict.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr hF)
  let v : ℕ → F.range := fun n => ⟨y n, by
    unfold F
    rw [LinearMap.range_domRestrict]
    exact hy n⟩
  have hv : Tendsto v atTop (𝓝 0) := tendsto_subtype_rng.mpr h0
  let J : F.range →ₗ[ℝ] X := W.subtype.comp G
  refine ⟨fun n => J (v n), fun n => ⟨(G (v n)).property, ?_⟩, ?_⟩
  · exact congrArg Subtype.val (LinearMap.congr_fun hG (v n))
  · simpa only [Function.comp_def, map_zero] using
      ((J.continuous_of_finiteDimensional.tendsto 0).comp hv)

/-- The compensators of narrowing spikes can themselves tend to zero. -/
theorem small_compensation (L E R : X →ₗ[ℝ] ℝ) (s : ℕ → X)
    (he : ∀ n, L (s n) = 0 ∧ E (s n) = 1 ∧ R (s n) = 0)
    (hs : Tendsto (fun n => T (s n)) atTop (𝓝 0)) :
    ∃ g : ℕ → X, (∀ n, g n ∈ fixed L E R ∧ T (g n) = T (s n)) ∧
      Tendsto g atTop (𝓝 0) :=
  lift_small T _ _ (fun n => Submodule.mem_map.mpr
    (spike_compensation T L E R _ _ (he n) he hs)) hs

end Trace

#print axioms Trace.fixed_iff
#print axioms Trace.compensate
#print axioms Trace.spike_limit
#print axioms Trace.spike_compensation
#print axioms Trace.invisible_shift
#print axioms Trace.unidentifiable
#print axioms Trace.lift_small
#print axioms Trace.small_compensation
