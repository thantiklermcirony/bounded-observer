import Mathlib
import BoundedObserver.Law
import BoundedObserver.Verdict

/-!
# Own units

Capstone v2.1, Theorem 1: "the rapidity is unique up to a positive scale factor". This file proves
it. Two rulers for the same lawful law differ only by the choice of unit, so the ratio of two
rapidities is a property of the system and not of how it is measured.

Main results:

* `additive_strictMono_is_linear`: a function on the line that adds and increases is
  multiplication by a positive constant.
* `Chart.unique_up_to_scale`: any ruler for a law that has a chart is a positive multiple of the
  chart.
* `Chart.ratio_invariant`: the ratio of two rapidities is the same in every ruler.

This is what "measured in the system's own units" means in this programme. Which unit a given
system supplies is a measurement, not a theorem.
-/

namespace BoundedObserver

/-- A function on the line that adds and increases is multiplication by a positive constant. -/
theorem additive_strictMono_is_linear {F : ℝ → ℝ} (hadd : ∀ s t : ℝ, F (s + t) = F s + F t)
    (hmono : ∀ s t : ℝ, s < t → F s < F t) : 0 < F 1 ∧ ∀ t : ℝ, F t = F 1 * t := by
  have h0 : F 0 = 0 := by
    have h := hadd 0 0
    rw [add_zero] at h
    linarith
  have hpos : 0 < F 1 := by
    have h := hmono 0 1 one_pos
    rw [h0] at h
    exact h
  have hrat : ∀ q : ℚ, F (q : ℝ) = F 1 * (q : ℝ) := by
    intro q
    have h := map_ratCast_smul (AddMonoidHom.mk' F hadd) ℝ ℝ q (1 : ℝ)
    simp only [smul_eq_mul, mul_one] at h
    have h' : F (q : ℝ) = (q : ℝ) * F 1 := h
    rw [h']
    ring
  refine ⟨hpos, fun t => ?_⟩
  rcases lt_trichotomy (F t) (F 1 * t) with hlt | heq | hgt
  · exfalso
    have h1 : F t / F 1 < t := by
      rw [div_lt_iff₀ hpos]
      linarith
    obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn h1
    have hm := hmono (q : ℝ) t hq2
    rw [hrat q] at hm
    have h2 := (div_lt_iff₀ hpos).mp hq1
    linarith
  · exact heq
  · exfalso
    have h1 : t < F t / F 1 := by
      rw [lt_div_iff₀ hpos]
      linarith
    obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn h1
    have hm := hmono t (q : ℝ) hq1
    rw [hrat q] at hm
    have h2 := (lt_div_iff₀ hpos).mp hq2
    linarith

/-- The rapidity is unique up to a positive scale factor: any ruler for a law that has a chart is
a positive multiple of the chart. -/
theorem Chart.unique_up_to_scale {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ φ : ℝ → ℝ} (h : Chart I op ψ)
    (hφ : Ruler I op φ) : ∃ c : ℝ, 0 < c ∧ ∀ a ∈ I, φ a = c * ψ a := by
  choose σ hσI hσψ using h.onto
  have hσ : ∀ a ∈ I, σ (ψ a) = a := fun a ha => h.injOn (hσI (ψ a)) ha (hσψ (ψ a))
  have hadd : ∀ s t : ℝ, φ (σ (s + t)) = φ (σ s) + φ (σ t) := by
    intro s t
    have e : σ (s + t) = op (σ s) (σ t) := by
      apply h.injOn (hσI (s + t)) (h.closed _ (hσI s) _ (hσI t))
      rw [hσψ (s + t), h.additive _ (hσI s) _ (hσI t), hσψ s, hσψ t]
    rw [e, hφ.additive _ (hσI s) _ (hσI t)]
  have hmono : ∀ s t : ℝ, s < t → φ (σ s) < φ (σ t) := by
    intro s t hst
    apply hφ.strictMono _ (hσI s) _ (hσI t)
    by_contra hcon
    have hle : σ t ≤ σ s := not_lt.mp hcon
    rcases eq_or_lt_of_le hle with heq | hlt
    · have hs := hσψ s
      rw [← heq, hσψ t] at hs
      linarith
    · have hlt' := h.strictMono _ (hσI t) _ (hσI s) hlt
      rw [hσψ t, hσψ s] at hlt'
      linarith
  have hlin := additive_strictMono_is_linear (F := fun θ => φ (σ θ)) hadd hmono
  have hpos : 0 < φ (σ 1) := hlin.1
  refine ⟨φ (σ 1), hpos, fun a ha => ?_⟩
  have key : φ (σ (ψ a)) = φ (σ 1) * ψ a := hlin.2 (ψ a)
  rw [hσ a ha] at key
  exact key

/-- The ratio of two rapidities is the same in every ruler. -/
theorem Chart.ratio_invariant {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ φ : ℝ → ℝ} (h : Chart I op ψ)
    (hφ : Ruler I op φ) {a b : ℝ} (ha : a ∈ I) (hb : b ∈ I) : φ a / φ b = ψ a / ψ b := by
  obtain ⟨c, hc, hlin⟩ := h.unique_up_to_scale hφ
  rw [hlin a ha, hlin b hb, mul_div_mul_left _ _ hc.ne']

end BoundedObserver
