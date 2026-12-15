import Mathlib
import BoundedObserver.Law

/-!
# The test a proposed law must pass

Someone proposes a rule `op` for how two changes combine on a set of states `I`. This file fixes
what the machine can answer about it. There are three verdicts.

* **Lawful.** The rule has a rapidity chart (`Lawful`, from `Chart` in `Law.lean`). It is the
  regular bounded law of capstone Theorem 1 in some coordinate, and everything proved from a chart
  holds for it. A change of coordinates never changes this verdict (`Chart.transport`).
* **Ruler only.** The rule is addition in some increasing coordinate (`HasRuler`), but the
  coordinate does not cover the whole line: there is no neutral state, or an end is attained.
  Order and grouping still cannot matter, and no distinction is erased.
* **No ruler.** The rule fails one of the consequences that every ruler forces. Exhibiting one
  failure is a proof that no additive coordinate exists, however it is sought.

The second half of the file is the list of failure certificates. Each takes a concrete witness
and returns the verdict, so a proposed extension is settled by one of: a chart, a ruler with a
certificate against a chart, or a certificate against a ruler. A proposal with none of these is
recorded as open.

Nothing here says which verdict a physical or biological system receives. That is a measurement.
-/

namespace BoundedObserver

/-- A ruler for `op` on `I`: an increasing coordinate in which `op` is addition. Unlike a `Chart`,
a ruler is not required to cover the whole line. -/
structure Ruler (I : Set ℝ) (op : ℝ → ℝ → ℝ) (ψ : ℝ → ℝ) : Prop where
  closed : ∀ a ∈ I, ∀ b ∈ I, op a b ∈ I
  additive : ∀ a ∈ I, ∀ b ∈ I, ψ (op a b) = ψ a + ψ b
  strictMono : ∀ a ∈ I, ∀ b ∈ I, a < b → ψ a < ψ b

/-- A chart is a ruler. -/
theorem Chart.ruler {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) :
    Ruler I op ψ :=
  ⟨h.closed, h.additive, h.strictMono⟩

theorem Ruler.injOn {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Ruler I op ψ) {a b : ℝ}
    (ha : a ∈ I) (hb : b ∈ I) (hab : ψ a = ψ b) : a = b := by
  rcases lt_trichotomy a b with hlt | heq | hgt
  · exact absurd hab (ne_of_lt (h.strictMono a ha b hb hlt))
  · exact heq
  · exact absurd hab.symm (ne_of_lt (h.strictMono b hb a ha hgt))

/-- With a ruler, the order of two changes cannot matter. -/
theorem Ruler.comm {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Ruler I op ψ) {a b : ℝ}
    (ha : a ∈ I) (hb : b ∈ I) : op a b = op b a := by
  apply h.injOn (h.closed a ha b hb) (h.closed b hb a ha)
  rw [h.additive a ha b hb, h.additive b hb a ha]
  ring

/-- With a ruler, the grouping of three changes cannot matter. -/
theorem Ruler.assoc {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Ruler I op ψ) {a b c : ℝ}
    (ha : a ∈ I) (hb : b ∈ I) (hc : c ∈ I) : op (op a b) c = op a (op b c) := by
  apply h.injOn (h.closed _ (h.closed a ha b hb) c hc) (h.closed a ha _ (h.closed b hb c hc))
  rw [h.additive _ (h.closed a ha b hb) c hc, h.additive a ha b hb,
    h.additive a ha _ (h.closed b hb c hc), h.additive b hb c hc]
  ring

/-- With a ruler, no distinction is erased: the same change applied to two different states gives
two different states. -/
theorem Ruler.cancel_left {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Ruler I op ψ)
    {a b c : ℝ} (ha : a ∈ I) (hb : b ∈ I) (hc : c ∈ I) (hbc : op a b = op a c) : b = c := by
  apply h.injOn hb hc
  have e1 := h.additive a ha b hb
  have e2 := h.additive a ha c hc
  rw [hbc] at e1
  linarith

/-- `op` is addition in some increasing coordinate on `I`. -/
def HasRuler (I : Set ℝ) (op : ℝ → ℝ → ℝ) : Prop := ∃ ψ : ℝ → ℝ, Ruler I op ψ

/-- `op` is a regular bounded law on `I`: it has a rapidity chart. -/
def Lawful (I : Set ℝ) (op : ℝ → ℝ → ℝ) : Prop := ∃ ψ : ℝ → ℝ, Chart I op ψ

theorem Chart.lawful {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) :
    Lawful I op :=
  ⟨ψ, h⟩

theorem Ruler.hasRuler {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Ruler I op ψ) :
    HasRuler I op :=
  ⟨ψ, h⟩

theorem Lawful.hasRuler {I : Set ℝ} {op : ℝ → ℝ → ℝ} (h : Lawful I op) : HasRuler I op := by
  obtain ⟨ψ, hψ⟩ := h
  exact ⟨ψ, hψ.ruler⟩

/-- A change of coordinates does not change the law. If `g` carries `J` onto `I` increasingly and
carries `op'` to `op`, then a chart for `op` on `I` gives a chart for `op'` on `J`. -/
theorem Chart.transport {I J : Set ℝ} {op op' : ℝ → ℝ → ℝ} {ψ g : ℝ → ℝ} (h : Chart I op ψ)
    (hJ : ∀ a ∈ J, ∀ b ∈ J, op' a b ∈ J)
    (hg : ∀ a ∈ J, g a ∈ I)
    (hmono : ∀ a ∈ J, ∀ b ∈ J, a < b → g a < g b)
    (honto : ∀ x ∈ I, ∃ a ∈ J, g a = x)
    (hop : ∀ a ∈ J, ∀ b ∈ J, g (op' a b) = op (g a) (g b)) :
    Chart J op' (fun a => ψ (g a)) where
  closed := hJ
  additive := by
    intro a ha b hb
    show ψ (g (op' a b)) = ψ (g a) + ψ (g b)
    rw [hop a ha b hb]
    exact h.additive _ (hg a ha) _ (hg b hb)
  strictMono := by
    intro a ha b hb hab
    exact h.strictMono _ (hg a ha) _ (hg b hb) (hmono a ha b hb hab)
  onto := by
    intro θ
    obtain ⟨x, hx, hψ⟩ := h.onto θ
    obtain ⟨a, ha, hga⟩ := honto x hx
    refine ⟨a, ha, ?_⟩
    show ψ (g a) = θ
    rw [hga]
    exact hψ

/-! ### Failure certificates -/

/-- No ruler: order matters somewhere. -/
theorem no_ruler_of_not_comm {I : Set ℝ} {op : ℝ → ℝ → ℝ} {a b : ℝ} (ha : a ∈ I) (hb : b ∈ I)
    (hne : op a b ≠ op b a) : ¬ HasRuler I op := by
  intro hR
  obtain ⟨ψ, h⟩ := hR
  exact hne (h.comm ha hb)

/-- No ruler: grouping matters somewhere. -/
theorem no_ruler_of_not_assoc {I : Set ℝ} {op : ℝ → ℝ → ℝ} {a b c : ℝ} (ha : a ∈ I)
    (hb : b ∈ I) (hc : c ∈ I) (hne : op (op a b) c ≠ op a (op b c)) : ¬ HasRuler I op := by
  intro hR
  obtain ⟨ψ, h⟩ := hR
  exact hne (h.assoc ha hb hc)

/-- No ruler: a distinction is erased somewhere. -/
theorem no_ruler_of_not_cancel {I : Set ℝ} {op : ℝ → ℝ → ℝ} {a b c : ℝ} (ha : a ∈ I)
    (hb : b ∈ I) (hc : c ∈ I) (heq : op a b = op a c) (hne : b ≠ c) : ¬ HasRuler I op := by
  intro hR
  obtain ⟨ψ, h⟩ := hR
  exact hne (h.cancel_left ha hb hc heq)

/-- Without a ruler there is no chart. -/
theorem not_lawful_of_no_ruler {I : Set ℝ} {op : ℝ → ℝ → ℝ} (h : ¬ HasRuler I op) :
    ¬ Lawful I op :=
  fun hL => h hL.hasRuler

/-- Not lawful: no state is neutral. -/
theorem not_lawful_of_no_neutral {I : Set ℝ} {op : ℝ → ℝ → ℝ}
    (hno : ∀ e ∈ I, ∃ a ∈ I, op a e ≠ a) : ¬ Lawful I op := by
  intro hL
  obtain ⟨ψ, h⟩ := hL
  obtain ⟨e, he, -, hneutral⟩ := h.exists_neutral
  obtain ⟨a, ha, hbad⟩ := hno e he
  exact hbad (hneutral a ha).1

/-- Not lawful: the upper end is a state that can be occupied. -/
theorem not_lawful_of_greatest {I : Set ℝ} {op : ℝ → ℝ → ℝ} {m : ℝ} (hm : m ∈ I)
    (hmax : ∀ a ∈ I, a ≤ m) : ¬ Lawful I op := by
  intro hL
  obtain ⟨ψ, h⟩ := hL
  obtain ⟨b, hb, hlt⟩ := h.exists_gt hm
  exact absurd (hmax b hb) (not_le.mpr hlt)

/-- Not lawful: the lower end is a state that can be occupied. -/
theorem not_lawful_of_least {I : Set ℝ} {op : ℝ → ℝ → ℝ} {m : ℝ} (hm : m ∈ I)
    (hmin : ∀ a ∈ I, m ≤ a) : ¬ Lawful I op := by
  intro hL
  obtain ⟨ψ, h⟩ := hL
  obtain ⟨b, hb, hlt⟩ := h.exists_lt hm
  exact absurd (hmin b hb) (not_le.mpr hlt)

end BoundedObserver
