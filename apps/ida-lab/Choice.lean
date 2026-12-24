import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# Value of an additional observation for a binary decision

Condition on one existing record shared by situations A and B. In A withholding
a prompt incurs regret a. In B offering it incurs regret b. Expected regrets
are compared by their maximum over the two situations, with no prior required.
A cue may change the decision probability through one common randomized rule.
When included, h is a fixed additive cost paid in both situations.

The preference reversal, losses, common information and cue laws are inputs.
No values for them or effects of a prompt on a person are inferred here.
-/

namespace Choice
noncomputable section

def worst (a b pA pB : ℝ) := max (a * (1 - pA)) (b * pB)

def optimum (a b : ℝ) := a * b / (a + b)

def mix (a b : ℝ) := a / (a + b)

variable {a b pA pB v h : ℝ}

/-- A necessary bound for any offered-prompt probabilities with separation at most v. -/
theorem separation_bound (ha : 0 < a) (hb : 0 < b) (gap : pA - pB ≤ v) :
    a * b * (1 - v) / (a + b) ≤ worst a b pA pB := by
  have hA : a * (1 - pA) ≤ worst a b pA pB := le_max_left _ _
  have hB : b * pB ≤ worst a b pA pB := le_max_right _ _
  apply (div_le_iff₀ (add_pos ha hb)).2
  linarith only [mul_le_mul_of_nonneg_left hA hb.le, mul_le_mul_of_nonneg_left hB ha.le,
    mul_le_mul_of_nonneg_left gap (mul_pos ha hb).le]

theorem common_lower (ha : 0 < a) (hb : 0 < b) (p : ℝ) :
    optimum a b ≤ worst a b p p := by
  simpa [optimum] using separation_bound ha hb (pA := p) (pB := p) (v := 0) (by linarith)

theorem mix_feasible (ha : 0 < a) (hb : 0 < b) :
    0 ≤ mix a b ∧ mix a b ≤ 1 := by
  unfold mix
  exact ⟨(div_pos ha (add_pos ha hb)).le, (div_le_iff₀ (add_pos ha hb)).2 (by linarith)⟩

theorem common_witness (ha : 0 < a) (hb : 0 < b) :
    worst a b (mix a b) (mix a b) = optimum a b := by
  have hd := (add_pos ha hb).ne'
  have hx : a * (1 - mix a b) = optimum a b := by
    unfold mix optimum
    field_simp
    ring
  have hy : b * mix a b = optimum a b := by
    unfold mix optimum
    ring
  rw [worst, hx, hy, max_self]

/-- The unique no-cue minimizer is an admissible randomized decision. -/
theorem unique_mix (ha : 0 < a) (hb : 0 < b) (p : ℝ) :
    worst a b p p ≤ optimum a b ↔ p = mix a b := by
  constructor
  · intro hw
    have hA := (le_max_left (a*(1-p)) (b*p)).trans hw
    have hB := (le_max_right (a*(1-p)) (b*p)).trans hw
    rw [optimum, le_div_iff₀ (add_pos ha hb)] at hA hB
    apply (eq_div_iff (add_pos ha hb).ne').2
    apply le_antisymm
    · apply le_of_mul_le_mul_left _ hb
      linarith
    · apply le_of_mul_le_mul_left _ ha
      linarith
  · rintro rfl
    exact (common_witness ha hb).le


/-- An attained minimum over the full admissible probability interval. -/
theorem common_minimax (ha : 0 < a) (hb : 0 < b) :
    IsLeast {r : ℝ | ∃ p : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ worst a b p p = r} (optimum a b) := by
  have hm := mix_feasible ha hb
  refine ⟨⟨mix a b, hm.1, hm.2, common_witness ha hb⟩, ?_⟩
  rintro _ ⟨p, _, _, rfl⟩
  exact common_lower ha hb p

theorem no_strict_gain (ha : 0 < a) (hb : 0 < b) (gap : pA - pB ≤ v)
    (cost : a * b * v / (a + b) ≤ h) :
    optimum a b ≤ h + worst a b pA pB := by
  calc
    optimum a b = a * b * v / (a + b) + a * b * (1 - v) / (a + b) := by
      unfold optimum
      ring
    _ ≤ _ := add_le_add cost (separation_bound ha hb gap)

structure Law (I : Type) [Fintype I] where
  mass : I → ℝ
  nonneg : ∀ i, 0 ≤ mass i
  total : ∑ i, mass i = 1

variable {I : Type} [Fintype I]

def tv (A B : Law I) := (∑ i, |A.mass i - B.mass i|) / 2

def offer (A : Law I) (rule : I → ℝ) := ∑ i, A.mass i * rule i

def allowed (rule : I → ℝ) := ∀ i, 0 ≤ rule i ∧ rule i ≤ 1

theorem offer_bounds (A : Law I) {rule : I → ℝ} (ok : allowed rule) :
    0 ≤ offer A rule ∧ offer A rule ≤ 1 := by
  constructor
  · exact Finset.sum_nonneg (fun i _ => mul_nonneg (A.nonneg i) (ok i).1)
  · calc
      offer A rule ≤ ∑ i, A.mass i := by
        exact Finset.sum_le_sum (fun i _ => mul_le_of_le_one_right (A.nonneg i) (ok i).2)
      _ = 1 := A.total

theorem tv_contraction (A B : Law I) {rule : I → ℝ} (ok : allowed rule) :
    offer A rule - offer B rule ≤ tv A B := by
  have point (i : I) :
      2 * (A.mass i * rule i - B.mass i * rule i) ≤
        |A.mass i - B.mass i| + (A.mass i - B.mass i) := by
    rcases le_total (A.mass i) (B.mass i) with hi | hi
    · rw [abs_of_nonpos (sub_nonpos.mpr hi)]
      linarith only [mul_le_mul_of_nonneg_right hi (ok i).1]
    · rw [abs_of_nonneg (sub_nonneg.mpr hi)]
      linarith only [mul_le_mul_of_nonneg_left (ok i).2 (sub_nonneg.mpr hi)]
  have hsum := Finset.sum_le_sum (s := Finset.univ) (fun i _ => point i)
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    Finset.sum_sub_distrib, A.total, B.total] at hsum
  unfold offer tv
  linarith


/-- A deterministic test realizes the full separation for these fixed laws.
Maximizing separation alone can leave the two regrets imbalanced. -/
theorem tv_attained (A B : Law I) :
    ∃ rule : I → ℝ, allowed rule ∧ offer A rule - offer B rule = tv A B := by
  let r : I → ℝ := fun i => if B.mass i ≤ A.mass i then 1 else 0
  have point (i : I) :
      2 * (A.mass i * r i - B.mass i * r i) =
        |A.mass i - B.mass i| + (A.mass i - B.mass i) := by
    by_cases h : B.mass i ≤ A.mass i
    · simp only [r, ite_eq_left h, abs_of_nonneg (sub_nonneg.mpr h)]
      ring
    · simp only [r, ite_eq_right h, abs_of_nonpos (sub_nonpos.mpr (le_of_not_ge h))]
      ring
  refine ⟨r, ?_, ?_⟩
  · intro i
    unfold r
    split <;> norm_num
  · have hsum := Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => point i)
    rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      Finset.sum_sub_distrib, A.total, B.total] at hsum
    unfold offer tv
    linarith

theorem finite_cue (ha : 0 < a) (hb : 0 < b) (A B : Law I)
    {rule : I → ℝ} (ok : allowed rule) :
    a * b * (1 - tv A B) / (a + b) ≤ worst a b (offer A rule) (offer B rule) :=
  separation_bound ha hb (tv_contraction A B ok)

theorem finite_cost (ha : 0 < a) (hb : 0 < b) (A B : Law I)
    {rule : I → ℝ} (ok : allowed rule) (cost : a * b * tv A B / (a + b) ≤ h) :
    optimum a b ≤ h + worst a b (offer A rule) (offer B rule) :=
  no_strict_gain ha hb (tv_contraction A B ok) cost

/-- The total variation lies between zero and one, using normalization. -/
theorem tv_bounds (A B : Law I) : 0 ≤ tv A B ∧ tv A B ≤ 1 := by
  unfold tv
  have hsum := Finset.sum_le_sum (s := Finset.univ) (f := fun i => |A.mass i - B.mass i|)
    (g := fun i => A.mass i + B.mass i) (by
      intro i _
      exact abs_sub_le_iff.mpr ⟨by linarith [B.nonneg i], by linarith [A.nonneg i]⟩)
  rw [Finset.sum_add_distrib, A.total, B.total] at hsum
  exact ⟨div_nonneg (Finset.sum_nonneg (fun i _ => abs_nonneg _)) (by norm_num), by linarith⟩

/-- An independent initial coin can decide whether to pay for the cue. If it
is skipped, use the common probability p. A draw with probability q costs q h
in expectation in either situation. -/
theorem optional_measurement (ha : 0 < a) (hb : 0 < b) (A B : Law I)
    {rule : I → ℝ} (ok : allowed rule) (cost : a * b * tv A B / (a + b) ≤ h)
    {p q : ℝ} (hq : 0 ≤ q) :
    optimum a b ≤ q * h + worst a b
      ((1 - q) * p + q * offer A rule) ((1 - q) * p + q * offer B rule) := by
  apply no_strict_gain ha hb (v := q * tv A B)
  · linarith only [mul_le_mul_of_nonneg_left (tv_contraction A B ok) hq]
  · calc
      a * b * (q * tv A B) / (a + b) = q * (a * b * tv A B / (a + b)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left cost hq

section Attainment

def bit (p : ℝ) (hp : 0 ≤ p ∧ p ≤ 1) : Law Bool where
  mass := fun i => if i then p else 1 - p
  nonneg := by
    intro i
    cases i
    · exact sub_nonneg.mpr hp.2
    · exact hp.1
  total := by rw [Fintype.sum_bool]; simp

def follow (i : Bool) : ℝ := if i then 1 else 0

theorem follow_allowed : allowed follow := by
  intro i
  cases i <;> simp [follow]

theorem bit_offer (p : ℝ) (hp : 0 ≤ p ∧ p ≤ 1) : offer (bit p hp) follow = p := by
  simp [offer, bit, follow]

theorem bit_tv (x y : ℝ) (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (hxy : y ≤ x) : tv (bit x hx) (bit y hy) = x - y := by
  simp only [tv, Fintype.sum_bool, bit, ite_true, Bool.false_eq_true, ite_false]
  rw [abs_of_nonneg (sub_nonneg.mpr hxy),
    abs_of_nonpos (show 1 - x - (1 - y) ≤ 0 by linarith)]
  ring

/-- For every feasible separation, there is a two-symbol cue attaining the
bound. The construction chooses both cue laws. -/
theorem sharp_binary (ha : 0 < a) (hb : 0 < b) (hv : 0 ≤ v) (hv1 : v ≤ 1) :
    ∃ A B : Law Bool, tv A B = v ∧
      worst a b (offer A follow) (offer B follow) = a * b * (1 - v) / (a + b) := by
  let y := mix a b * (1 - v)
  let x := v + y
  have hm := mix_feasible ha hb
  have hy0 : 0 ≤ y := mul_nonneg hm.1 (sub_nonneg.mpr hv1)
  have hy1 : y ≤ 1 - v := mul_le_of_le_one_left (sub_nonneg.mpr hv1) hm.2
  have hy : 0 ≤ y ∧ y ≤ 1 := ⟨hy0, by linarith⟩
  have hx : 0 ≤ x ∧ x ≤ 1 := ⟨add_nonneg hv hy0, by unfold x; linarith⟩
  refine ⟨bit x hx, bit y hy, ?_, ?_⟩
  · rw [bit_tv x y hx hy (by unfold x; linarith)]
    unfold x
    ring
  · rw [bit_offer, bit_offer, worst]
    have hA : a * (1 - x) = a * b * (1 - v) / (a + b) := by
      have hd := (add_pos ha hb).ne'
      unfold x y mix
      field_simp
      ring
    have hB : b * y = a * b * (1 - v) / (a + b) := by
      unfold y mix
      ring
    rw [hA, hB, max_self]

/-- An exact criterion across possible binary cue designs with a fixed TV.
The forward obstruction extends to all finite alphabets by finite_cost. -/
theorem improvement_possible (ha : 0 < a) (hb : 0 < b) (hv : 0 ≤ v) (hv1 : v ≤ 1) :
    (∃ (A B : Law Bool) (rule : Bool → ℝ), allowed rule ∧ tv A B = v ∧
      h + worst a b (offer A rule) (offer B rule) < optimum a b) ↔
      h < a * b * v / (a + b) := by
  constructor
  · rintro ⟨A, B, rule, ok, rfl, better⟩
    exact lt_of_not_ge fun cost => (not_lt_of_ge (finite_cost ha hb A B ok cost)) better
  · intro cost
    obtain ⟨A, B, dist, achieved⟩ := sharp_binary ha hb hv hv1
    refine ⟨A, B, follow, follow_allowed, dist, ?_⟩
    rw [achieved]
    calc
      _ < a * b * v / (a + b) + a * b * (1 - v) / (a + b) := add_lt_add_left cost _
      _ = optimum a b := by unfold optimum; ring

end Attainment

section Counterexample

/-! Two cues with the same TV can give opposite answers to a purchase decision.
Take a = b = 1, v = 1/2 and h = 1/5. An optimally chosen binary cue has regret
1/4 before cost. A different pair of laws makes one observed bit certain in A
and equally likely in B. Its best worst-case regret is 1/3 before cost. -/

def certain : Law Bool := bit 1 (by norm_num)
def fair : Law Bool := bit (1 / 2) (by norm_num)

theorem certain_fair_tv : tv certain fair = 1 / 2 := by
  unfold certain fair
  rw [bit_tv _ _ _ _ (by norm_num)]
  norm_num

theorem asymmetric_floor {rule : Bool → ℝ} (ok : allowed rule) :
    1 / 3 ≤ worst 1 1 (offer certain rule) (offer fair rule) := by
  have hbase := common_lower (a := 1) (b := 1 / 2) (by norm_num) (by norm_num) (rule true)
  have hval : optimum 1 (1 / 2) = 1 / 3 := by norm_num [optimum]
  rw [hval] at hbase
  apply hbase.trans
  unfold worst
  apply max_le_max
  · simp [offer, certain, bit]
  · simp [offer, fair, bit]
    linarith [(ok false).1]

theorem asymmetric_witness :
    ∃ rule : Bool → ℝ, allowed rule ∧
      worst 1 1 (offer certain rule) (offer fair rule) = 1 / 3 := by
  refine ⟨fun i => if i then 2 / 3 else 0, ?_, ?_⟩
  · intro i
    cases i <;> norm_num
  · norm_num [worst, offer, certain, fair, bit, max_def]

theorem opposite_decisions_same_tv :
    (∃ (A B : Law Bool) (rule : Bool → ℝ), allowed rule ∧ tv A B = 1 / 2 ∧
      1 / 5 + worst 1 1 (offer A rule) (offer B rule) < optimum 1 1) ∧
    (tv certain fair = 1 / 2 ∧ ∀ rule : Bool → ℝ, allowed rule →
      optimum 1 1 < 1 / 5 + worst 1 1 (offer certain rule) (offer fair rule)) := by
  refine ⟨?_, certain_fair_tv, ?_⟩
  · rw [improvement_possible (by norm_num) (by norm_num) (by norm_num) (by norm_num)]
    norm_num
  · intro rule ok
    norm_num [optimum]
    linarith [asymmetric_floor ok]

end Counterexample

end
end Choice

#print axioms Choice.separation_bound
#print axioms Choice.common_lower
#print axioms Choice.mix_feasible
#print axioms Choice.common_witness
#print axioms Choice.unique_mix
#print axioms Choice.common_minimax
#print axioms Choice.no_strict_gain
#print axioms Choice.offer_bounds
#print axioms Choice.tv_contraction
#print axioms Choice.tv_attained
#print axioms Choice.finite_cue
#print axioms Choice.finite_cost
#print axioms Choice.tv_bounds
#print axioms Choice.optional_measurement
#print axioms Choice.follow_allowed
#print axioms Choice.bit_offer
#print axioms Choice.bit_tv
#print axioms Choice.sharp_binary
#print axioms Choice.improvement_possible
#print axioms Choice.certain_fair_tv
#print axioms Choice.asymmetric_floor
#print axioms Choice.asymmetric_witness
#print axioms Choice.opposite_decisions_same_tv
