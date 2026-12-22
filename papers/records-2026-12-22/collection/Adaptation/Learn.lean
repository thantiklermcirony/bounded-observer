import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A three-component memory with prescribed rotations and binary signs.
The pulse schedule and angle are inputs. No propagation model is assumed.
-/

namespace Learn
noncomputable section

inductive Sign where
  | plus | minus

def val : Sign → ℝ
  | .plus => 1
  | .minus => -1

def flip : Sign → Sign
  | .plus => .minus
  | .minus => .plus

structure State where
  a : ℝ
  b : ℝ
  c : ℝ

abbrev Example := Sign × Sign

def memory (θ : ℝ) : State := ⟨Real.cos θ, Real.sin θ, 0⟩
def size (v : State) : ℝ := v.a ^ 2 + v.b ^ 2 + v.c ^ 2
def cue (x : Sign) (v : State) : State := ⟨v.a, -val x * v.c, val x * v.b⟩
def label (δ : ℝ) (y : Sign) (v : State) : State :=
  ⟨Real.cos δ * v.a - val y * Real.sin δ * v.c, v.b,
   val y * Real.sin δ * v.a + Real.cos δ * v.c⟩
def step (δ : ℝ) (v : State) (e : Example) : State :=
  cue (flip e.1) (label δ e.2 (cue e.1 v))
def weight (e : Example) : ℝ := val e.1 * val e.2
def total (es : List Example) : ℝ := (es.map weight).sum
def train (δ θ : ℝ) (es : List Example) : State := es.foldl (step δ) (memory θ)
def answer (δ θ : ℝ) (es : List Example) (z : Sign) : ℝ := (cue z (train δ θ es)).c

theorem unit_memory (θ : ℝ) : size (memory θ) = 1 := by
  simp [size, memory, add_comm]

/-- Neither pulse changes squared length, even off the prepared circle. -/
theorem rotations (x : Sign) (δ : ℝ) (v : State) :
    size (cue x v) = size v ∧ size (label δ x v) = size v := by
  constructor
  · cases x <;> simp [cue, val, size] <;> ring
  · have h := congrArg (fun t : ℝ => t * (v.a ^ 2 + v.c ^ 2)) (Real.sin_sq_add_cos_sq δ)
    cases x <;> dsimp only [label, val, size] <;> linarith only [h]

/-- Conjugation of the label rotation adds exactly x y δ. -/
theorem update (δ θ : ℝ) (e : Example) :
    step δ (memory θ) e = memory (θ + weight e * δ) := by
  rcases e with ⟨x, y⟩
  cases x <;> cases y <;>
    simp [step, memory, cue, label, flip, val, weight, Real.sin_add, Real.cos_add] <;>
    constructor <;> ring

/-- The fold is over the actual three-pulse updates. -/
theorem accumulated (δ θ : ℝ) (es : List Example) :
    train δ θ es = memory (θ + δ * total es) := by
  induction es generalizing θ with
  | nil => simp [train, total]
  | cons e es ih =>
    unfold train at *
    rw [List.foldl_cons, update, ih]
    simp only [total, List.map_cons, List.sum_cons]
    congr 1
    ring

theorem readout (δ θ : ℝ) (es : List Example) (z : Sign) :
    answer δ θ es z = val z * Real.sin (θ + δ * total es) := by
  rw [answer, accumulated]
  rfl

/-- Permuting complete examples leaves the answer unchanged. -/
theorem order_invariant {es fs : List Example} (h : es.Perm fs) (δ θ : ℝ) (z : Sign) :
    answer δ θ es z = answer δ θ fs z := by
  rw [readout, readout, total, total, (h.map weight).sum_eq]

/-- From the neutral state, flipping every label reverses the response. -/
theorem label_control (δ : ℝ) (es : List Example) (z : Sign) :
    answer δ 0 (es.map (fun e => (e.1, flip e.2))) z = -answer δ 0 es z := by
  have rev : total (es.map (fun e => (e.1, flip e.2))) = -total es := by
    induction es with
    | nil => simp [total]
    | cons e es ih =>
      have neg : val (flip e.2) = -val e.2 := by cases e.2 <;> simp [flip, val]
      unfold total at *
      simp only [List.map_cons, List.sum_cons, ih]
      unfold weight
      rw [neg]
      ring
  rw [readout, readout, rev, zero_add, zero_add, mul_neg, Real.sin_neg, mul_neg]

theorem magnitude (es : List Example) : |total es| ≤ (es.length : ℝ) := by
  induction es with
  | nil => simp [total]
  | cons e es ih =>
    have hw : |weight e| = 1 := by
      rcases e with ⟨x, y⟩
      cases x <;> cases y <;> simp [weight, val]
    have add : total (e :: es) = weight e + total es := rfl
    rw [add, List.length_cons, Nat.cast_add, Nat.cast_one]
    exact (abs_add_le _ _).trans (by linarith)

/-- A sufficient no-wrap bound for nonzero association. The sign of the
answer equals the query sign times the sign of the training sum. -/
theorem reliable {δ : ℝ} {es : List Example} (hd : 0 < δ)
    (bound : δ * es.length < Real.pi) (hn : total es ≠ 0) (z : Sign) :
    0 < (val z * total es) * answer δ 0 es z := by
  have small := (mul_le_mul_of_nonneg_left (magnitude es) hd.le).trans_lt bound
  have pos : 0 < total es * Real.sin (δ * total es) := by
    rcases lt_or_gt_of_ne hn with h | h
    · rw [abs_of_neg h, mul_neg] at small
      have hs := Real.sin_pos_of_pos_of_lt_pi
        (neg_pos.mpr (mul_neg_of_pos_of_neg hd h)) small
      rw [Real.sin_neg] at hs
      exact mul_pos_of_neg_of_neg h (neg_pos.mp hs)
    · rw [abs_of_pos h] at small
      exact mul_pos h (Real.sin_pos_of_pos_of_lt_pi (mul_pos hd h) small)
  rw [readout, zero_add]
  cases z <;> simpa [val] using pos

/-- Exact squared loss on a separate test list. A balanced test sum of zero
leaves the blank loss plus a nonnegative cost, regardless of training fit. -/
theorem test_loss (δ θ : ℝ) (trainSet testSet : List Example) :
    (testSet.map (fun e => (val e.2 - answer δ θ trainSet e.1) ^ 2)).sum =
      testSet.length * (1 + Real.sin (θ + δ * total trainSet) ^ 2) -
      2 * Real.sin (θ + δ * total trainSet) * total testSet := by
  induction testSet with
  | nil => simp [total]
  | cons e es ih =>
    have add : total (e :: es) = weight e + total es := rfl
    rw [List.map_cons, List.sum_cons, ih, add, readout, List.length_cons,
      Nat.cast_add, Nat.cast_one]
    rcases e with ⟨x, y⟩
    cases x <;> cases y <;> dsimp only [val, weight] <;> ring

/-- Each batch has one of each cue and one of each label. Changing their
pairing alone is enough to produce maximal opposite answers to the same query. -/
theorem pairing_control :
    answer (Real.pi / 4) 0 [(.plus, .plus), (.minus, .minus)] .plus = 1 ∧
    answer (Real.pi / 4) 0 [(.plus, .minus), (.minus, .plus)] .plus = -1 := by
  constructor
  · rw [readout]
    have h : total [(.plus, .plus), (.minus, .minus)] = 2 := by
      simp [total, weight, val]; ring
    rw [h, zero_add, show Real.pi / 4 * 2 = Real.pi / 2 by ring, Real.sin_pi_div_two]
    simp [val]
  · rw [readout]
    have h : total [(.plus, .minus), (.minus, .plus)] = -2 := by
      simp [total, weight, val]; ring
    rw [h, zero_add, show Real.pi / 4 * -2 = -(Real.pi / 2) by ring,
      Real.sin_neg, Real.sin_pi_div_two]
    simp [val]

/-- Three matching examples can give the wrong sign outside the safe range. -/
theorem wrap_failure :
    answer (Real.pi / 2) 0 [(.plus, .plus), (.plus, .plus), (.plus, .plus)] .plus = -1 := by
  rw [readout]
  have h : total [(.plus, .plus), (.plus, .plus), (.plus, .plus)] = 3 := by
    simp [total, weight, val]; ring
  rw [h, zero_add, show Real.pi / 2 * 3 = Real.pi / 2 + Real.pi by ring]
  simp [val]

end
end Learn

#print axioms Learn.unit_memory
#print axioms Learn.rotations
#print axioms Learn.update
#print axioms Learn.accumulated
#print axioms Learn.readout
#print axioms Learn.order_invariant
#print axioms Learn.label_control
#print axioms Learn.magnitude
#print axioms Learn.reliable
#print axioms Learn.test_loss
#print axioms Learn.pairing_control
#print axioms Learn.wrap_failure
