import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Delay
noncomputable section
open Finset

variable {M S E : Type*}

/- The finite table is on joint modes, including memory and any apparatus.
   No uniformity over the supported transitions themselves is required. -/
structure Closed [Fintype M] (p : M → M → ℝ) : Prop where
  pos : ∀ i j, 0 ≤ p i j
  rows : ∀ i, ∑ j, p i j = 1
  cols : ∀ j, ∑ i, p i j = 1

def variance [Fintype M] (p : M → M → ℝ) (H : M → ℝ) :=
  ∑ i, ∑ j, p i j * (H i - H j)^2

def mean [Fintype M] (p : M → M → ℝ) (H : M → ℝ) :=
  (∑ i, ∑ j, p i j * (H i - H j)) / (Fintype.card M : ℝ)

abbrev Support (p : M → M → ℝ) := {x : M × M // 0 < p x.1 x.2}

def change (p : M → M → ℝ) (K : M → S → ℝ) (x : Support p) (s : S) :=
  K x.val.1 s - K x.val.2 s

theorem noShift [Fintype M] {p : M → M → ℝ} (closed : Closed p) (H : M → ℝ) :
    ∑ i, ∑ j, p i j * (H i - H j) = 0 := by
  simp only [mul_sub, sum_sub_distrib]
  have left (i : M) : ∑ j, p i j * H i = H i := by
    rw [← sum_mul, closed.rows, one_mul]
  have right (j : M) : ∑ i, p i j * H j = H j := by
    rw [← sum_mul, closed.cols, one_mul]
  simp_rw [left]
  rw [sum_comm (f := fun i j => p i j * H j)]
  simp_rw [right]
  exact sub_self _

theorem meanZero [Fintype M] {p : M → M → ℝ} (closed : Closed p) (H : M → ℝ) :
    mean p H = 0 := by
  rw [mean,noShift closed,zero_div]

theorem centered [Fintype M] {p : M → M → ℝ} (closed : Closed p) (H : M → ℝ) :
    ∑ i, ∑ j, p i j * (H i - H j - mean p H)^2 = variance p H := by
  simp only [meanZero closed,sub_zero,variance]

theorem pointBound [Fintype M] {p : M → M → ℝ} (closed : Closed p) (H : M → ℝ)
    (i j : M) : p i j * (H i - H j)^2 ≤ variance p H := by
  have pos (a b : M) := mul_nonneg (closed.pos a b) (sq_nonneg (H a - H b))
  apply le_trans (single_le_sum (f := fun k => p i k * (H i - H k)^2)
    (fun k _ => pos i k) (mem_univ j))
  exact single_le_sum (f := fun l => ∑ k, p l k * (H l - H k)^2)
    (fun l _ => sum_nonneg (fun k _ => pos l k)) (mem_univ i)

theorem noChange [Fintype M] {p : M → M → ℝ} (closed : Closed p) (H : M → ℝ)
    (zero : variance p H = 0) (i j : M) (seen : 0 < p i j) : H i = H j := by
  have a := pointBound closed H i j
  rw [zero] at a
  by_contra bad
  exact (mul_pos seen (sq_pos_of_ne_zero (sub_ne_zero.mpr bad))).not_ge a

theorem balanced [Fintype M] [Fintype S] {p : M → M → ℝ} (closed : Closed p)
    (K : M → S → ℝ)
    (zero : variance p (fun i => ∑ s, K i s) = 0) :
    ∀ x : Support p, ∑ s, change p K x s = 0 := by
  intro x
  unfold change
  rw [sum_sub_distrib]
  exact sub_eq_zero.mpr (noChange closed _ zero _ _ x.property)

/- An edge needs only two possibly active sectors, a and b, with a genuinely
   nonzero change at one endpoint. Opposite signed changes follow from balance.
   Edges can be traversed either way. Other rows may have many-body changes. -/
def Pair (e : E → S → ℝ) (a b : S) : Prop :=
  ∃ x, a ≠ b ∧ e x a ≠ 0 ∧ ∀ s, s ≠ a → s ≠ b → e x s = 0

inductive Path (e : E → S → ℝ) : S → S → Prop where
  | stay (a : S) : Path e a a
  | step {a b c : S} : Path e a b → (Pair e b c ∨ Pair e c b) → Path e a c

theorem edgeEqual [Fintype S] (e : E → S → ℝ) (balance : ∀ x, ∑ s, e x s = 0)
    (f : S → ℝ) (kill : ∀ x, ∑ s, e x s * f s = 0) (a b : S) (edge : Pair e a b) :
    f a = f b := by
  classical
  obtain ⟨x,ne,active,others⟩ := edge
  have reduce (g : S → ℝ) (hz : ∀ s, s ≠ a → s ≠ b → g s = 0) :
      ∑ s, g s = g a + g b := by
    have sub : ({a,b} : Finset S) ⊆ univ := subset_univ _
    rw [← sum_subset sub, sum_pair ne]
    intro s _ out
    simp only [mem_insert,mem_singleton,not_or] at out
    exact hz s out.1 out.2
  have u := balance x
  have v := kill x
  rw [reduce (e x) others] at u
  rw [reduce (fun s => e x s * f s) (by
    intro s ha hb
    rw [others s ha hb,zero_mul])] at v
  apply mul_left_cancel₀ active
  linarith only [v,congrArg (fun t => t*f b) u]

/- Conclusion is definitionally Energy.Spans e from Energy.lean. -/
theorem connectedRank [Fintype S] (e : E → S → ℝ) (balance : ∀ x, ∑ s, e x s = 0)
    (connected : ∀ a b, Path e a b) :
    ∀ f : S → ℝ, (∀ x, ∑ s, e x s * f s = 0) → ∀ a b, f a = f b := by
  intro f kill a b
  have path := connected a b
  induction path with
  | stay => rfl
  | step _ edge ih =>
    apply ih.trans
    rcases edge with forward|back
    · exact edgeEqual e balance f kill _ _ forward
    · exact (edgeEqual e balance f kill _ _ back).symm

theorem closedRank [Fintype M] [Fintype S] {p : M → M → ℝ} (closed : Closed p)
    (K : M → S → ℝ)
    (zero : variance p (fun i => ∑ s, K i s) = 0)
    (connected : ∀ a b, Path (change p K) a b) :
    (∀ x : Support p, ∑ s, change p K x s = 0) ∧
    (∀ f : S → ℝ, (∀ x, ∑ s, change p K x s * f s = 0) → ∀ a b, f a = f b) := by
  have bal := balanced closed K zero
  exact ⟨bal,connectedRank _ bal connected⟩

open Matrix
def weights (U : Matrix M M ℂ) (i j : M) := ‖U i j‖^2

theorem squareEntry (z : ℂ) : (z * star z).re = ‖z‖^2 := by
  change (z * (starRingEnd ℂ) z).re = _
  rw [Complex.mul_conj, Complex.ofReal_re, Complex.normSq_eq_norm_sq]

theorem unitaryTable [Fintype M] [DecidableEq M] (U : Matrix M M ℂ)
    (left : U * Uᴴ = 1) (right : Uᴴ * U = 1) : Closed (weights U) := by
  refine ⟨fun i j => sq_nonneg _, ?_, ?_⟩
  · intro i
    have r := congrArg (fun Z : Matrix M M ℂ => (Z i i).re) left
    simp only [Matrix.mul_apply,conjTranspose_apply,Complex.re_sum,squareEntry,
      Matrix.one_apply_eq,Complex.one_re] at r
    exact r
  · intro i
    have r := congrArg (fun Z : Matrix M M ℂ => (Z i i).re) right
    have g (z : ℂ) : (star z * z).re = ‖z‖^2 := by rw [mul_comm,squareEntry]
    simp only [Matrix.mul_apply,conjTranspose_apply,Complex.re_sum,g,
      Matrix.one_apply_eq,Complex.one_re] at r
    exact r

def cost [Fintype M] (A : Matrix M M ℂ) := (Aᴴ * A).trace.re

theorem costSum [Fintype M] (A : Matrix M M ℂ) : cost A = ∑ i, ∑ j, ‖A i j‖^2 := by
  unfold cost
  rw [Matrix.trace_mul_comm]
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply,conjTranspose_apply,
    Complex.re_sum,squareEntry]

/- D can be the phase table of a delay or the diagonal generator. -/
theorem diagonalCost [Fintype M] [DecidableEq M] (U : Matrix M M ℂ) (D : M → ℂ) :
    cost (diagonal D * U - U * diagonal D) =
      ∑ i, ∑ j, weights U i j * ‖D i - D j‖^2 := by
  rw [costSum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [Matrix.sub_apply, diagonal_mul, mul_diagonal,mul_comm (D i),
    ← mul_sub,norm_mul,mul_pow]
  rfl

theorem generatorCost [Fintype M] [DecidableEq M] (U : Matrix M M ℂ) (H : M → ℝ) :
    let D : Matrix M M ℂ := diagonal (fun i => (H i : ℂ))
    cost (D * U - U * D) = variance (weights U) H := by
  dsimp only
  rw [diagonalCost]
  simp only [variance,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs,sq_abs]

theorem closedMemory [Fintype M] [DecidableEq M] [Fintype S] (U : Matrix M M ℂ)
    (left : U * Uᴴ = 1) (right : Uᴴ * U = 1) (K : M → S → ℝ)
    (zero : let D : Matrix M M ℂ := diagonal (fun i => ((∑ s, K i s : ℝ) : ℂ))
            cost (D * U - U * D) = 0)
    (connected : ∀ a b, Path (change (weights U) K) a b) :
    (∀ x, ∑ s, change (weights U) K x s = 0) ∧
    (∀ f : S → ℝ, (∀ x, ∑ s, change (weights U) K x s * f s = 0) → ∀ a b, f a = f b) := by
  exact closedRank (unitaryTable U left right) K
    ((generatorCost U (fun i => ∑ s, K i s)).symm.trans zero) connected

/- A phase-free perfect return may give a common change, even if its value
   is unknown. On a closed full table such a common change must vanish. -/
theorem commonChange [Fintype M] {p : M → M → ℝ} (closed : Closed p) (H : M → ℝ)
    (same : ∀ i j k l, 0 < p i j → 0 < p k l → H i - H j = H k - H l)
    (i j : M) (seen : 0 < p i j) : H i = H j := by
  let _ : Nonempty M := ⟨i⟩
  have fixed (k l : M) : p k l * (H k - H l) = p k l * (H i - H j) := by
    rcases (closed.pos k l).eq_or_lt with eq|lt
    · rw [← eq,zero_mul,zero_mul]
    · rw [same k l i j lt seen]
  have row (k : M) : ∑ l, p k l * (H k - H l) = H i - H j := by
    simp_rw [fixed k]
    rw [← sum_mul, closed.rows, one_mul]
  have z := noShift closed H
  simp_rw [row] at z
  rw [sum_const,card_univ,nsmul_eq_mul] at z
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left (by exact_mod_cast (Fintype.card_pos (α := M)).ne'))

theorem phaseFree [Fintype M] [DecidableEq M] (U : Matrix M M ℂ)
    (left : U * Uᴴ = 1) (right : Uᴴ * U = 1) (D : M → ℂ) (z : ℂ) (H : M → ℝ)
    (perfect : diagonal D * U = z • (U * diagonal D))
    (unfolded : ∀ i j k l, D i = z * D j → D k = z * D l → H i - H j = H k - H l) :
    ∀ i j, 0 < weights U i j → H i = H j := by
  have pair (i j : M) (pos : 0 < weights U i j) : D i = z * D j := by
    have ne : U i j ≠ 0 := by
      intro eq
      simp [weights,eq] at pos
    have eq := congrArg (fun A : Matrix M M ℂ => A i j) perfect
    simp only [diagonal_mul,Matrix.smul_apply,smul_eq_mul,mul_diagonal] at eq
    apply mul_right_cancel₀ ne
    rw [eq,mul_assoc,mul_comm (D j)]
  exact commonChange (unitaryTable U left right) H
    (fun i j k l a b => unfolded i j k l (pair i j a) (pair k l b))

end
end Delay

#print axioms Delay.noShift
#print axioms Delay.meanZero
#print axioms Delay.centered
#print axioms Delay.pointBound
#print axioms Delay.noChange
#print axioms Delay.balanced
#print axioms Delay.edgeEqual
#print axioms Delay.connectedRank
#print axioms Delay.closedRank
#print axioms Delay.squareEntry
#print axioms Delay.unitaryTable
#print axioms Delay.costSum
#print axioms Delay.diagonalCost
#print axioms Delay.generatorCost
#print axioms Delay.closedMemory
#print axioms Delay.commonChange
#print axioms Delay.phaseFree
