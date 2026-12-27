import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record250
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

open Finset
open scoped Matrix

section covariance
variable {H V : Type} [Fintype H] [DecidableEq H] [Fintype V]
variable (B : ℕ → Matrix H V ℂ) (G : ℕ → Matrix H H ℂ)

def pending : ℕ → Matrix H H ℂ
  | 0 => 0
  | j+1 => B j * (B j)ᴴ + G j * pending j * (G j)ᴴ

def flight : ℕ → Matrix H H ℂ
  | 0 => 1
  | j+1 => G j * flight j

/-- Sum over all injection times, retaining only branches still hidden. -/
theorem survival (rows : ∀ j, B j * (B j)ᴴ + G j * (G j)ᴴ = 1) (n : ℕ) :
    pending B G n = 1 - flight G n * (flight G n)ᴴ := by
  induction n with
  | zero => simp [pending,flight]
  | succ j ih =>
    rw [pending,flight,ih, Matrix.mul_sub, Matrix.mul_one, Matrix.sub_mul, ← add_sub_assoc,
        rows, Matrix.conjTranspose_mul]
    simp only [Matrix.mul_assoc]

theorem surviving_trace (rows : ∀ j, B j * (B j)ᴴ + G j * (G j)ᴴ = 1) (n : ℕ) :
    (pending B G n).trace.re =
    (Fintype.card H : ℝ) - (flight G n * (flight G n)ᴴ).trace.re := by
  rw [survival B G rows, trace_sub, trace_one]
  simp

theorem capacity_bound (rows : ∀ j, B j * (B j)ᴴ + G j * (G j)ᴴ = 1)
    (n : ℕ) (q r : ℝ) (book : (n:ℝ) * Fintype.card V * (q-r) = (pending B G n).trace.re) :
    (n:ℝ) * Fintype.card V * (q-r) ≤ Fintype.card H := by
  rw [book,surviving_trace B G rows]
  apply sub_le_self
  simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Complex.re_sum, Complex.mul_re, Complex.star_def,
    Complex.conj_re, Complex.conj_im]
  apply sum_nonneg
  intro i _
  apply sum_nonneg
  intro k _
  nlinarith [sq_nonneg ((flight G n i k).re),sq_nonneg ((flight G n i k).im)]
end covariance

def f (u : ℝ) := 1 - Real.exp (-u)

theorem tangent (u v : ℝ) :
    f u - f v ≤ Real.exp (-v) * (u-v) := by
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (v-u))
    (Real.exp_pos (-v)).le
  rw [← Real.exp_add, show -v + (v-u) = -u by ring] at h
  unfold f
  linarith

/-- Summation by parts. Only strict changes of weight need prefix data. -/
theorem weighted (w z : ℕ → ℝ) (n : ℕ) (inc : Monotone w)
    (gate : ∀ k < n, w k < w (k+1) → 0 ≤ ∑ i ∈ range (k+1), z i) :
    ∑ i ∈ range n, w i * z i ≤ w n * ∑ i ∈ range n, z i := by
  induction n with
  | zero => simp
  | succ j ih =>
    have prev := ih (fun k hk => gate k (by omega))
    have h : w j * ∑ i ∈ range (j+1), z i ≤ w (j+1) * ∑ i ∈ range (j+1), z i := by
      rcases (inc (Nat.le_succ j)).eq_or_lt with e|e
      · rw [e]
      · exact mul_le_mul_of_nonneg_right e.le (gate j (by omega) e)
    apply le_trans _ h
    rw [sum_range_succ, sum_range_succ, mul_add]
    exact add_le_add_left prev _

/-- The candidate y can have a long constant tail. Majorization is only
    required where y drops, and both totals must agree. -/
theorem flat_bound (x y : ℕ → ℝ) (D : ℕ) (sorted : Antitone y)
    (total : ∑ i ∈ range D, x i = ∑ i ∈ range D, y i)
    (major : ∀ k < D, y (k+1) < y k →
       ∑ i ∈ range (k+1), y i ≤ ∑ i ∈ range (k+1), x i) :
    ∑ i ∈ range D, f (x i) ≤ ∑ i ∈ range D, f (y i) := by
  have w := weighted (fun i => Real.exp (-y i)) (fun i => x i-y i) D
    (fun _ _ h => Real.exp_le_exp.mpr (neg_le_neg (sorted h)))
    (by
      intro k hk h
      rw [sum_sub_distrib]
      exact sub_nonneg.mpr (major k hk (neg_lt_neg_iff.mp (Real.exp_lt_exp.mp h))))
  rw [sum_sub_distrib,total,sub_self,mul_zero] at w
  apply sub_nonpos.mp
  rw [← sum_sub_distrib]
  exact le_trans (sum_le_sum (fun i _ => tangent (x i) (y i))) w

theorem return_floor (x y : ℕ → ℝ) (D : ℕ) (sorted : Antitone y)
    (total : ∑ i ∈ range D, x i = ∑ i ∈ range D, y i)
    (major : ∀ k < D, y (k+1) < y k →
       ∑ i ∈ range (k+1), y i ≤ ∑ i ∈ range (k+1), x i)
    (loss R N : ℝ) (Npos : 0<N)
    (balance : N*R = loss - ∑ i ∈ range D, f (x i)) :
    (loss - ∑ i ∈ range D, f (y i)) / N ≤ R := by
  rw [div_le_iff₀ Npos,mul_comm R, balance]
  exact sub_le_sub_left (flat_bound x y D sorted total major) _

/-- For a two-stage loss a*b is forced when both occupy the same one-dimensional slot. -/
theorem same_axis (a b : ℝ) : f a + f b - f (a+b) = f a * f b := by
  unfold f
  rw [neg_add,Real.exp_add]
  ring

theorem strict_overlap (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    f (a+b) < f a + f b := by
  apply sub_pos.mp
  rw [same_axis]
  exact mul_pos (sub_pos.mpr (Real.exp_lt_one_iff.mpr (by linarith)))
    (sub_pos.mpr (Real.exp_lt_one_iff.mpr (by linarith)))

theorem reset_budget (N d r q : ℝ) (pos : 0<N)
    (cap : N * (q-r) ≤ d) : q - d/N ≤ r := by
  rw [sub_le_comm,le_div_iff₀ pos,mul_comm]
  exact cap

theorem no_click_test (m : ℕ) (p p₀ α : ℝ)
    (pmax : p ≤ 1) (floor : p₀ ≤ p) (reject : (1-p₀)^m ≤ α) :
    (1-p)^m ≤ α :=
  le_trans (pow_le_pow_left₀ (sub_nonneg.mpr pmax) (by linarith) m) reject

/-- A site rotation is norm preserving for all inputs. -/
theorem rotation (a b u v : ℝ) (unit : a^2+b^2=1) :
    (a*u-b*v)^2 + (b*u+a*v)^2 = u^2+v^2 := by
  linear_combination (u^2+v^2) * unit

theorem programmed_null (a b t : ℝ) : (a/t)*b-(b/t)*a = 0 := by ring

theorem paired_axes (p q : ℝ) : (p+q)^2+(p-q)^2=2*p^2+2*q^2 := by ring

theorem cosine_pair (j : ℝ) (hj : 1<j) :
    (j/(2*j-1))*((2*j-1)/(4*j))=1/4 ∧
    ((j-1)/(2*j-1))*((2*(j-1)+1)/(4*(j-1)))=1/4 := by
  have a : 2*j-1 ≠ 0 := by linarith
  have b : j-1 ≠ 0 := by linarith
  have c : j ≠ 0 := by linarith
  constructor <;> rw [div_mul_div_comm,div_eq_div_iff (by exact mul_ne_zero a (by linarith)) (by norm_num)] <;> ring

/-- Each of the two overlap weights of a two-mode device occurs twice. -/
theorem two_modes (p q a b : ℝ) (ha : 0≤a) (rows : a+b=1) :
    2*p*q ≤ a*p^2 + 2*b*p*q + a*q^2 := by
  have t := mul_nonneg ha (sq_nonneg (p-q))
  rw [show b=1-a by linarith]
  nlinarith

/-- Two planes in three dimensions. t is the sum of their squared overlaps. -/
theorem one_extra (p q a b c d : ℝ) (hp : 0≤p) (hq : p≤q)
    (hb : 0≤b) (hc : 0≤c) (hd : 0≤d) (t : 1≤a+b+c+d) :
    p^2 ≤ a*p^2+b*p*q+c*q*p+d*q^2 := by
  have pq : 0 ≤ p*q-p^2 := by nlinarith
  have qq : 0 ≤ q^2-p^2 := by nlinarith
  have u := mul_nonneg (sub_nonneg.mpr t) (sq_nonneg p)
  nlinarith [mul_nonneg hb pq,mul_nonneg hc pq,mul_nonneg hd qq]

/-- Sorted low and high escape weights of the clipped two-site step. -/
theorem two_site_value (p q : ℝ)
    (lo : p=(5-Real.sqrt 5)/8) (hi : q=(5+Real.sqrt 5)/8) :
    2*p*q/4=5/32 := by
  rw [lo,hi]
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ)≤5)]

theorem calibrated_test (r L eps eta obs : ℝ) (η : 0 ≤ eta)
    (detector : eta*r ≤ obs) (model : L-eps ≤ r) :
    eta*(L-eps) ≤ obs :=
  le_trans (mul_le_mul_of_nonneg_left model η) detector

/-- Geometric-sum cancellation controls the coherent zero bin. -/
theorem geometric (z : ℂ) (hz : ‖z‖ = 1) (m : ℕ) :
    ‖∑ j ∈ range m, z^j‖ * ‖z-1‖ ≤ 2 := by
  rw [← norm_mul,geom_sum_mul]
  have h := norm_sub_le (z^m) (1:ℂ)
  rw [norm_pow,hz,one_pow,norm_one] at h
  linarith

theorem coherent_tail (M r u : ℝ) (hm : 0<M) (hr : 0<r)
    (geom : u*(2*Real.sqrt r) ≤ 2) (hu : 0≤u) :
    (u/M)^2 ≤ 1/(M^2*r) := by
  have aux : u*Real.sqrt r ≤ 1 := by linarith
  have h2 : (u*Real.sqrt r)^2 ≤ (1:ℝ)^2 := by
    exact pow_le_pow_left₀ (by positivity) aux 2
  rw [mul_pow,Real.sq_sqrt hr.le,one_pow] at h2
  rw [div_pow,div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left h2 (sq_nonneg M)]

theorem coherent_reject (M r L : ℝ)
    (hr : L ≤ r) (design : 20 ≤ M^2*L) : 1/(M^2*r) ≤ 1/20 := by
  have h : 20 ≤ M^2*r := le_trans design (mul_le_mul_of_nonneg_left hr (sq_nonneg _))
  exact one_div_le_one_div_of_le (by norm_num) h

end

#print axioms survival
#print axioms surviving_trace
#print axioms capacity_bound
#print axioms tangent
#print axioms weighted
#print axioms flat_bound
#print axioms return_floor
#print axioms same_axis
#print axioms strict_overlap
#print axioms reset_budget
#print axioms no_click_test
#print axioms rotation
#print axioms programmed_null
#print axioms paired_axes
#print axioms cosine_pair
#print axioms two_modes
#print axioms one_extra
#print axioms two_site_value
#print axioms calibrated_test
#print axioms geometric
#print axioms coherent_tail
#print axioms coherent_reject
end Record250
