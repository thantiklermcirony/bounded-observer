import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Counts
open Complex
open scoped ComplexConjugate InnerProductSpace
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def signed (M : E →ₗ[ℂ] E) (x y : E) (l : ℂ) : ℝ :=
  (inner ℂ (x + l • y) (M (x + l • y))).re

def reconstruct (q : ℂ → ℝ) : ℂ :=
  ⟨(q 1 - q (-1))/4, (q (-I) - q I)/4⟩

theorem quadratures (M : E →ₗ[ℂ] E) (x y : E)
    (sa : ∀ u v, inner ℂ (M u) v = inner ℂ u (M v)) :
    reconstruct (signed M x y) = inner ℂ x (M y) := by
  have h : inner ℂ y (M x) = conj (inner ℂ x (M y)) := by
    rw [inner_conj_symm, sa]
  unfold signed reconstruct
  apply Complex.ext <;> simp only [map_add, map_smul, inner_add_left, inner_add_right,
    inner_smul_right, inner_smul_left, h, Complex.add_re, Complex.add_im, Complex.mul_re,
    Complex.mul_im, Complex.neg_re, Complex.neg_im, Complex.conj_re, Complex.conj_im,
    Complex.I_re, Complex.I_im, Complex.one_re, Complex.one_im] <;> ring

theorem reference (M : E →ₗ[ℂ] E) (x y g : E) (hx : ‖x‖ ≤ 1)
    (sa : ∀ u v, inner ℂ (M u) v = inner ℂ u (M v))
    (iso : ∀ u, ‖M u‖ = ‖u‖) (inv : M (M g) = g) :
    ‖reconstruct (signed M x y) - inner ℂ x g‖ ≤ ‖y - M g‖ := by
  rw [quadratures M x y sa, ← inner_sub_right]
  calc
    _ ≤ ‖x‖ * ‖M y - g‖ := norm_inner_le_norm _ _
    _ ≤ 1 * ‖M y - g‖ := mul_le_mul_of_nonneg_right hx (norm_nonneg _)
    _ = _ := by rw [one_mul, ← iso (y-M g),map_sub,inv]

theorem weights (x y : E) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) :
    ‖x+y‖^2 + ‖x-y‖^2 = 4 := by
  have h := parallelogram_law_with_norm ℂ x y
  rw [hx,hy] at h
  linarith

def diff (a b p q : ℝ) : ℝ := (a*(2*p-1) - b*(2*q-1))/4

theorem stable {a b p q u v e : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b=4)
    (left : |p-u| ≤ e) (right : |q-v| ≤ e) :
    |diff a b p q - diff a b u v| ≤ 2*e := by
  have al := mul_le_mul_of_nonneg_left (abs_le.mp left).1 ha
  have au := mul_le_mul_of_nonneg_left (abs_le.mp left).2 ha
  have bl := mul_le_mul_of_nonneg_left (abs_le.mp right).1 hb
  have bu := mul_le_mul_of_nonneg_left (abs_le.mp right).2 hb
  have hs' := congrArg (fun x : ℝ => x*e) hs
  unfold diff
  apply abs_le.mpr
  constructor <;> nlinarith

theorem disk {z w : ℂ} {e : ℝ} (x : |z.re - w.re| ≤ 2*e)
    (y : |z.im - w.im| ≤ 2*e) :
    ‖z-w‖^2 ≤ 8*e^2 := by
  have a := pow_le_pow_left₀ (abs_nonneg _) x 2
  have b := pow_le_pow_left₀ (abs_nonneg _) y 2
  rw [sq_abs] at a b
  rw [← Complex.normSq_eq_norm_sq,Complex.normSq_apply,Complex.sub_re,Complex.sub_im]
  nlinarith

theorem flag {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b = 4) (p q : ℝ) :
    0 ≤ a/4 ∧ 0 ≤ b/4 ∧ a/4 + b/4 = 1 ∧
    2*((a/4)*p + (b/4)*(1-q))-1 = diff a b p q := by
  unfold diff
  refine ⟨by positivity, by positivity, by linarith, ?_⟩
  linarith

theorem block {p q δ : ℝ} (h : δ ≤ |(2*p-1)-(2*q-1)|) :
    δ/2 ≤ |p-q| := by
  rw [show 2*p-1-(2*q-1)=2*(p-q) by ring, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)] at h
  linarith

end
end Counts

#print axioms Counts.quadratures
#print axioms Counts.reference
#print axioms Counts.weights
#print axioms Counts.stable
#print axioms Counts.disk
#print axioms Counts.flag
#print axioms Counts.block
