import Mathlib

/-!
The order argument used to compare two expanding solutions. These functions
are globally continuous extensions of the histories on the interval of interest.
-/
namespace TwoClocks
noncomputable section
open Set

/-- A single expanding trace cannot force this constancy.
Two ordered, continuous traces returning the same values can. -/
theorem ordered_histories (S : ℝ) (a b G : ℝ → ℝ)
    (ha : a 0 = 1) (hb : b 0 = 1)
    (cb : Continuous b) (cG : Continuous G)
    (ho : ∀ t ∈ Ioc 0 S, 1 ≤ a t ∧ a t < b t)
    (he : ∀ t ∈ Icc 0 S, G (a t) = G (b t)) :
    ∀ t ∈ Icc 0 S, G (b t) = G (a 0) := by
  intro t ht
  let A := Icc 0 S ∩ {s | G (b s) = G (b t)}
  have hc : IsCompact A :=
    isCompact_Icc.inter_right (isClosed_eq (cG.comp cb) continuous_const)
  have hn : A.Nonempty := ⟨t, ht, rfl⟩
  obtain ⟨u, hu, hmin⟩ := hc.exists_isMinOn hn continuousOn_id
  have heq : G (b u) = G (b t) := hu.2
  rcases eq_or_lt_of_le hu.1.1 with h | h
  · rw [← heq, ← h, hb,ha]
  obtain ⟨hl, hr⟩ := ho u ⟨h, hu.1.2⟩
  have hmem : a u ∈ Icc (b 0) (b u) := ⟨by rwa [hb], hr.le⟩
  obtain ⟨v, hv, hvu⟩ := intermediate_value_Icc h.le cb.continuousOn hmem
  have hvA : v ∈ A := by
    refine ⟨⟨hv.1,hv.2.trans hu.1.2⟩, ?_⟩
    show G (b v) = G (b t)
    rw [hvu, he u hu.1, heq]
  have hvu' : v = u := le_antisymm hv.2 (hmin hvA)
  subst v
  exact (hr.ne hvu.symm).elim

theorem force_rate (b r : ℝ) (hb : 0 < b) (h : b*r=1) :
    r = 1/b ∧ r^3=(1/b)^3 := by
  have t : r=1/b := (eq_div_iff hb.ne').mpr (by rwa [mul_comm])
  exact ⟨t, by rw [t]⟩

theorem slope (K w Q' b f : ℝ) (hw : 0 < w)
    (hf : b*f=1) (h : Q'*(b*f/w) = -K) :
    Q' = -K*w := by
  rw [hf, ← div_eq_mul_one_div] at h
  exact (div_eq_iff hw.ne').mp h

/-- Upper bound for the growth of the inverse-scale difference. -/
theorem rate_gap (x y w d : ℝ) (hw : 0 < w) (hd : 0 ≤ d)
    (hx : 1 ≤ x) (hy : 1 ≤ y) (he : y^2-x^2 ≤ d) :
    (y-x)/w ≤ d/(2*w) := by
  rw [div_mul_eq_div_div]
  apply div_le_div_of_nonneg_right _ hw.le
  rcases le_total y x with h|h
  · linarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr h)
        (show 0 ≤ x+y-2 by linarith)]

theorem load_order (a b x y : ℝ)
    (h₀ : 0 ≤ a) (h : a < b) (h₁ : b ≤ 1)
    (hy : 7/10 ≤ y) (hx : x-y ≤ (b-a)/10) :
    0 < b*y-a*x := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h.le)
      (sub_nonneg.mpr hy), mul_nonneg (sub_nonneg.mpr h.le)
      (sub_nonneg.mpr h₁),mul_nonneg h₀ (sub_nonneg.mpr hx),sq_nonneg (b-a)]

#print axioms ordered_histories
#print axioms force_rate
#print axioms slope
#print axioms rate_gap
#print axioms load_order
end
end TwoClocks
