import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace LawPaths
open InsideKernel.Reconstruction
noncomputable section

abbrev M := Matrix (Fin 2) (Fin 2) ℂ

theorem all_counts : Law (Matrix.trace : M → ℂ) := by
  exact (⟨MonoidHom.id _, fun _ => rfl⟩ : QuantumWeb M 2).law

def phase (a : ℝ) : ℂ := Complex.exp (a * Complex.I)

def shift (a b : ℝ) : M := !![phase a, 0; 0, phase b]

def mark : M := !![1/2, 1/2; 1/2, 1/2]

theorem phase_add (a b : ℝ) : phase (a+b) = phase a * phase b := by
  simp [phase, add_mul, Complex.exp_add]

theorem shift_add (a b c d : ℝ) : shift a b * shift c d = shift (a+c) (b+d) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [shift, Matrix.mul_apply, Fin.sum_univ_two, phase_add]

theorem phase_zero : phase 0 = 1 := by simp [phase]

theorem phase_star (a : ℝ) : star (phase a) = phase (-a) := by
  simp [phase, ← Complex.exp_conj]

theorem shift_star (a b : ℝ) : star (shift a b) = shift (-a) (-b) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [shift, Matrix.star_apply, phase_star]

theorem shift_same : shift 0 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [shift, phase_zero]

theorem shift_unitary (a b : ℝ) : star (shift a b) * shift a b = 1 := by
  rw [shift_star, shift_add, neg_add_cancel, neg_add_cancel, shift_same]

theorem one_mark : mark * mark = mark ∧ star mark = mark ∧ mark.trace = 1 := by
  refine ⟨?_,?_,?_⟩
  · ext i j
    fin_cases i <;> fin_cases j <;> norm_num [mark, Matrix.mul_apply, Fin.sum_univ_two]
  · ext i j
    fin_cases i <;> fin_cases j <;> simp [mark, Matrix.star_apply]
  · norm_num [mark, Matrix.trace, Matrix.diag_apply, Fin.sum_univ_two]

/-- A closed trace with a one-dimensional filter at input and output. -/
def read (a b : ℝ) : ℂ :=
  Matrix.trace (mark * star (shift a b) * mark * shift a b)

theorem read_exp (a b : ℝ) :
    read a b = (2 + phase (a-b) + phase (b-a))/4 := by
  have ha : phase (-a) * phase a = 1 := by rw [← phase_add, neg_add_cancel, phase_zero]
  have hb : phase (-b) * phase b = 1 := by rw [← phase_add, neg_add_cancel, phase_zero]
  unfold read
  rw [shift_star]
  simp [Matrix.trace, Matrix.diag_apply, Fin.sum_univ_two, mark, shift,
    sub_eq_add_neg, phase_add]
  linear_combination ha / 4 + hb / 4

theorem read_cos (a b : ℝ) : read a b = ((1 + Real.cos (a-b)) / 2 : ℝ) := by
  rw [read_exp, show b-a = -(a-b) by ring]
  generalize (a-b) = t
  have h : phase t + phase (-t) = 2*(Real.cos t : ℂ) := by
    unfold phase
    rw [Complex.exp_mul_I, Complex.exp_mul_I, Complex.ofReal_neg,
      Complex.sin_neg, Complex.cos_neg, Complex.ofReal_cos]
    ring
  rw [add_assoc, h]
  push_cast
  ring

theorem read_sin (a b : ℝ) : read (a-Real.pi/2) b = ((1 + Real.sin (a-b)) / 2 : ℝ) := by
  rw [read_cos, show a-Real.pi/2-b = a-b-Real.pi/2 by ring, Real.cos_sub_pi_div_two]

/-- Integrated local rate of the nonzero opening example of MoversAgree.
d is the common step, t and x are the two coordinates at the edge origin,
and y is the signed velocity. The half-carrier factor is already included. -/
def flight (d t x y : ℝ) : ℝ :=
  (-(y^4)/4*(t^2*d+t*d^2+d^3/3) + y^3*(t*x*d+(x+t*y)*d^2/2+y*d^3/3))/2

def early (d s : ℝ) : ℝ :=
  flight d 0 0 s + flight d 0 0 (-s) +
  flight d (2*d) (-(s*d)) s + flight d (2*d) (s*d) (-s)

def late (d s : ℝ) : ℝ :=
  flight d d 0 s + flight d d 0 (-s) +
  flight d d (-(s*d)) s + flight d d (s*d) (-s)

theorem relative (d s : ℝ) : early d s - late d s = -(3/2)*d^3*s^4 := by
  unfold early late flight
  ring

theorem wide (d s g : ℝ) : read (g*early d s) (g*late d s) =
    ((1 + Real.cos (g * (-(3/2)*d^3*s^4))) / 2 : ℝ) := by
  rw [read_cos, ← mul_sub, relative]

theorem same : read 0 0 = 1 := by rw [read_cos]; norm_num

theorem different :
    read ((2*Real.pi/3)*early 1 1) ((2*Real.pi/3)*late 1 1) = 0 := by
  rw [wide, show (2*Real.pi/3)*(-(3/2)*(1:ℝ)^3*1^4) = -Real.pi by ring]
  norm_num [Real.cos_neg, Real.cos_pi]

theorem four_shifts (a b : ℝ) : shift a b ^ 4 = shift (4*a) (4*b) := by
  rw [pow_succ, pow_succ, sq, shift_add, shift_add, shift_add,
    show a+a+a+a = 4*a by ring, show b+b+b+b = 4*b by ring]

theorem finite_split :
    let g := 8*Real.pi/3
    read (g*early 1 1) (g*late 1 1) = 1 ∧
      read (4*g*early 1 (1/2)) (4*g*late 1 (1/2)) = 0 := by
  dsimp
  constructor
  · rw [wide, show 8*Real.pi/3*(-(3/2)*(1:ℝ)^3*1^4) =
      -(2*Real.pi+2*Real.pi) by ring]
    rw [Real.cos_neg, Real.cos_add_two_pi, Real.cos_two_pi]
    norm_num
  · rw [wide, show 4*(8*Real.pi/3)*(-(3/2)*(1:ℝ)^3*(1/2)^4) =
      -Real.pi by ring]
    norm_num [Real.cos_neg, Real.cos_pi]

/-- A translated pair of experiments. The common input and output legs
cancel in comparing the histories, and the waits have zero rate. -/
def shiftedDifference (d s t x : ℝ) : ℝ :=
  (flight d t x s + flight d t x (-s) +
   flight d (t+2*d) (x-s*d) s + flight d (t+2*d) (x+s*d) (-s)) -
  (flight d (t+d) x s + flight d (t+d) x (-s) +
   flight d (t+d) (x-s*d) s + flight d (t+d) (x+s*d) (-s))

theorem translated (d s t x : ℝ) :
    shiftedDifference d s t x = -(3/2)*d^3*s^4 := by
  unfold shiftedDifference flight
  ring


theorem proportional_reads (a b c d : ℝ) (h : a-b=4*(c-d)) :
    read a b = read (4*c) (4*d) := by
  rw [read_cos, read_cos, h, mul_sub]

/-- No pair of phases with the constant-field ratio can reproduce the
two exact binary return probabilities of the example, even modulo turns. -/
theorem no_fit (a b c d : ℝ) (h : a-b=4*(c-d)) :
    ¬ (read a b = 1 ∧ read (4*c) (4*d) = 0) := by
  rintro ⟨h₁,h₂⟩
  have e := proportional_reads a b c d h
  rw [h₁,h₂] at e
  exact one_ne_zero e

/-- Matching finite averages over translated offsets in either order.
The field need not be constant. Each profile has its own weights. -/
theorem finite_means {V : Type*} [AddCommMonoid V] {m n : ℕ}
    (w : Fin m → ℝ) (z : Fin n → ℝ) (a : Fin m → V) (b : Fin n → V)
    (R : V → ℝ) (x : V) :
    (∑ i, w i * ∑ j, z j * R (x + a i + b j)) =
    (∑ j, z j * ∑ i, w i * R (x + b j + a i)) := by
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  rw [add_right_comm x (a i) (b j), mul_left_comm]

/-- Bounds supplied by the common-mean identity or by the explicit
profiles, followed by the cubic sine error and a systematic allowance. -/
theorem matched_margin (small large sys : ℝ)
    (hs : small ≤ (1/2)^3/6) (hl : -large ≤ (1/2)^3/6)
    (hb : sys ≤ 3/100) : small - large + sys ≤ 1/5-12/100 := by
  linarith

theorem wider_margin (small large sys : ℝ)
    (hs : -(1/8)^3/6 ≤ small + 1/8) (hl : large + 1/2 ≤ (1/2)^3/6)
    (hb : -(3/100) ≤ sys) : 1/5+12/100 ≤ small - large + sys := by
  linarith

end
end LawPaths
