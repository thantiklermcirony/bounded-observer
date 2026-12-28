import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
R345. Interaction price for the signed square with a nearest-neighbor
occupation interaction. This proves the scalar result starting from
the two probability formulas. It assumes their Hamiltonian reduction.
The all-positive free square in Static.md has a different Hamiltonian.
-/

namespace Price345

open Real

noncomputable def freq (δ : ℝ) : ℝ := √(4 + δ ^ 2 / 4)

/-- Both conditional success probabilities equal one. -/
def Records (δ t : ℝ) : Prop :=
  sin (√2 * t) ^ 2 = 1 ∧
  1 - 4 * sin (freq δ * t) ^ 2 / freq δ ^ 2 = 1

theorem freq_pos (δ : ℝ) : 0 < freq δ := by
  unfold freq
  positivity

theorem freq_sq (δ : ℝ) : freq δ ^ 2 = 4 + δ ^ 2 / 4 :=
  Real.sq_sqrt (by positivity)

/-- The first success condition picks out the odd half turns. -/
theorem half_turn (x : ℝ) :
    sin x ^ 2 = 1 ↔ ∃ o : ℤ, Odd o ∧ x = (o : ℝ) * π / 2 := by
  rw [sq, mul_self_eq_one_iff, ← Real.cos_eq_zero_iff_sin_eq,
    ← neg_eq_zero, ← Real.sin_sub_pi_div_two, Real.sin_eq_zero_iff]
  constructor
  · rintro ⟨k, hk⟩
    refine ⟨2 * k + 1, ⟨k, rfl⟩, ?_⟩
    push_cast
    linarith
  · rintro ⟨_, ⟨k, rfl⟩, hx⟩
    refine ⟨k, ?_⟩
    push_cast at hx
    linarith

theorem both_phases (δ t : ℝ) (ht : 0 < t) :
    Records δ t ↔ ∃ o n : ℤ, Odd o ∧ 0 < o ∧ 0 < n ∧
      √2 * t = (o : ℝ) * π / 2 ∧ freq δ * t = (n : ℝ) * π := by
  have hf := freq_pos δ
  have hp := Real.pi_pos
  have hz : 1 - 4 * sin (freq δ * t) ^ 2 / freq δ ^ 2 = 1 ↔
      sin (freq δ * t) = 0 := by
    constructor
    · intro he
      have hz : 4 * sin (freq δ * t) ^ 2 / freq δ ^ 2 = 0 := by linarith
      have hh := (div_eq_zero_iff.mp hz).resolve_right (by positivity)
      exact eq_zero_of_pow_eq_zero ((mul_eq_zero.mp hh).resolve_left (by norm_num))
    · intro he
      simp [he]
  unfold Records
  rw [half_turn, hz, Real.sin_eq_zero_iff]
  constructor
  · rintro ⟨⟨o, ho, ht₀⟩, ⟨n, ht₁⟩⟩
    have h₀ : 0 < (o : ℝ) * π / 2 := ht₀ ▸ (by positivity : 0 < √2 * t)
    have h₁ : 0 < (n : ℝ) * π := ht₁.symm ▸ (by positivity : 0 < freq δ * t)
    have ho' : 0 < (o : ℝ) := pos_of_mul_pos_left (by linarith : 0 < (o : ℝ) * π) hp.le
    have hn' : 0 < (n : ℝ) := pos_of_mul_pos_left h₁ hp.le
    exact ⟨o, n, ho, by exact_mod_cast ho', by exact_mod_cast hn', ht₀, ht₁.symm⟩
  · rintro ⟨o, n, ho, _, _, ht₀, ht₁⟩
    exact ⟨⟨o, ho, ht₀⟩, ⟨n, ht₁.symm⟩⟩

theorem time_square (t : ℝ) (o : ℤ) (h : √2 * t = (o : ℝ) * π / 2) :
    t ^ 2 = (o : ℝ) ^ 2 * π ^ 2 / 8 := by
  have hs := congrArg (fun x : ℝ => x ^ 2) h
  rw [mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)] at hs
  linarith

theorem squared_gap (δ t : ℝ) (o n : ℤ) (ht : 0 < t)
    (hn : 0 < n) (h : √2 * t = (o : ℝ) * π / 2) :
    freq δ * t = (n : ℝ) * π ↔
    (δ * (o : ℝ) / 4) ^ 2 = 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2 := by
  have hf := freq_pos δ
  have hp := Real.pi_pos
  rw [← sq_eq_sq₀ (by positivity : 0 ≤ freq δ * t) (by positivity : 0 ≤ (n : ℝ) * π),
    mul_pow, freq_sq, time_square t o h]
  constructor
  · intro he
    apply mul_left_cancel₀ (by positivity : π ^ 2 ≠ 0)
    linear_combination 2 * he
  · intro he
    linear_combination (π ^ 2 / 2) * he

theorem criterion (δ t : ℝ) (ht : 0 < t) :
    Records δ t ↔ ∃ o n : ℤ, Odd o ∧ 0 < o ∧ 0 < n ∧
      √2 * t = (o : ℝ) * π / 2 ∧
      (δ * (o : ℝ) / 4) ^ 2 = 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2 := by
  rw [both_phases δ t ht]
  constructor
  · rintro ⟨o, n, ho, op, np, he, hf⟩
    exact ⟨o, n, ho, op, np, he, (squared_gap δ t o n ht np he).mp hf⟩
  · rintro ⟨o, n, ho, op, np, he, hf⟩
    exact ⟨o, n, ho, op, np, he, (squared_gap δ t o n ht np he).mpr hf⟩

/-- A nonnegative integer gap between twice a square and an odd square
is at least one. The input equality supplies nonnegativity. -/
theorem integer_gap (δ : ℝ) (o n : ℤ) (ho : Odd o)
    (he : (δ * (o : ℝ) / 4) ^ 2 = 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2) :
    1 ≤ 2 * n ^ 2 - o ^ 2 := by
  have hn : (0 : ℝ) ≤ 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2 := by
    rw [← he]
    positivity
  have hi : (0 : ℤ) ≤ 2 * n ^ 2 - o ^ 2 := by exact_mod_cast hn
  obtain ⟨k, rfl⟩ := ho
  have hid : 2 * n ^ 2 - (2 * k + 1) ^ 2 = 2 * (n ^ 2 - 2 * k ^ 2 - 2 * k) - 1 := by
    ring
  omega

theorem cost_square (δ t : ℝ) (o : ℤ) (h : √2 * t = (o : ℝ) * π / 2) :
    (|δ| * t) ^ 2 = (√2 * π) ^ 2 * (δ * (o : ℝ) / 4) ^ 2 := by
  rw [mul_pow, sq_abs, time_square t o h, mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  ring

/-- Price paid by every exact solution. -/
theorem price (δ t : ℝ) (ht : 0 < t) (hr : Records δ t) :
    √2 * π ≤ |δ| * t := by
  obtain ⟨o, n, ho, _, _, he, hf⟩ := (criterion δ t ht).mp hr
  have hgap : (1 : ℝ) ≤ 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2 := by
    exact_mod_cast integer_gap δ o n ho hf
  have hp := Real.pi_pos
  rw [← sq_le_sq₀ (by positivity : 0 ≤ √2 * π) (by positivity : 0 ≤ |δ| * t),
    cost_square δ t o he, hf]
  exact le_mul_of_one_le_right (by positivity) hgap

/-- Under the phase and gap conditions, price saturation is precisely
the negative Pell equation. -/
theorem equality_iff (δ t : ℝ) (o n : ℤ) (ht : 0 < t)
    (he : √2 * t = (o : ℝ) * π / 2)
    (hf : (δ * (o : ℝ) / 4) ^ 2 = 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2) :
    |δ| * t = √2 * π ↔ 2 * n ^ 2 - o ^ 2 = 1 := by
  have hp := Real.pi_pos
  rw [← sq_eq_sq₀ (by positivity : 0 ≤ |δ| * t) (by positivity : 0 ≤ √2 * π),
    cost_square δ t o he, hf]
  constructor
  · intro h
    have hu : 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2 = 1 := by
      apply mul_left_cancel₀ (by positivity : (√2 * π) ^ 2 ≠ 0)
      rw [mul_one, h]
    exact_mod_cast hu
  · intro h
    have hu : 2 * (n : ℝ) ^ 2 - (o : ℝ) ^ 2 = 1 := by exact_mod_cast h
    rw [hu, mul_one]

/-- The initial pair is (1,1). Subsequent pairs multiply o+n√2 by 3+2√2. -/
def pell : ℕ → ℤ × ℤ
  | 0 => (1, 1)
  | k + 1 => (3 * (pell k).1 + 4 * (pell k).2,
              2 * (pell k).1 + 3 * (pell k).2)

theorem pell_valid (k : ℕ) :
    Odd (pell k).1 ∧ 0 < (pell k).1 ∧ 0 < (pell k).2 ∧
    2 * (pell k).2 ^ 2 - (pell k).1 ^ 2 = 1 := by
  induction k with
  | zero => exact ⟨⟨0, by rfl⟩, by decide, by decide, by decide⟩
  | succ k ih =>
    obtain ⟨⟨j, hj⟩, ho, hn, he⟩ := ih
    rw [pell]
    refine ⟨⟨3 * j + 2 * (pell k).2 + 1, ?_⟩, ?_, ?_, ?_⟩
    · dsimp
      omega
    · dsimp
      omega
    · dsimp
      omega
    · dsimp
      linear_combination he

theorem pell_growth (k : ℕ) : (pell k).1 < (pell (k + 1)).1 := by
  obtain ⟨_, ho, hn, _⟩ := pell_valid k
  change (pell k).1 < 3 * (pell k).1 + 4 * (pell k).2
  omega

/-- The parameter δ = 4/o at t = oπ/(2√2) produces an exact success
at the lower bound for every member of the generated family. -/
theorem sharp (k : ℕ) :
    let o := ((pell k).1 : ℝ)
    let δ := 4 / o
    let t := o * π / (2 * √2)
    0 < δ ∧ 0 < t ∧ Records δ t ∧ |δ| * t = √2 * π := by
  intro o δ t
  obtain ⟨ho, op, np, he⟩ := pell_valid k
  have hp := Real.pi_pos
  have hpos : 0 < o := by unfold o; exact_mod_cast op
  have ht : 0 < t := by unfold t; positivity
  have ha : √2 * t = o * π / 2 := by
    unfold t
    field_simp
  have hb : (δ * o / 4) ^ 2 = 2 * ((pell k).2 : ℝ) ^ 2 - o ^ 2 := by
    have hc : 2 * ((pell k).2 : ℝ) ^ 2 - o ^ 2 = 1 := by
      unfold o
      exact_mod_cast he
    rw [hc]
    unfold δ
    field_simp
  refine ⟨by unfold δ; positivity, ht, ?_, ?_⟩
  · exact (criterion δ t ht).mpr ⟨(pell k).1, (pell k).2, ho, op, np, ha, hb⟩
  · exact (equality_iff δ t (pell k).1 (pell k).2 ht ha hb).mpr he

#print axioms freq_pos
#print axioms freq_sq
#print axioms half_turn
#print axioms both_phases
#print axioms time_square
#print axioms squared_gap
#print axioms criterion
#print axioms integer_gap
#print axioms cost_square
#print axioms price
#print axioms equality_iff
#print axioms pell_valid
#print axioms pell_growth
#print axioms sharp

end Price345


