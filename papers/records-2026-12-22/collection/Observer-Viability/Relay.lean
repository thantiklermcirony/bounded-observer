import FromInside.FromTheLaw

/-! A conditional finite signalling test. The area path and the optimality
hypothesis are extra physical inputs. They are not fields of Edges. -/
namespace Relay
open InsideKernel
open Reconstruction Balls Matrix Finset FromTheLaw

abbrev Web := Directions (rooms cap) (left cap)
variable {D : Web}

noncomputable def due (B : Edges D) (x : Place) (m : Mover D x) :=
  B.wide ^ 4 * (edge (B.draw x m) (seenBy m.motion (D.leaves x)) -
    2 * room (B.draw x m) (seenBy m.motion (D.leaves x)))

noncomputable def risk (d A : ℝ → ℝ) (r : ℝ) (t : ℝ) :=
  d t * Real.exp (-r * A t)

theorem extremum {d A : ℝ → ℝ} {r a : ℝ} (hd : DifferentiableAt ℝ d 0)
    (ha : HasDerivAt A a 0) (h : IsLocalMin (risk d A r) 0) :
    HasDerivAt d (d 0 * r * a) 0 := by
  have h0 := h.hasDerivAt_eq_zero
    (hd.hasDerivAt.mul (ha.const_mul (-r)).exp)
  have hp := Real.exp_pos (-r * A 0)
  apply hd.hasDerivAt.congr_deriv
  apply mul_right_cancel₀ hp.ne'
  change deriv d 0 * Real.exp (-r * A 0) + d 0 *
    (Real.exp (-r * A 0) * (-r * a)) = 0 at h0
  linear_combination h0

theorem two_relays {d A : ℝ → ℝ} {r a : ℝ} (hd : DifferentiableAt ℝ d 0)
    (ha : HasDerivAt A a 0) (h0 : d 0 ≠ 0) (hr : r ≠ 0)
    (h : IsLocalMin (risk d A r) 0)
    (h2 : IsLocalMin (risk d A (2*r)) 0) : a = 0 := by
  have e := (extremum hd ha h).unique (extremum hd ha h2)
  apply mul_left_cancel₀ (mul_ne_zero h0 hr)
  linear_combination -e

theorem reference (s : ∀ x, Mover D x → ℝ) (x : Place) (m : Mover D x) :
    (fill s).doubt 0 x m = 2/3 * Real.log 2 := by
  have w0 : (fill s).ways x m (0 : Fin 2) = 1 := by
    change (trace (1 : Matrix (Fin 1) (Fin 1) ℂ)).re = 1
    simp
  have w1 : (fill s).ways x m (1 : Fin 2) = 2 := by
    change (trace (1 : Matrix (Fin 2) (Fin 2) ℂ)).re = 2
    simp
  have w : (fill s).whole x m = 3 := by
    change (trace (1 : Matrix (Fin 3) (Fin 3) ℂ)).re = 3
    simp
  change ∑ i : Fin 2, (fill s).chance 0 x m i *
    Real.log ((fill s).ways x m i) = _
  have c : (fill s).chance 0 x m (1 : Fin 2) =
      (fill s).ways x m (1 : Fin 2) / (fill s).whole x m :=
    chance_at_rest (rooms_are_lawful cap) (fill s) x m (1 : Fin 2)
  rw [Fin.sum_univ_two, w0, w1, Real.log_one, mul_zero, zero_add, c, w1, w]

def Protected (s : ∀ x, Mover D x → ℝ) (r : ℝ) : Prop :=
  ∀ x m, ∃ A : ℝ → ℝ, HasDerivAt A (due (fill s) x m) 0 ∧
    IsLocalMin (risk (fun t => (fill s).doubt t x m) A r) 0

theorem agreement (s : ∀ x, Mover D x → ℝ) {r : ℝ} (h : Protected s r) :
    TwoRulersAgree (fill s) (2/3 * Real.log 2 * r) := by
  intro x m
  obtain ⟨A,ha,hm⟩ := h x m
  have k := extremum (fill_doubt s x m).differentiableAt ha hm
  rw [reference] at k
  exact k

theorem gravity (s : ∀ x, Mover D x → ℝ) {r : ℝ} (hr : 0 < r)
    (h : Protected s r) (enough : Enough D) :
    ∃! T, ClocksRead (fill s) T ∧ ∀ x, Matrix.of (ein (D.leaves x)) =
      (8 * Real.pi * (1 / (4 * (2/3 * Real.log 2 * r)))) • T x := by
  have hlog := Real.log_pos one_lt_two
  exact (gravity_and_one_table (rooms_are_lawful cap) (fill s)
    (by positivity : 0 < 2/3 * Real.log 2 * r) enough).mp (agreement s h)

#print axioms extremum
#print axioms two_relays
#print axioms reference
#print axioms gravity
end Relay
