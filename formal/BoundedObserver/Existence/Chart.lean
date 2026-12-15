import Mathlib
import BoundedObserver.Law
import BoundedObserver.Verdict
import BoundedObserver.Units
import BoundedObserver.Existence.Basic
import BoundedObserver.Existence.Group

/-!
# Existence of the rapidity, part 3: the chart

`Group.lean` shows that the states of a law meeting C1 to C4 form an Archimedean ordered
commutative group. Mathlib embeds every such group into the real line, additively and
increasingly (`Archimedean.exists_orderAddMonoidHom_real_injective`, Hölder's theorem). This
file shows that the embedding covers the whole line, and assembles the result.

Main results:

* `Conditions.lawful`: **capstone Theorem 1, existence.** A law that meets C1 to C4 with its
  neutral state inside the set of states has a rapidity chart, and the neutral state has
  rapidity zero.
* `Conditions.isLawful`: the same conclusion as the verdict `Lawful`.
* `Conditions.comm`: such a law is commutative.
* `Conditions.no_greatest`, `Conditions.no_least`: neither end of the set of states is a state.
* `Conditions.unique_up_to_scale`: any two rulers for such a law differ by a positive factor.

With `Law.lean`, `Units.lean` and `History.lean` this makes capstone Theorem 1 machine-checked in
full for the group case: existence, uniqueness up to unit, ends at infinity, commutativity, and
the present as the sum of the past. What stays outside Lean is whether a given physical quantity
meets C1 to C4. That is a measurement.
-/

noncomputable section

namespace BoundedObserver

variable {I : Set ℝ} {op : ℝ → ℝ → ℝ} {e : ℝ}

namespace Pt

variable {h : Conditions I op e}

/-- An injective increasing additive map is strictly increasing. -/
theorem emb_lt {f : Pt h →+o ℝ} (hf : Function.Injective f) {a b : Pt h} (hab : a < b) :
    f a < f b :=
  lt_of_le_of_ne (OrderHomClass.mono f (le_of_lt hab)) (fun heq => (ne_of_lt hab) (hf heq))

theorem lt_of_emb_lt {f : Pt h →+o ℝ} {a b : Pt h} (hab : f a < f b) : a < b := by
  by_contra hcon
  exact absurd (OrderHomClass.mono f (not_lt.mp hcon)) (not_le.mpr hab)

/-- The embedding takes arbitrarily small positive values. -/
theorem exists_small {f : Pt h →+o ℝ} {δ : ℝ} (hδ : 0 < δ) : ∃ d : Pt h, 0 < d ∧ f d < δ := by
  obtain ⟨a, ha⟩ := exists_pos (h := h)
  have key : ∀ n : ℕ, ∃ d : Pt h, 0 < d ∧ f d * 2 ^ n ≤ f a := by
    intro n
    induction n with
    | zero => exact ⟨a, ha, le_of_eq (by rw [pow_zero, mul_one])⟩
    | succ k ih =>
      obtain ⟨d, hd, hk⟩ := ih
      obtain ⟨d', hd', hdd⟩ := exists_half hd
      refine ⟨d', hd', ?_⟩
      have h1 : f d' + f d' ≤ f d := by
        rw [← map_add]
        exact OrderHomClass.mono f hdd
      have h2 : (0 : ℝ) ≤ 2 ^ k := by positivity
      calc f d' * 2 ^ (k + 1) = (f d' + f d') * 2 ^ k := by ring
        _ ≤ f d * 2 ^ k := mul_le_mul_of_nonneg_right h1 h2
        _ ≤ f a := hk
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (f a / δ) (one_lt_two : (1 : ℝ) < 2)
  obtain ⟨d, hd, hdn⟩ := key n
  refine ⟨d, hd, ?_⟩
  have hpow : (0 : ℝ) < 2 ^ n := by positivity
  have h3 : f a < δ * 2 ^ n := by
    rw [div_lt_iff₀ hδ] at hn
    linarith
  exact lt_of_mul_lt_mul_right (lt_of_le_of_lt hdn h3) hpow.le

/-- The states at or below `a` whose image is at most `t`, as real numbers. -/
def lowerSet (f : Pt h →+o ℝ) (a : Pt h) (t : ℝ) : Set ℝ :=
  {v | ∃ x : Pt h, x ≤ a ∧ f x ≤ t ∧ x.val = v}

/-- Every value between 0 and the image of a state is the image of a state. -/
theorem exists_emb_eq {f : Pt h →+o ℝ} (hf : Function.Injective f) {a : Pt h} {t : ℝ}
    (ht0 : 0 ≤ t) (hta : t ≤ f a) : ∃ x : Pt h, f x = t := by
  have h0a : (0 : Pt h) ≤ a := by
    by_contra hcon
    have k := emb_lt hf (not_le.mp hcon)
    rw [map_zero] at k
    linarith
  have hmem0 : (0 : Pt h).val ∈ lowerSet f a t := by
    refine ⟨0, h0a, ?_, rfl⟩
    rw [map_zero]
    exact ht0
  have hne : (lowerSet f a t).Nonempty := ⟨_, hmem0⟩
  have hbdd : BddAbove (lowerSet f a t) :=
    ⟨a.val, by rintro _ ⟨x, hxa, -, rfl⟩; exact le_iff.mp hxa⟩
  have hs0 : (0 : Pt h).val ≤ sSup (lowerSet f a t) := le_csSup hbdd hmem0
  have hsa : sSup (lowerSet f a t) ≤ a.val :=
    csSup_le hne (by rintro _ ⟨x, hxa, -, rfl⟩; exact le_iff.mp hxa)
  have hsI : sSup (lowerSet f a t) ∈ I := Icc_subset 0 a ⟨hs0, hsa⟩
  obtain ⟨s, hs⟩ : ∃ s : Pt h, s.val = sSup (lowerSet f a t) := ⟨⟨_, hsI⟩, rfl⟩
  refine ⟨s, ?_⟩
  rcases lt_trichotomy (f s) t with hlt | heq | hgt
  · exfalso
    obtain ⟨d, hd, hdδ⟩ := exists_small (f := f) (sub_pos.mpr hlt)
    have hfx : f (s + d) < t := by
      rw [map_add]
      linarith
    have hxa : s + d ≤ a := by
      by_contra hcon
      have k := emb_lt hf (not_le.mp hcon)
      linarith
    have hmem : (s + d).val ∈ lowerSet f a t := ⟨s + d, hxa, le_of_lt hfx, rfl⟩
    have hle : (s + d).val ≤ s.val := by
      rw [hs]
      exact le_csSup hbdd hmem
    exact absurd (le_iff.mpr hle) (not_le.mpr (lt_add_of_pos s hd))
  · exact heq
  · exfalso
    obtain ⟨d, hd, hdδ⟩ := exists_small (f := f) (sub_pos.mpr hgt)
    have hfy : t < f (s + -d) := by
      rw [map_add, map_neg]
      linarith
    have hub : sSup (lowerSet f a t) ≤ (s + -d).val := by
      apply csSup_le hne
      rintro _ ⟨x, -, hxt, rfl⟩
      exact le_iff.mp (le_of_lt (lt_of_emb_lt (lt_of_le_of_lt hxt hfy)))
    have hlt' : s + -d < s := add_lt_of_neg s (neg_neg_of_pos hd)
    rw [← hs] at hub
    exact absurd (le_iff.mpr hub) (not_le.mpr hlt')

/-- The embedding covers the whole line. -/
theorem emb_surjective {f : Pt h →+o ℝ} (hf : Function.Injective f) (θ : ℝ) :
    ∃ x : Pt h, f x = θ := by
  obtain ⟨a, ha⟩ := exists_pos (h := h)
  have hfa : 0 < f a := by
    have k := emb_lt hf ha
    rw [map_zero] at k
    exact k
  have key : θ ∈ {r : ℝ | ∃ x : Pt h, f x = r} := by
    refine additive_interval_is_everything hfa ?_ ?_ θ
    · intro t ht1 ht2
      rcases le_or_gt 0 t with hpos | hneg
      · exact exists_emb_eq hf hpos (le_of_lt ht2)
      · obtain ⟨x, hx⟩ := exists_emb_eq hf (a := a) (t := -t) (by linarith) (by linarith)
        exact ⟨-x, by rw [map_neg, hx, neg_neg]⟩
    · rintro x ⟨u, rfl⟩ y ⟨v, rfl⟩
      exact ⟨u + v, map_add f u v⟩
  exact key

/-- The rapidity built from an embedding of the states into the line. Outside the set of states
its value is set to zero and is never used. -/
def chartOf (f : Pt h →+o ℝ) (x : ℝ) : ℝ := by
  classical
  exact if hx : x ∈ I then f ⟨x, hx⟩ else 0

theorem chartOf_val (f : Pt h →+o ℝ) (x : Pt h) : chartOf f x.val = f x := by
  unfold chartOf
  rw [dite_eq_left x.mem]

end Pt

/-- **Capstone Theorem 1, existence.** A law that meets conditions C1 to C4, with its neutral
state inside the set of states, has a rapidity chart: an increasing coordinate that turns the law
into addition and covers the whole line. The neutral state has rapidity zero. -/
theorem Conditions.lawful (h : Conditions I op e) : ∃ ψ : ℝ → ℝ, Chart I op ψ ∧ ψ e = 0 := by
  obtain ⟨f, hf⟩ := Archimedean.exists_orderAddMonoidHom_real_injective (Pt h)
  have hval : ∀ (a : ℝ) (ha : a ∈ I), Pt.chartOf f a = f ⟨a, ha⟩ :=
    fun a ha => Pt.chartOf_val f ⟨a, ha⟩
  refine ⟨Pt.chartOf f, ⟨h.closed, ?_, ?_, ?_⟩, ?_⟩
  · intro a ha b hb
    rw [hval a ha, hval b hb, hval (op a b) (h.closed a ha b hb)]
    exact map_add f ⟨a, ha⟩ ⟨b, hb⟩
  · intro a ha b hb hab
    rw [hval a ha, hval b hb]
    exact Pt.emb_lt hf (Pt.lt_iff.mpr hab)
  · intro θ
    obtain ⟨x, hx⟩ := Pt.emb_surjective hf θ
    exact ⟨x.val, x.mem, by rw [Pt.chartOf_val, hx]⟩
  · rw [hval e h.mem_e]
    exact map_zero f

/-- A law that meets C1 to C4 is lawful. -/
theorem Conditions.isLawful (h : Conditions I op e) : Lawful I op := by
  obtain ⟨ψ, hψ, -⟩ := h.lawful
  exact ⟨ψ, hψ⟩

/-- A law that meets C1 to C4 is commutative, although commutativity is not one of the
conditions. A single scalar law cannot record the order of its inputs. -/
theorem Conditions.comm (h : Conditions I op e) {a b : ℝ} (ha : a ∈ I) (hb : b ∈ I) :
    op a b = op b a := by
  obtain ⟨ψ, hψ, -⟩ := h.lawful
  exact hψ.comm ha hb

/-- The upper end of the set of states is not a state: above every state there is another. -/
theorem Conditions.no_greatest (h : Conditions I op e) {a : ℝ} (ha : a ∈ I) :
    ∃ b ∈ I, a < b := by
  obtain ⟨ψ, hψ, -⟩ := h.lawful
  exact hψ.exists_gt ha

/-- The lower end of the set of states is not a state either. -/
theorem Conditions.no_least (h : Conditions I op e) {a : ℝ} (ha : a ∈ I) : ∃ b ∈ I, b < a := by
  obtain ⟨ψ, hψ, -⟩ := h.lawful
  exact hψ.exists_lt ha

/-- Any two rulers for a law that meets C1 to C4 differ by a positive factor: the law fixes its
own coordinate up to the choice of unit. -/
theorem Conditions.unique_up_to_scale (h : Conditions I op e) {φ₁ φ₂ : ℝ → ℝ}
    (h₁ : Ruler I op φ₁) (h₂ : Ruler I op φ₂) :
    ∃ c : ℝ, 0 < c ∧ ∀ a ∈ I, φ₂ a = c * φ₁ a := by
  obtain ⟨ψ, hψ, -⟩ := h.lawful
  obtain ⟨c₁, hc₁, hl₁⟩ := hψ.unique_up_to_scale h₁
  obtain ⟨c₂, hc₂, hl₂⟩ := hψ.unique_up_to_scale h₂
  refine ⟨c₂ / c₁, div_pos hc₂ hc₁, fun a ha => ?_⟩
  rw [hl₂ a ha, hl₁ a ha, ← mul_assoc, div_mul_cancel₀ c₂ hc₁.ne']

end BoundedObserver
