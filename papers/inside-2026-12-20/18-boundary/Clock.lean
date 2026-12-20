import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Matrix entries are ordered 00,01,10,11 and the damping parameter is the
   survival amplitude. The entropy inequalities used as inputs below are
   discussed separately in the paper. Real.binEntropy uses natural logarithms. -/
namespace Clock
open Filter
open scoped Topology
noncomputable section

def damp {R : Type} [CommRing R] (r : R) (m : R × R × R × R) :
    R × R × R × R :=
  (m.1 + (1-r^2)*m.2.2.2, r*m.2.1, r*m.2.2.1, r^2*m.2.2.2)

theorem compose {R : Type} [CommRing R] (r s : R) (m : R × R × R × R) :
    damp r (damp s m) = damp (r*s) m := by
  simp only [damp, Prod.mk.injEq]
  exact ⟨by ring, by ring, by ring, by ring⟩

theorem trace_preserved {R : Type} [CommRing R] (r : R) (m : R × R × R × R) :
    (damp r m).1 + (damp r m).2.2.2 = m.1 + m.2.2.2 := by
  simp only [damp]
  ring

theorem weights (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    a/(a+b) + b/(a+b) = 1 := by
  have h : 0 < a+b := by linarith
  rw [← add_div, div_self (ne_of_gt h)]

theorem admissible_ratio (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (h : a ≤ b) :
    0 ≤ a/b ∧ a/b ≤ 1 := by
  exact ⟨div_nonneg ha hb.le, (div_le_one hb).mpr h⟩

theorem survival (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) :
    Real.sqrt (a/b) * Real.sqrt (b/(a+b)) = Real.sqrt (a/(a+b)) := by
  rw [← Real.sqrt_mul (div_nonneg ha hb.le)]
  congr 1
  have h : 0 < a+b := by linarith
  field_simp

theorem degrade (a b : ℝ) (ha : 0 ≤ a) (hb : 0 < b) (m : ℝ × ℝ × ℝ × ℝ) :
    damp (Real.sqrt (a/b)) (damp (Real.sqrt (b/(a+b))) m) =
      damp (Real.sqrt (a/(a+b))) m := by
  rw [compose, survival a b ha hb]

theorem conditional_order (aa ab a b : ℝ) (hdata : ab-b ≤ aa-a)
    (hweak : 0 ≤ (aa-a)+(ab-b)) :
    a ≤ aa := by
  linarith only [hdata,hweak]

theorem attained_lower_bound (s : Set ℝ) (m : ℝ)
    (hm : m ∈ s) (hl : ∀ x ∈ s, m ≤ x) : sInf s = m := by
  exact le_antisymm (csInf_le ⟨m,hl⟩ hm) (le_csInf ⟨m,hm⟩ hl)

theorem crossing_min (p t : ℝ) : min (p+t) (p-t) = p-|t| := by
  rcases le_total t 0 with h|h
  · rw [abs_of_nonpos h, min_eq_left (by linarith)]
    ring
  · rw [abs_of_nonneg h, min_eq_right (by linarith)]

theorem height_slope :
    HasDerivAt Real.binEntropy (Real.log 3) ((1:ℝ)/4) := by
  have h := Real.hasDerivAt_binEntropy (p:=(1:ℝ)/4) (by norm_num) (by norm_num)
  rw [← Real.log_div (by norm_num) (by norm_num)] at h
  norm_num at h
  exact h

theorem envelope_cusp (f : ℝ → ℝ)
    (h0 : f 0 = Real.binEntropy (1/4))
    (hp : ∀ᶠ t in 𝓝 (0:ℝ), f t ≤ Real.binEntropy (1/4+t))
    (hm : ∀ᶠ t in 𝓝 (0:ℝ), f t ≤ Real.binEntropy (1/4-t)) :
    ¬ DifferentiableAt ℝ f 0 := by
  intro hf
  have dp : HasDerivAt (fun t : ℝ => Real.binEntropy (1/4+t)) (Real.log 3) 0 := by
    have hd : HasDerivAt Real.binEntropy (Real.log 3) ((1:ℝ)/4 + 0) := by
      simpa using height_slope
    simpa only [Function.comp_def, mul_one] using
      hd.comp 0 ((hasDerivAt_id' (0:ℝ)).const_add (1/4:ℝ))
  have dm : HasDerivAt (fun t : ℝ => Real.binEntropy (1/4-t)) (-Real.log 3) 0 := by
    have hd : HasDerivAt Real.binEntropy (Real.log 3) ((1:ℝ)/4 - 0) := by
      simpa using height_slope
    simpa only [Function.comp_def, mul_neg, mul_one] using
      hd.comp 0 ((hasDerivAt_id' (0:ℝ)).const_sub (1/4:ℝ))
  have ep : IsLocalMin (fun t : ℝ => Real.binEntropy (1/4+t) - f t) 0 := by
    filter_upwards [hp] with t ht
    simpa only [add_zero,h0,sub_self] using sub_nonneg.mpr ht
  have em : IsLocalMin (fun t : ℝ => Real.binEntropy (1/4-t) - f t) 0 := by
    filter_upwards [hm] with t ht
    simpa only [sub_zero,h0,sub_self] using sub_nonneg.mpr ht
  have vp := ep.hasDerivAt_eq_zero (dp.sub hf.hasDerivAt)
  have vm := em.hasDerivAt_eq_zero (dm.sub hf.hasDerivAt)
  linarith only [vp,vm,Real.log_pos (by norm_num : (1:ℝ)<3)]

theorem entropy_cusp :
    ¬ DifferentiableAt ℝ (fun t : ℝ => Real.binEntropy (1/4-|t|)) 0 := by
  have envelope : ∀ᶠ t in 𝓝 (0:ℝ),
      Real.binEntropy (1/4-|t|) ≤ Real.binEntropy (1/4+t) ∧
      Real.binEntropy (1/4-|t|) ≤ Real.binEntropy (1/4-t) := by
    filter_upwards [Ioo_mem_nhds (by norm_num : -(1:ℝ)/4 < 0)
      (by norm_num : (0:ℝ) < 1/4)] with t ht
    rcases ht with ⟨hl,hu⟩
    have ht : |t| ≤ 1/4 := abs_le.mpr ⟨by linarith,hu.le⟩
    have hlow : (1/4:ℝ)-|t| ∈ Set.Icc 0 (2⁻¹:ℝ) :=
      ⟨by linarith,by linarith [abs_nonneg t]⟩
    constructor
    · exact Real.binEntropy_strictMonoOn.monotoneOn hlow
        ⟨by linarith,by linarith⟩ (by linarith [neg_le_abs t])
    · exact Real.binEntropy_strictMonoOn.monotoneOn hlow
        ⟨by linarith,by linarith⟩ (by linarith [le_abs_self t])
  exact envelope_cusp _ (by simp) (envelope.mono (fun _ h => h.1))
    (envelope.mono (fun _ h => h.2))

theorem bit_cusp :
    ¬ DifferentiableAt ℝ (fun t : ℝ => Real.binEntropy (1/4-|t|)/Real.log 2) 0 := by
  intro h
  have hlog : Real.log 2 ≠ 0 := (Real.log_pos (by norm_num : (1:ℝ)<2)).ne'
  have g := h.mul_const (Real.log 2)
  exact entropy_cusp (by simpa only [div_mul_cancel₀ _ hlog] using g)

end
end Clock
