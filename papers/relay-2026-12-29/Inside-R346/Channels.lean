import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R346. Stationary two-level block, occupation readout and intervention work.

H = [[0, 2], [2, δ]]. The initial real symmetric block has diagonal a,b
and coherence c. The block may carry less than unit mass. The assumed
propagator rows omit a common phase. Stationarity is the single commutation
condition 2*(a-b) = -δ*c. Dephasing and parity reversal replace c by 0 and
-c respectively, before propagation. A positive transfer is a loss in the
first outcome and an equal gain in the second.
-/

namespace Channels346

open Complex
open scoped ComplexConjugate

noncomputable section

/-- Real part of the quadratic form for a row (u,v). -/
def mass (u v : ℂ) (a b k : ℝ) : ℝ :=
  (u * (a : ℂ) * conj u + u * (k : ℂ) * conj v +
   v * (k : ℂ) * conj u + v * (b : ℂ) * conj v).re

def first (δ x y a b k : ℝ) : ℝ :=
  mass ⟨x, δ*y/2⟩ ⟨0, -2*y⟩ a b k

def second (δ x y a b k : ℝ) : ℝ :=
  mass ⟨0, -2*y⟩ ⟨x, -δ*y/2⟩ a b k

/-- Trace of H times a real symmetric block with second diagonal b. -/
def energy (δ b k : ℝ) : ℝ := 2*k + (2*k + δ*b)

def work (δ b c k : ℝ) : ℝ := energy δ b k - energy δ b c

variable {δ x y a b c : ℝ}

theorem row_one (h : x^2 + (4 + δ^2/4)*y^2 = 1) (a b k : ℝ) :
    first δ x y a b k = a - 4*y^2*(a-b) - 2*δ*y^2*k := by
  unfold first mass
  simp only [add_re, mul_re, mul_im, conj_re, conj_im, ofReal_re, ofReal_im]
  linear_combination a * h

theorem row_two (h : x^2 + (4 + δ^2/4)*y^2 = 1) (a b k : ℝ) :
    second δ x y a b k = b + 4*y^2*(a-b) + 2*δ*y^2*k := by
  unfold second mass
  simp only [add_re, mul_re, mul_im, conj_re, conj_im, ofReal_re, ofReal_im]
  linear_combination b * h

theorem total (h : x^2 + (4 + δ^2/4)*y^2 = 1) (a b k : ℝ) :
    first δ x y a b k + second δ x y a b k = a+b := by
  rw [row_one h, row_two h]
  ring

theorem interference (h : x^2 + (4 + δ^2/4)*y^2 = 1) (a b k : ℝ) :
    first δ x y a b k - first δ x y a b 0 = -2*δ*y^2*k := by
  rw [row_one h, row_one h]
  ring

theorem unchanged (h : x^2 + (4 + δ^2/4)*y^2 = 1) (s : 2*(a-b) = -δ*c) :
    first δ x y a b c = a ∧ second δ x y a b c = b := by
  rw [row_one h, row_two h]
  constructor
  · linear_combination (-2*y^2) * s
  · linear_combination (2*y^2) * s

theorem dephase (h : x^2 + (4 + δ^2/4)*y^2 = 1) (a b : ℝ) :
    a - first δ x y a b 0 = 4*y^2*(a-b) ∧
    second δ x y a b 0 - b = 4*y^2*(a-b) := by
  rw [row_one h, row_two h]
  constructor <;> ring

theorem flip (h : x^2 + (4 + δ^2/4)*y^2 = 1) (s : 2*(a-b) = -δ*c) :
    a - first δ x y a b (-c) = 8*y^2*(a-b) ∧
    second δ x y a b (-c) - b = 8*y^2*(a-b) := by
  rw [row_one h, row_two h]
  constructor <;> linear_combination (-2*y^2) * s

theorem double_transfer (h : x^2 + (4 + δ^2/4)*y^2 = 1) (s : 2*(a-b) = -δ*c) :
    a - first δ x y a b (-c) = 2 * (a - first δ x y a b 0) := by
  rw [(flip h s).1, (dephase h a b).1]
  ring

theorem dephase_work (δ b c : ℝ) : work δ b c 0 = -4*c := by
  unfold work energy
  ring

theorem flip_work (δ b c : ℝ) : work δ b c (-c) = -8*c := by
  unfold work energy
  ring

/-- Exact cross-multiplied relation, including zero work. Only the
coherence changes. The diagonal populations are held fixed. -/
theorem readout_work (h : x^2 + (4 + δ^2/4)*y^2 = 1) (s : 2*(a-b) = -δ*c)
    (k : ℝ) :
    a - first δ x y a b k = δ*y^2/2 * work δ b c k := by
  rw [row_one h]
  unfold work energy
  linear_combination (2*y^2) * s

theorem ratio (h : x^2 + (4 + δ^2/4)*y^2 = 1) (s : 2*(a-b) = -δ*c)
    {k : ℝ} (w : work δ b c k ≠ 0) :
    (a - first δ x y a b k) / work δ b c k = δ*y^2/2 :=
  (div_eq_iff w).mpr (readout_work h s k)

end

end Channels346

#print axioms Channels346.row_one
#print axioms Channels346.row_two
#print axioms Channels346.total
#print axioms Channels346.interference
#print axioms Channels346.unchanged
#print axioms Channels346.dephase
#print axioms Channels346.flip
#print axioms Channels346.double_transfer
#print axioms Channels346.dephase_work
#print axioms Channels346.flip_work
#print axioms Channels346.readout_work
#print axioms Channels346.ratio
