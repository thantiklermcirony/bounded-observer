import Mathlib
import BoundedObserver.Tactics

/-!
# A lawful bounded quantity, given its rapidity

Capstone v2.1, Section 2. Theorem 1 says that a continuous, associative, strictly monotone
operation with a neutral state inside an interval `I` (conditions C1 to C4) has a *rapidity*: an
increasing bijection `ψ : I → ℝ` that turns the operation into addition. The existence of `ψ` is
Aczél's representation theorem. It is cited in the capstone and is not proved in this file.

This file proves what follows once `ψ` exists (`Chart`), and the one step of the capstone's own
argument that is not Aczél's: an interval that is closed under addition and contains a
neighbourhood of zero is the whole line (`additive_interval_is_everything`).

Everything here is conditional on the chart. Nothing here says that a given physical quantity has
one.
-/

namespace BoundedObserver

/-- A rapidity chart for an operation `op` on a set `I` of real numbers: `op` keeps `I`, `ψ` turns
`op` into addition, `ψ` is strictly increasing on `I`, and every real number is the rapidity of
some state in `I`. This is the conclusion of capstone Theorem 1. -/
structure Chart (I : Set ℝ) (op : ℝ → ℝ → ℝ) (ψ : ℝ → ℝ) : Prop where
  closed : ∀ a ∈ I, ∀ b ∈ I, op a b ∈ I
  additive : ∀ a ∈ I, ∀ b ∈ I, ψ (op a b) = ψ a + ψ b
  strictMono : ∀ a ∈ I, ∀ b ∈ I, a < b → ψ a < ψ b
  onto : ∀ θ : ℝ, ∃ a ∈ I, ψ a = θ

/-- Two states with the same rapidity are the same state. -/
theorem Chart.injOn {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {a b : ℝ}
    (ha : a ∈ I) (hb : b ∈ I) (hab : ψ a = ψ b) : a = b := by
  rcases lt_trichotomy a b with hlt | heq | hgt
  · exact absurd hab (ne_of_lt (h.strictMono a ha b hb hlt))
  · exact heq
  · exact absurd hab.symm (ne_of_lt (h.strictMono b hb a ha hgt))

/-- A single scalar law cannot store the order of its inputs (capstone Theorem 1, last remark, and
Proposition 6). -/
theorem Chart.comm {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {a b : ℝ}
    (ha : a ∈ I) (hb : b ∈ I) : op a b = op b a := by
  apply h.injOn (h.closed a ha b hb) (h.closed b hb a ha)
  rw [h.additive a ha b hb, h.additive b hb a ha]
  ring

/-- Grouping does not matter (condition C2, recovered from the chart). -/
theorem Chart.assoc {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {a b c : ℝ}
    (ha : a ∈ I) (hb : b ∈ I) (hc : c ∈ I) : op (op a b) c = op a (op b c) := by
  apply h.injOn (h.closed _ (h.closed a ha b hb) c hc) (h.closed a ha _ (h.closed b hb c hc))
  rw [h.additive _ (h.closed a ha b hb) c hc, h.additive a ha b hb,
    h.additive a ha _ (h.closed b hb c hc), h.additive b hb c hc]
  ring

/-- The upper end is not attained: above every state in `I` there is another state in `I`. -/
theorem Chart.exists_gt {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {a : ℝ}
    (ha : a ∈ I) : ∃ b ∈ I, a < b := by
  obtain ⟨b, hb, hψ⟩ := h.onto (ψ a + 1)
  refine ⟨b, hb, ?_⟩
  by_contra hcon
  replace hcon := not_lt.mp hcon
  rcases eq_or_lt_of_le hcon with heq | hlt
  · rw [heq] at hψ
    linarith
  · have hlt' := h.strictMono b hb a ha hlt
    linarith

/-- The lower end is not attained either. -/
theorem Chart.exists_lt {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {a : ℝ}
    (ha : a ∈ I) : ∃ b ∈ I, b < a := by
  obtain ⟨b, hb, hψ⟩ := h.onto (ψ a - 1)
  refine ⟨b, hb, ?_⟩
  by_contra hcon
  replace hcon := not_lt.mp hcon
  rcases eq_or_lt_of_le hcon with heq | hlt
  · rw [← heq] at hψ
    linarith
  · have hlt' := h.strictMono a ha b hb hlt
    linarith

/-- There is a neutral state, the state of zero rapidity (condition C4, recovered). -/
theorem Chart.exists_neutral {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) :
    ∃ e ∈ I, ψ e = 0 ∧ ∀ a ∈ I, op a e = a ∧ op e a = a := by
  obtain ⟨e, he, hψ⟩ := h.onto 0
  refine ⟨e, he, hψ, fun a ha => ⟨?_, ?_⟩⟩
  · apply h.injOn (h.closed a ha e he) ha
    rw [h.additive a ha e he, hψ]
    ring
  · apply h.injOn (h.closed e he a ha) ha
    rw [h.additive e he a ha, hψ]
    ring

/-- Every change can be undone by another change inside `I`. -/
theorem Chart.exists_inverse {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ) {a : ℝ}
    (ha : a ∈ I) : ∃ b ∈ I, ψ (op a b) = 0 := by
  obtain ⟨b, hb, hψ⟩ := h.onto (-ψ a)
  refine ⟨b, hb, ?_⟩
  rw [h.additive a ha b hb, hψ]
  ring

/-- Capstone Theorem 12, the invariance principle: composing with a fixed change `m` shifts the
rapidity by the same amount `ψ m` whatever the starting state. -/
theorem Chart.shift_invariant {I : Set ℝ} {op : ℝ → ℝ → ℝ} {ψ : ℝ → ℝ} (h : Chart I op ψ)
    {m a b : ℝ} (hm : m ∈ I) (ha : a ∈ I) (hb : b ∈ I) :
    ψ (op m a) - ψ a = ψ (op m b) - ψ b := by
  rw [h.additive m hm a ha, h.additive m hm b hb]
  ring

/-- The step of capstone Theorem 1 that is not Aczél's: a set of reals that contains every number
within `ε` of zero and is closed under addition is the whole line. So a rapidity whose range is such
a set has both ends at infinity. -/
theorem additive_interval_is_everything {K : Set ℝ} {ε : ℝ} (hε : 0 < ε)
    (h0 : ∀ x : ℝ, -ε < x → x < ε → x ∈ K) (hadd : ∀ x ∈ K, ∀ y ∈ K, x + y ∈ K) (r : ℝ) :
    r ∈ K := by
  obtain ⟨n, hn⟩ := Archimedean.arch |r| hε
  rw [nsmul_eq_mul] at hn
  obtain ⟨hr1, hr2⟩ := abs_le.mp hn
  have hnn : (0 : ℝ) ≤ (n : ℝ) := Nat.cast_nonneg n
  have hnpos : (0 : ℝ) < (n : ℝ) + 1 := by linarith
  have hne : (n : ℝ) + 1 ≠ 0 := hnpos.ne'
  have hsr : r / ((n : ℝ) + 1) * ((n : ℝ) + 1) = r := by
    alg
  have hs1 : -ε < r / ((n : ℝ) + 1) := by
    by_contra hcon
    replace hcon := not_lt.mp hcon
    nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ -ε - r / ((n : ℝ) + 1)) hnpos.le]
  have hs2 : r / ((n : ℝ) + 1) < ε := by
    by_contra hcon
    replace hcon := not_lt.mp hcon
    nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ r / ((n : ℝ) + 1) - ε) hnpos.le]
  have hsK : r / ((n : ℝ) + 1) ∈ K := h0 _ hs1 hs2
  have hmul : ∀ k : ℕ, r / ((n : ℝ) + 1) + (k : ℝ) * (r / ((n : ℝ) + 1)) ∈ K := by
    intro k
    induction k with
    | zero =>
      simp only [Nat.cast_zero, zero_mul, add_zero]
      exact hsK
    | succ k ih =>
      have hstep := hadd _ ih _ hsK
      have e : r / ((n : ℝ) + 1) + ((k + 1 : ℕ) : ℝ) * (r / ((n : ℝ) + 1)) =
          r / ((n : ℝ) + 1) + (k : ℝ) * (r / ((n : ℝ) + 1)) + r / ((n : ℝ) + 1) := by
        push_cast
        ring
      rw [e]
      exact hstep
  have hfin := hmul n
  have e : r / ((n : ℝ) + 1) + (n : ℝ) * (r / ((n : ℝ) + 1)) = r := by
    alg
  rw [e] at hfin
  exact hfin

end BoundedObserver
