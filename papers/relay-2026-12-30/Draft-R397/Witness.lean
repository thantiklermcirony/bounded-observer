import Mathlib.Analysis.InnerProductSpace.Symmetric
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R397. The middle question at exact revival.
All three measurements are written in a common Heisenberg frame.
The calculations use unnormalized branch vectors and do not assume a reset. -/

open scoped InnerProductSpace
noncomputable section
namespace Witness397

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {Q W : Module.End ℂ E}

def plus (Q : Module.End ℂ E) : Module.End ℂ E := (2 : ℂ)⁻¹ • (1 + Q)
def minus (Q : Module.End ℂ E) : Module.End ℂ E := (2 : ℂ)⁻¹ • (1 - Q)

theorem plusValue (Q : Module.End ℂ E) (x : E) :
    plus Q x = (2 : ℂ)⁻¹ • (x + Q x) := rfl

theorem minusValue (Q : Module.End ℂ E) (x : E) :
    minus Q x = (2 : ℂ)⁻¹ • (x - Q x) := rfl

theorem twice (hq : Q * Q = 1) (x : E) : Q (Q x) = x := by
  rw [← mul_apply_eq_comp, hq, one_apply_eq_self]

theorem signSquare (hq : Q * Q = 1) (hs : Q.IsSymmetric) (x : E) :
    ‖Q x‖ ^ 2 = ‖x‖ ^ 2 := by
  rw [norm_sq_eq_re_inner (𝕜 := ℂ), hs, twice hq, norm_sq_eq_re_inner (𝕜 := ℂ)]

theorem plusMinus (hq : Q * Q = 1) (x : E) : plus Q (minus Q x) = 0 := by
  rw [plusValue, minusValue, map_smul, map_sub, twice hq]
  module

theorem minusPlus (hq : Q * Q = 1) (x : E) : minus Q (plus Q x) = 0 := by
  rw [minusValue, plusValue, map_smul, map_add, twice hq]
  module

theorem mass (hq : Q * Q = 1) (hs : Q.IsSymmetric) (x : E) :
    ‖plus Q x‖ ^ 2 + ‖minus Q x‖ ^ 2 = ‖x‖ ^ 2 := by
  rw [plusValue, minusValue, norm_smul, norm_smul, mul_pow, mul_pow,
    norm_add_sq (𝕜 := ℂ), norm_sub_sq (𝕜 := ℂ), signSquare hq hs, norm_inv]
  norm_num
  ring

theorem projectMinus (hq : Q * Q = 1) (W : Module.End ℂ E) (x : E) :
    minus Q ((W*Q - Q*W) x) = (2 : ℂ) • minus Q (W (plus Q x)) := by
  simp only [minusValue, plusValue, LinearMap.sub_apply, mul_apply_eq_comp,
    map_sub, map_smul, map_add, twice hq]
  module

theorem projectPlus (hq : Q * Q = 1) (W : Module.End ℂ E) (x : E) :
    plus Q ((W*Q - Q*W) x) = (-2 : ℂ) • plus Q (W (minus Q x)) := by
  simp only [minusValue, plusValue, LinearMap.sub_apply, mul_apply_eq_comp,
    map_sub, map_smul, twice hq]
  module

theorem middleBranches (W P : Module.End ℂ E) (x : E) (hz : P x = 0) :
    ‖P (plus W x)‖ ^ 2 + ‖P (minus W x)‖ ^ 2 = ‖P (W x)‖ ^ 2 / 2 := by
  rw [plusValue, minusValue, map_smul, map_smul, map_add, map_sub, hz,
    zero_add, zero_sub, norm_smul, norm_smul, norm_neg]
  norm_num
  ring

/-- Sum of squared branch amplitudes when the first and last signs differ. -/
def changed (Q W : Module.End ℂ E) (x : E) : ℝ :=
  (‖minus Q (plus W (plus Q x))‖ ^ 2 + ‖minus Q (minus W (plus Q x))‖ ^ 2) +
  (‖plus Q (plus W (minus Q x))‖ ^ 2 + ‖plus Q (minus W (minus Q x))‖ ^ 2)

/-- Sum of squared branch amplitudes when the first and last signs agree. -/
def same (Q W : Module.End ℂ E) (x : E) : ℝ :=
  (‖plus Q (plus W (plus Q x))‖ ^ 2 + ‖plus Q (minus W (plus Q x))‖ ^ 2) +
  (‖minus Q (plus W (minus Q x))‖ ^ 2 + ‖minus Q (minus W (minus Q x))‖ ^ 2)

/-- Valid at every angle between the two signs and for any branch state. -/
theorem disagreement (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (W : Module.End ℂ E) (x : E) :
    changed Q W x = ‖(W * Q - Q * W) x‖ ^ 2 / 8 := by
  unfold changed
  rw [middleBranches W (minus Q) _ (minusPlus hq x),
    middleBranches W (plus Q) _ (plusMinus hq x)]
  have bound := mass hq hs ((W * Q - Q * W) x)
  rw [projectPlus hq W, projectMinus hq W, norm_smul, norm_smul] at bound
  norm_num at bound ⊢
  linarith

theorem total (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (hw : W * W = 1) (ht : W.IsSymmetric) (x : E) :
    same Q W x + changed Q W x = ‖x‖ ^ 2 := by
  unfold same changed
  linarith only [mass hq hs x, mass hw ht (plus Q x), mass hw ht (minus Q x),
    mass hq hs (plus W (plus Q x)), mass hq hs (minus W (plus Q x)),
    mass hq hs (plus W (minus Q x)), mass hq hs (minus W (minus Q x))]

theorem commuting (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (h : W * Q = Q * W) (x : E) : changed Q W x = 0 := by
  rw [disagreement hq hs, h, sub_self, LinearMap.zero_apply, norm_zero]
  norm_num

theorem anticommuting (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (hw : W * W = 1) (ht : W.IsSymmetric)
    (h : W * Q = -(Q * W)) (x : E) : changed Q W x = ‖x‖ ^ 2 / 2 := by
  rw [disagreement hq hs, h, sub_eq_add_neg, ← neg_add, LinearMap.neg_apply,
    LinearMap.add_apply, norm_neg, ← two_smul ℂ, norm_smul, mul_pow, mul_apply_eq_comp,
    signSquare hq hs, signSquare hw ht]
  norm_num
  ring

/-- The deficit from half is an exact anticommutator norm. -/
theorem deficit (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (hw : W * W = 1) (ht : W.IsSymmetric) (x : E) :
    ‖x‖ ^ 2 / 2 - changed Q W x = ‖(W * Q + Q * W) x‖ ^ 2 / 8 := by
  rw [disagreement hq hs, LinearMap.sub_apply, LinearMap.add_apply,
    mul_apply_eq_comp, mul_apply_eq_comp, norm_sub_sq (𝕜 := ℂ), norm_add_sq (𝕜 := ℂ),
    signSquare hq hs, signSquare hw ht, signSquare hw ht, signSquare hq hs]
  ring

theorem zeroIff (hq : Q * Q = 1) (hs : Q.IsSymmetric) (W : Module.End ℂ E) :
    (∀ x, changed Q W x = 0) ↔ W * Q = Q * W := by
  constructor
  · intro dark
    apply LinearMap.ext
    intro x
    have h := dark x
    rw [disagreement hq hs, div_eq_zero_iff, or_iff_left (by norm_num : (8 : ℝ) ≠ 0),
      sq_eq_zero_iff, norm_eq_zero, LinearMap.sub_apply, sub_eq_zero] at h
    exact h
  · exact commuting hq hs

theorem halfIff (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (hw : W * W = 1) (ht : W.IsSymmetric) :
    (∀ x, changed Q W x = ‖x‖ ^ 2 / 2) ↔ W * Q = -(Q * W) := by
  constructor
  · intro half
    apply LinearMap.ext
    intro x
    have h := (deficit hq hs hw ht x).symm
    rw [half x, sub_self, div_eq_zero_iff, or_iff_left (by norm_num : (8 : ℝ) ≠ 0),
      sq_eq_zero_iff, norm_eq_zero, LinearMap.add_apply, add_eq_zero_iff_eq_neg] at h
    rw [LinearMap.neg_apply]
    exact h
  · exact anticommuting hq hs hw ht

/-- The two possible final signs are orthogonal for different incoming vectors. -/
theorem separateSigns (hq : Q * Q = 1) (hs : Q.IsSymmetric) (u v : E) :
    ⟪minus Q u, plus Q v⟫_ℂ = 0 := by
  rw [minusValue, plusValue, inner_smul_left, inner_smul_right, inner_sub_left,
    inner_add_right, inner_add_right, hs u v, hs u (Q v), twice hq]
  ring

/-- A single parity flag keeps the coherent sum of its two possible mismatch
paths for each middle result. Different middle results are summed as weights. -/
def flagMass (Q W : Module.End ℂ E) (x : E) : ℝ :=
  ‖minus Q (plus W (plus Q x)) + plus Q (plus W (minus Q x))‖ ^ 2 +
  ‖minus Q (minus W (plus Q x)) + plus Q (minus W (minus Q x))‖ ^ 2

theorem parityFlag (hq : Q * Q = 1) (hs : Q.IsSymmetric)
    (W : Module.End ℂ E) (x : E) :
    flagMass Q W x = changed Q W x := by
  unfold flagMass changed
  rw [norm_add_sq (𝕜 := ℂ), norm_add_sq (𝕜 := ℂ), separateSigns hq hs, separateSigns hq hs,
    map_zero]
  ring

section Repeated

variable {H : Type*}

/-- H records any classical history. A surviving branch records the common
outer sign and the middle sign. The step map may depend on the entire history.
No independent preparation is inserted at a recursion boundary. -/
def noChange (A B : H → Module.End ℂ E) (update : H → Bool → Bool → H)
    (step : H → Bool → Bool → E → E) : ℕ → H → E → ℝ
  | 0, _, x => ‖x‖ ^ 2
  | n+1, h, x =>
    noChange A B update step n (update h true true)
        (step h true true (plus (A h) (plus (B h) (plus (A h) x)))) +
    noChange A B update step n (update h true false)
        (step h true false (plus (A h) (minus (B h) (plus (A h) x)))) +
    noChange A B update step n (update h false true)
        (step h false true (minus (A h) (plus (B h) (minus (A h) x)))) +
    noChange A B update step n (update h false false)
        (step h false false (minus (A h) (minus (B h) (minus (A h) x))))

variable (A B : H → Module.End ℂ E) (update : H → Bool → Bool → H)
    (step : H → Bool → Bool → E → E)

/-- The power law follows from a branchwise identity, even with feedback. -/
theorem survivalPower (recover : ∀ h i j x, ‖step h i j x‖ = ‖x‖)
    (r : ℝ) (rate : ∀ h x, same (A h) (B h) x = r * ‖x‖ ^ 2)
    (n : ℕ) (h : H) (x : E) : noChange A B update step n h x = r ^ n * ‖x‖ ^ 2 := by
  induction n generalizing h x with
  | zero => simp [noChange]
  | succ n ih =>
    simp only [noChange, ih, recover]
    calc
      _ = r ^ n * same (A h) (B h) x := by unfold same; ring
      _ = _ := by rw [rate, pow_succ r n, mul_assoc]

theorem repeatedHalf (recover : ∀ h i j x, ‖step h i j x‖ = ‖x‖)
    (ha : ∀ h, A h * A h = 1) (sa : ∀ h, (A h).IsSymmetric)
    (hb : ∀ h, B h * B h = 1) (sb : ∀ h, (B h).IsSymmetric)
    (anti : ∀ h, B h * A h = -(A h * B h))
    (n : ℕ) (h : H) (x : E) :
    noChange A B update step n h x = (1/2 : ℝ) ^ n * ‖x‖ ^ 2 := by
  apply survivalPower A B update step recover
  intro i v
  linarith only [total (ha i) (sa i) (hb i) (sb i) v,
    anticommuting (ha i) (sa i) (hb i) (sb i) (anti i) v]

theorem repeatedCertain (recover : ∀ h i j x, ‖step h i j x‖ = ‖x‖)
    (ha : ∀ h, A h * A h = 1) (sa : ∀ h, (A h).IsSymmetric)
    (hb : ∀ h, B h * B h = 1) (sb : ∀ h, (B h).IsSymmetric)
    (comm : ∀ h, B h * A h = A h * B h)
    (n : ℕ) (h : H) (x : E) :
    noChange A B update step n h x = ‖x‖ ^ 2 := by
  have rate (i : H) (v : E) : same (A i) (B i) v = 1 * ‖v‖ ^ 2 := by
    linarith only [total (ha i) (sa i) (hb i) (sb i) v, commuting (ha i) (sa i) (comm i) v]
  simpa only [one_pow, one_mul] using survivalPower A B update step recover 1 rate n h x

/-- A common upper bound at every surviving branch gives the corresponding
upper bound at the root, without equal conditional probabilities. -/
theorem survivalBound (recover : ∀ h i j x, ‖step h i j x‖ = ‖x‖)
    (r : ℝ) (hr : 0 ≤ r) (rate : ∀ h x, same (A h) (B h) x ≤ r * ‖x‖ ^ 2)
    (n : ℕ) (h : H) (x : E) : noChange A B update step n h x ≤ r ^ n * ‖x‖ ^ 2 := by
  induction n generalizing h x with
  | zero => simp [noChange]
  | succ n ih =>
    rw [noChange]
    apply le_trans (add_le_add (add_le_add (add_le_add (ih _ _) (ih _ _)) (ih _ _)) (ih _ _))
    simp only [recover]
    calc
      _ = r ^ n * same (A h) (B h) x := by unfold same; ring
      _ ≤ r ^ n * (r * ‖x‖ ^ 2) := mul_le_mul_of_nonneg_left (rate h x) (pow_nonneg hr n)
      _ = _ := by rw [pow_succ r n, mul_assoc]

theorem nearHalf (recover : ∀ h i j x, ‖step h i j x‖ = ‖x‖)
    (ha : ∀ h, A h * A h = 1) (sa : ∀ h, (A h).IsSymmetric)
    (hb : ∀ h, B h * B h = 1) (sb : ∀ h, (B h).IsSymmetric)
    (δ : ℝ) (small : ∀ h x, ‖(B h * A h + A h * B h) x‖ ≤ δ * ‖x‖)
    (n : ℕ) (h : H) (x : E) :
    noChange A B update step n h x ≤ (1/2 + δ^2/8) ^ n * ‖x‖ ^ 2 := by
  apply survivalBound A B update step recover _ (by positivity)
  intro i v
  have hs := (sq_le_sq₀ (norm_nonneg _) ((norm_nonneg _).trans (small i v))).mpr (small i v)
  rw [mul_pow] at hs
  linarith only [hs, total (ha i) (sa i) (hb i) (sb i) v,
    deficit (ha i) (sa i) (hb i) (sb i) v]

end Repeated

end Witness397
#print axioms Witness397.plusValue
#print axioms Witness397.minusValue
#print axioms Witness397.twice
#print axioms Witness397.signSquare
#print axioms Witness397.plusMinus
#print axioms Witness397.minusPlus
#print axioms Witness397.mass
#print axioms Witness397.projectMinus
#print axioms Witness397.projectPlus
#print axioms Witness397.middleBranches
#print axioms Witness397.disagreement
#print axioms Witness397.total
#print axioms Witness397.commuting
#print axioms Witness397.anticommuting
#print axioms Witness397.deficit
#print axioms Witness397.zeroIff
#print axioms Witness397.halfIff
#print axioms Witness397.separateSigns
#print axioms Witness397.parityFlag
#print axioms Witness397.survivalPower
#print axioms Witness397.repeatedHalf
#print axioms Witness397.repeatedCertain
#print axioms Witness397.survivalBound
#print axioms Witness397.nearHalf
