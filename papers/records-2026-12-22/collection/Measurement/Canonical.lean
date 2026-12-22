import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Canonical reconstruction with integer charges. T is the positive time extent.
All sums refer to the ensemble. No sample convergence or zero-temperature
limit is assumed.
-/

namespace Canonical
open Finset
noncomputable section

def weight (T : ℝ) (W : ℤ → ℝ) (h : ℝ) (q : ℤ) : ℝ :=
  Real.exp (T * h * q) * W q

def prob (T : ℝ) (W : ℤ → ℝ) (Z : ℝ → ℝ) (h : ℝ) (q : ℤ) : ℝ :=
  weight T W h q / Z h

def free (T : ℝ) (W : ℤ → ℝ) (q : ℤ) : ℝ := -Real.log (W q) / T

/-- Exact data at one chemical potential. W is the canonical partition function
indexed by charge. Z is the full partition function indexed by chemical potential. -/
structure Stage (T : ℝ) (W : ℤ → ℝ) (Z : ℝ → ℝ) (h μ : ℝ) : Prop where
  pos : 0 < Z h
  partition : HasSum (weight T W h) (Z h)
  mean : HasSum (fun q : ℤ => (q : ℝ) * prob T W Z h q) μ

variable {T a b μ ν : ℝ} {W : ℤ → ℝ} {Z : ℝ → ℝ}

theorem normalized (ha : Stage T W Z a μ) :
    HasSum (prob T W Z a) 1 := by
  unfold prob
  simpa only [div_self ha.pos.ne'] using ha.partition.div_const (Z a)

/-- The free-energy identity needs only the positive endpoint weights and totals. -/
theorem gap {q : ℤ} (hT : 0 < T) (wq : 0 < W q) (w0 : 0 < W 0)
    (za : 0 < Z a) (z0 : 0 < Z 0) :
    free T W q - free T W 0 =
    (T * a * q - Real.log (Z a / Z 0) -
      Real.log (prob T W Z a q / prob T W Z 0 0)) / T := by
  have pa : 0 < prob T W Z a q := div_pos (mul_pos (Real.exp_pos _) wq) za
  have p0 : prob T W Z 0 0 = W 0 / Z 0 := by simp [prob, weight]
  rw [Real.log_div pa.ne' (p0.symm ▸ (div_pos w0 z0).ne'), p0]
  unfold prob weight free
  rw [Real.log_div za.ne' z0.ne', Real.log_div (mul_pos (Real.exp_pos _) wq).ne' za.ne',
    Real.log_mul (Real.exp_pos _).ne' wq.ne', Real.log_exp, Real.log_div w0.ne' z0.ne']
  field_simp
  ring

/-- The exponential moment at one stage is the ratio to the next stage. -/
theorem ratio (ha : Stage T W Z a μ) (hb : Stage T W Z b ν) :
    HasSum (fun q : ℤ => prob T W Z a q * Real.exp (T * (b - a) * q)) (Z b / Z a) := by
  apply (hb.partition.div_const (Z a)).congr_fun
  intro q
  unfold prob weight
  rw [show T * b * (q : ℝ) = T * a * q + T * (b - a) * q by ring, Real.exp_add]
  have h := ha.pos
  field_simp

/-- Finite telescoping works for any sequence of positive partition values. -/
theorem telescope (z : ℕ → ℝ) (n : ℕ) (hz : ∀ i ≤ n, 0 < z i) :
    ∑ i ∈ range n, Real.log (z (i + 1) / z i) = Real.log (z n / z 0) := by
  rw [Real.log_div (hz n le_rfl).ne' (hz 0 (Nat.zero_le _)).ne',
    ← sum_range_sub (fun i => Real.log (z i)) n]
  apply sum_congr rfl
  intro i hi
  have hi' := mem_range.mp hi
  exact Real.log_div (hz _ hi').ne' (hz _ hi'.le).ne'

/-- Exponential dominance gives the lower endpoint bound without exchanging
a derivative and a countable sum. -/
theorem lower (hw : ∀ q, 0 ≤ W q) (ha : Stage T W Z a μ) (hb : Stage T W Z b ν) :
    T * (b - a) * μ ≤ Real.log (Z b / Z a) := by
  let t := T * (b - a)
  let L := Real.log (Z b / Z a)
  have hsum := ((ha.mean.mul_left t).sub ((normalized ha).mul_left L)).add (normalized ha)
  have hright := (ratio ha hb).div_const (Z b / Z a)
  have hle : t * μ - L * 1 + 1 ≤ (Z b / Z a) / (Z b / Z a) := by
    refine hasSum_le ?_ hsum hright
    intro q
    have hp : 0 ≤ prob T W Z a q :=
      div_nonneg (mul_nonneg (Real.exp_pos _).le (hw q)) ha.pos.le
    have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (t * q - L)) hp
    have hL : Real.exp L = Z b / Z a := Real.exp_log (div_pos hb.pos ha.pos)
    rw [Real.exp_sub, hL, ← mul_div_assoc] at h
    change t * ((q : ℝ) * prob T W Z a q) - L * prob T W Z a q + prob T W Z a q ≤
      prob T W Z a q * Real.exp (t * q) / (Z b / Z a)
    linarith only [h]
  rw [div_self (div_pos hb.pos ha.pos).ne'] at hle
  change t * μ ≤ L
  linarith only [hle]

theorem bracket (hw : ∀ q, 0 ≤ W q) (ha : Stage T W Z a μ) (hb : Stage T W Z b ν) :
    T * (b - a) * μ ≤ Real.log (Z b / Z a) ∧
    Real.log (Z b / Z a) ≤ T * (b - a) * ν := by
  refine ⟨lower hw ha hb, ?_⟩
  have rev := lower hw hb ha
  rw [Real.log_div ha.pos.ne' hb.pos.ne'] at rev
  rw [Real.log_div hb.pos.ne' ha.pos.ne']
  linarith only [rev]

/-- Endpoint sums enclose the full log ratio on any finite grid of stages. -/
theorem grid (hw : ∀ q, 0 ≤ W q) (h m : ℕ → ℝ) (n : ℕ)
    (stages : ∀ i ≤ n, Stage T W Z (h i) (m i)) :
    (∑ i ∈ range n, T * (h (i+1) - h i) * m i) ≤ Real.log (Z (h n) / Z (h 0)) ∧
    Real.log (Z (h n) / Z (h 0)) ≤ ∑ i ∈ range n, T * (h (i+1) - h i) * m (i+1) := by
  rw [← telescope (fun i => Z (h i)) n (fun i hi => (stages i hi).pos)]
  constructor
  · apply sum_le_sum
    intro i hi
    have hi' := mem_range.mp hi
    exact (bracket hw (stages i hi'.le) (stages (i+1) hi')).1
  · apply sum_le_sum
    intro i hi
    have hi' := mem_range.mp hi
    exact (bracket hw (stages i hi'.le) (stages (i+1) hi')).2

/-- The upper sum gives the lower free-energy endpoint because the
log partition ratio is subtracted. -/
theorem gap_interval {q : ℤ} (hT : 0 < T) (hw : ∀ j, 0 ≤ W j)
    (wq : 0 < W q) (w0 : 0 < W 0) (h m : ℕ → ℝ) (n : ℕ) (h0 : h 0 = 0)
    (stages : ∀ i ≤ n, Stage T W Z (h i) (m i)) :
    let base := T * h n * q - Real.log (prob T W Z (h n) q / prob T W Z 0 0)
    (base - ∑ i ∈ range n, T * (h (i+1) - h i) * m (i+1)) / T ≤ free T W q - free T W 0 ∧
    free T W q - free T W 0 ≤
      (base - ∑ i ∈ range n, T * (h (i+1) - h i) * m i) / T := by
  have hZ := (stages 0 (Nat.zero_le n)).pos
  have bounds := grid hw h m n stages
  rw [h0] at hZ bounds
  rw [gap hT wq w0 (stages n le_rfl).pos hZ]
  dsimp only
  constructor <;> apply div_le_div_of_nonneg_right _ hT.le <;> linarith [bounds.1, bounds.2]

end
end Canonical

#print axioms Canonical.normalized
#print axioms Canonical.gap
#print axioms Canonical.ratio
#print axioms Canonical.telescope
#print axioms Canonical.lower
#print axioms Canonical.bracket
#print axioms Canonical.grid
#print axioms Canonical.gap_interval
