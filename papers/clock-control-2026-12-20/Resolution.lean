import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/- A stream with fine update w'(x) = (w(x)+w(x+1))/2.
   One report every two ticks. u,v refer to alternating fine sites.
   All statements concern expected populations in the stated model. -/
noncomputable section
namespace Resolution
abbrev Field := ℕ → ℝ
def tick (w : Field) : Field := fun x => (w x + w (x+1))/2
def report (w : Field) : Field := fun x => (w (2*x) + w (2*x+1))/2
def advance (w : Field) : Field := tick (tick w)
def flux (w : Field) : Field := fun x => (3*w (2*x) + w (2*x+1))/8

/-- The exact coarse density evolves by a boundary current that depends
    on the split within each pair. -/
theorem coarse_balance (w : Field) (x : ℕ) :
    report (advance w) x - report w x = flux w (x+1) - flux w x := by
  simp only [advance, tick, report, flux, Nat.mul_add, Nat.mul_one]
  ring

/-- Two consecutive reports recover the exact next report on any input. -/
theorem two_reports (w : Field) (x : ℕ) :
    report (advance (advance w)) x =
    (report (advance w) x + report (advance w) (x+1))/2 -
    (report w x - 2*report w (x+1) + report w (x+2))/16 := by
  simp only [report, advance, tick, Nat.mul_add, Nat.mul_one]
  ring

def first (x : ℕ) : ℝ := if x % 4 = 0 ∨ x % 4 = 3 then 1 else 0
def second (x : ℕ) : ℝ := 1 - first x

/-- The two complete initial records agree. -/
theorem same_report : report first = report second := by
  funext x
  have h : 2*x % 4 = 0 ∨ 2*x % 4 = 2 := by omega
  rcases h with h|h
  · have h' : (2*x+1) % 4 = 1 := by omega
    norm_num [report,first,second,h,h']
  · have h' : (2*x+1) % 4 = 3 := by omega
    norm_num [report,first,second,h,h']

/-- Half a unit separates the next reports at the origin. -/
theorem split_report :
    report (advance first) 0 = 1/4 ∧ report (advance second) 0 = 3/4 := by
  norm_num [report,advance,tick,first,second]

/-- Even a predictor reading every group cannot work from one report. -/
theorem no_one_report :
    ¬ ∃ f : Field → ℝ, ∀ w, (∀ x, w x = 0 ∨ w x = 1) →
      f (report w) = report (advance w) 0 := by
  rintro ⟨f,h⟩
  have a := h first (by intro x; unfold first; split <;> simp)
  have b := h second (by intro x; unfold second first; split <;> norm_num)
  rw [same_report,b] at a
  linarith [split_report.1,split_report.2]

/-- A lower bound for an exponentially growing spatial profile propagates
    inside a finite triangle. Only the specified recurrence enters. -/
theorem propagate (C : ℕ → Field) (z : ℝ) (N : ℕ)
    (base : ∀ x, x ≤ N → z^x ≤ C 0 x)
    (law : ∀ t x, t+x < N → C (t+1) x = (C t x + C t (x+1))/2)
    (t x : ℕ) (within : t+x ≤ N) :
    ((1+z)/2)^t * z^x ≤ C t x := by
  induction t generalizing x with
  | zero =>
    simpa using base x (by omega)
  | succ t ih =>
    rw [law t x (by omega),pow_succ]
    have h := ih x (by omega)
    have k := ih (x+1) (by omega)
    rw [pow_succ] at k
    linarith only [h,k]

/-- Two fine ticks on spatial ratio two give 9/4. One re-used coarse
    tick on spatial ratio four gives 5/2. The gap is strict. -/
theorem rate_gap (z : ℝ) (hz : 1 < z) :
    ((1+z)/2)^2 < (1+z^2)/2 := by
  nlinarith [sq_pos_of_pos (sub_pos.mpr hz)]

/-- Concrete radius-one budget for a two-tick, two-site grouping.
    Windows of radius one about (1+2t,1+2x) on the fine exponential
    enforce the lower and upper bounds below. -/
theorem no_range_meter (C : ℕ → Field)
    (base : ∀ x, x ≤ 21 → (4:ℝ)^x ≤ C 0 x)
    (upper : C 21 0 ≤ 9*((9:ℝ)/4)^21)
    (law : ∀ t x, t+x < 21 → C (t+1) x = (C t x + C t (x+1))/2) :
    False := by
  have h := propagate C 4 21 base law 21 0 (by decide)
  have bad : ((1+(4:ℝ))/2)^21 * 4^0 ≤ 9*((9:ℝ)/4)^21 := h.trans upper
  norm_num at bad

/-- First block probability in terms of the post-rotation weights. -/
theorem first_effect (a b c d : ℝ) (mass : a+b+c+d = 1) :
    (a+3*b+3*c+d)/4 = 1/2 - (a-b-c+d)/4 := by
  linarith

/-- Adjoint of the two-step update on a four-site diagonal query. -/
def pull (a b c d : ℝ) : ℝ × ℝ × ℝ × ℝ :=
  ((a+2*d+c)/4,(b+2*a+d)/4,(c+2*b+a)/4,(d+2*c+b)/4)

theorem sign_cycle (s : ℝ) :
    pull s s (-s) (-s) = (-s/2,s/2,s/2,-s/2) ∧
    pull s (-s) (-s) s = (s/2,s/2,-s/2,-s/2) := by
  simp only [pull,Prod.mk.injEq]
  exact ⟨⟨by ring, by ring, by ring, by ring⟩,⟨by ring, by ring, by ring, by ring⟩⟩

/-- Cross entries cannot factor through one pair of coefficients. -/
theorem sector_conflict {K : Type} [_root_.Field K] [CharZero K] (u v b c : K)
    (h₁ : u*b = -1/2) (h₂ : v*b = 1/2)
    (h₃ : u*c = -1/4) (h₄ : v*c = -1/4) : False := by
  have h : (u*b)*(v*c) = (v*b)*(u*c) := by ring
  rw [h₁,h₂,h₃,h₄] at h
  norm_num at h

theorem classical_error (a b e : ℝ) (ha : 1-2*e ≤ a)
    (hb : 1/2-2*e ≤ b) (h : a^2+b^2 ≤ 1) :
    (3 - Real.sqrt 7)/8 ≤ e := by
  have r := Real.sq_sqrt (show (0:ℝ) ≤ 7 by norm_num)
  have u := Real.sqrt_nonneg 7
  by_contra! small
  have bpos : 0 < 1/2-2*e := by nlinarith
  have p := mul_self_le_mul_self (show 0 ≤ 1-2*e by linarith) ha
  have q := mul_self_le_mul_self (le_of_lt bpos) hb
  have s : Real.sqrt 7 < 3-8*e := by linarith
  have t := mul_self_lt_mul_self u s
  nlinarith only [p,q,h,t,r]

theorem threshold_on_circle :
    (1 - 2*((3-Real.sqrt 7)/8))^2 +
      (1/2 - 2*((3-Real.sqrt 7)/8))^2 = 1 := by
  nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 7 by norm_num)]

/-- Lower bound on the two-sector obstruction after normalizing
    the absolute values of a complex null vector to sum to one. -/
theorem rank_distance (u v : ℝ) (h : u+v = 1) :
    1/20 ≤ u^2/4 + v^2/16 := by
  rw [show v = 1-u by linarith]
  nlinarith [sq_nonneg (5*u-1)]

/-- The finite test's threshold violates the disk for a classical record. -/
theorem outside_disk (a b : ℝ) (ha : 23/25 ≤ a) (hb : 21/50 ≤ b) :
    1 < a^2 + b^2 := by
  nlinarith [mul_self_le_mul_self (show (0:ℝ) ≤ 23/25 by norm_num) ha,
    mul_self_le_mul_self (show (0:ℝ) ≤ 21/50 by norm_num) hb]

/-- Sufficient margin for excluding a bare qubit, using the direct
    triangular bound E + (1-r)/2 + s/r. -/
theorem rank_margin (E r s : ℝ) (he : E ≤ 2/25) (hr : 23/25 ≤ r)
    (hs : s ≤ 2/25) :
    E + (1-r)/2 + s/r < 1 / Real.sqrt 20 := by
  have rp : 0 < r := by linarith
  have w : s/r ≤ 2/23 := by rw [div_le_iff₀ rp]; linarith
  have h : (21:ℝ)/100 < 1/Real.sqrt 20 := by
    rw [lt_div_iff₀ (by positivity : 0 < Real.sqrt 20)]
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 20 by norm_num)]
  linarith

end Resolution
