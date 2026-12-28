import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Ring

/-!
R336. A finite oriented graph is specified by two endpoint maps.
The gradient is head potential minus tail potential. Harmonic here
means conservation of the weighted edge data at each vertex.
-/

namespace Power336
noncomputable section
open Finset

variable {V E : Type*}

def grad (tail head : E → V) (u : V → ℝ) (e : E) : ℝ :=
  u (head e) - u (tail e)

variable [Fintype E]

def energy (c j : E → ℝ) : ℝ := ∑ e, c e*(j e)^2

theorem nonneg {c : E → ℝ} (hc : ∀ e, 0 ≤ c e) (j : E → ℝ) :
    0 ≤ energy c j := sum_nonneg fun e _ => mul_nonneg (hc e) (sq_nonneg _)

theorem zero {c j : E → ℝ} (hc : ∀ e, 0 < c e) (h : energy c j = 0) :
    j = 0 := by
  have hp (e : E) (_ : e ∈ (univ : Finset E)) : 0 ≤ c e*(j e)^2 :=
    mul_nonneg (hc e).le (sq_nonneg _)
  funext e
  have he := (sum_eq_zero_iff_of_nonneg hp).mp h e (mem_univ e)
  exact sq_eq_zero_iff.mp ((mul_eq_zero.mp he).resolve_left (hc e).ne')

variable [Fintype V] [DecidableEq V]

def Harmonic (tail head : E → V) (c j : E → ℝ) : Prop :=
  ∀ v, (∑ e with head e = v, c e*j e) = ∑ e with tail e = v, c e*j e

/-- Group the same edge sum by its designated endpoint. -/
theorem regroup (f : E → V) (w : E → ℝ) (u : V → ℝ) :
    ∑ e, w e*u (f e) = ∑ v, (∑ e with f e = v, w e)*u v := by
  simp_rw [sum_filter, sum_mul, ite_mul, zero_mul]
  rw [sum_comm (s := (univ : Finset V))]
  simp

variable {tail head : E → V} {c j : E → ℝ}

theorem orthogonal (h : Harmonic tail head c j) (u : V → ℝ) :
    ∑ e, c e*j e*grad tail head u e = 0 := by
  simp only [grad,mul_sub,sum_sub_distrib]
  rw [regroup head (fun e => c e*j e) u, regroup tail (fun e => c e*j e) u]
  exact sub_eq_zero.mpr (sum_congr rfl fun v _ => congrArg (fun t => t*u v) (h v))

/-- The exact weighted least-squares identity holds even without
positivity. The comparison below uses nonnegative conductances. -/
theorem decomposition (h : Harmonic tail head c j) (u : V → ℝ) :
    energy c (j - grad tail head u) = energy c j + energy c (grad tail head u) := by
  unfold energy
  calc
    _ = ∑ e, (c e*(j e)^2 + c e*(grad tail head u e)^2 -
        2*(c e*j e*grad tail head u e)) := by
      apply sum_congr rfl
      intro e _
      rw [Pi.sub_apply]
      ring
    _ = _ := by rw [sum_sub_distrib,sum_add_distrib,← mul_sum,orthogonal h,mul_zero,sub_zero]

theorem lower (hc : ∀ e, 0 ≤ c e) (h : Harmonic tail head c j) (u : V → ℝ) :
    energy c j ≤ energy c (j - grad tail head u) := by
  rw [decomposition h]
  exact le_add_of_nonneg_right (nonneg hc _)

theorem equality (hc : ∀ e, 0 < c e) (h : Harmonic tail head c j) (u : V → ℝ) :
    energy c (j - grad tail head u) = energy c j ↔ grad tail head u = 0 := by
  rw [decomposition h]
  constructor
  · intro he
    exact zero hc (add_left_cancel (he.trans (add_zero _).symm))
  · intro he
    simp [he, energy]

/-- If the potential never gives a strictly opposite direction, it
must be flat along every edge carrying nonzero data. -/
theorem flatOnSupport (hc : ∀ e, 0 < c e) (h : Harmonic tail head c j) (u : V → ℝ)
    (aligned : ∀ e, 0 ≤ j e * grad tail head u e) :
    ∀ e, j e ≠ 0 → grad tail head u e = 0 := by
  have hp (e : E) (_ : e ∈ (univ : Finset E)) :
      0 ≤ c e*j e*grad tail head u e := by
    rw [mul_assoc]
    exact mul_nonneg (hc e).le (aligned e)
  intro e he
  have hz := (sum_eq_zero_iff_of_nonneg hp).mp (orthogonal h u) e (mem_univ e)
  exact (mul_eq_zero.mp hz).resolve_left (mul_ne_zero (hc e).ne' he)

theorem noStrictSigns (hc : ∀ e, 0 < c e) (h : Harmonic tail head c j)
    (hj : j ≠ 0) (u : V → ℝ) :
    ¬ ∀ e, j e ≠ 0 → 0 < j e * grad tail head u e := by
  intro hs
  have hp (e : E) : 0 ≤ j e * grad tail head u e := by
    by_cases he : j e = 0
    · simp [he]
    · exact (hs e he).le
  apply hj
  funext e
  change j e = 0
  by_contra he
  have ht := hs e he
  rw [flatOnSupport hc h u hp e he,mul_zero] at ht
  exact lt_irrefl _ ht

end

#print axioms nonneg
#print axioms zero
#print axioms regroup
#print axioms orthogonal
#print axioms decomposition
#print axioms lower
#print axioms equality
#print axioms flatOnSupport
#print axioms noStrictSigns

end Power336
