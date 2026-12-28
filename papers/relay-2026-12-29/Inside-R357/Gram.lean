import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Four stationary unit vectors and the disk of possible third moments.
The first moment is real in the chosen phase convention.  Projection
is scaled by the positive determinant of the middle two vectors, so
the algebra does not divide by a small determinant or a residual norm.
No dimension, completeness, or surjectivity assumption is needed.
-/

namespace Gram357
noncomputable section
open scoped ComplexConjugate

def L (a : ℝ) := 1 - a^2
def B (a : ℝ) (b : ℂ) := b - (a : ℂ)^2
def δ (a : ℝ) (b : ℂ) := (L a)^2 - ‖B a b‖^2

def disk (a : ℝ) (b c : ℂ) : Prop :=
  0 ≤ δ a b ∧
    ‖(L a : ℂ)*c - (a : ℂ)*((a : ℂ)^2*(L a : ℂ) +
      2*(L a : ℂ)*B a b - (B a b)^2)‖ ≤ δ a b

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {x y z : E} {a : ℝ} {b c : ℂ}

theorem self_one (n : ‖x‖ = 1) : inner ℂ x x = 1 := by
  rw [inner_self_eq_norm_sq_to_K, n]
  simp

theorem real_switch (h : inner ℂ x y = (a : ℂ)) : inner ℂ y x = (a : ℂ) := by
  rw [← inner_conj_symm, h, Complex.conj_ofReal]

theorem delta_conj (a : ℝ) (b : ℂ) : δ a (conj b) = δ a b := by
  have e : B a (conj b) = conj (B a b) := by
    rw [B, B, map_sub, map_pow, Complex.conj_ofReal]
  rw [δ, δ, e, Complex.norm_conj]

/-- Here b is the inner product of z with x, in that order. -/
def residual (x y z : E) (a : ℝ) (b : ℂ) : E :=
  (L a : ℂ) • (x - (a : ℂ) • y) - B a b • (z - (a : ℂ) • y)

theorem orthogonal (ny : ‖y‖ = 1) (nz : ‖z‖ = 1)
    (hyx : inner ℂ y x = (a : ℂ)) (hzy : inner ℂ z y = (a : ℂ))
    (hzx : inner ℂ z x = b) :
    inner ℂ y (residual x y z a b) = 0 ∧
    inner ℂ z (residual x y z a b) = 0 := by
  constructor
  · simp only [residual, inner_sub_right, inner_smul_right, hyx, self_one ny, real_switch hzy]
    ring
  · simp only [residual, inner_sub_right, inner_smul_right, hzx, hzy, self_one nz, L, B,
      Complex.ofReal_sub, Complex.ofReal_one, Complex.ofReal_pow]
    ring

theorem remove_middle (x : E) (a : ℝ) (b : ℂ) {w : E}
    (hy : inner ℂ y w = 0) (hz : inner ℂ z w = 0) :
    inner ℂ (residual x y z a b) w = (L a : ℂ) * inner ℂ x w := by
  simp only [residual, inner_sub_left, inner_smul_left, Complex.conj_ofReal, hy, hz]
  ring

theorem residual_sq (nx : ‖x‖ = 1) (ny : ‖y‖ = 1) (nz : ‖z‖ = 1)
    (hyx : inner ℂ y x = (a : ℂ)) (hzy : inner ℂ z y = (a : ℂ))
    (hzx : inner ℂ z x = b) :
    ‖residual x y z a b‖^2 = L a * δ a b := by
  obtain ⟨ey,ez⟩ := orthogonal ny nz hyx hzy hzx
  have hxz : inner ℂ x z = conj b := by rw [← inner_conj_symm, hzx]
  have e : inner ℂ x (residual x y z a b) = (δ a b : ℂ) := by
    rw [δ, Complex.ofReal_sub, Complex.ofReal_pow, Complex.ofReal_pow,
      ← Complex.conj_mul']
    simp only [residual, inner_sub_right, inner_smul_right, self_one nx,
      real_switch hyx, hxz, L, B, map_sub, map_pow, Complex.conj_ofReal,
      Complex.ofReal_sub, Complex.ofReal_one, Complex.ofReal_pow]
    ring
  have w := remove_middle x a b ey ez
  rw [e, inner_self_eq_norm_sq_to_K] at w
  apply Complex.ofReal_inj.mp
  rw [Complex.ofReal_pow, Complex.ofReal_mul]
  exact w

variable {v₀ v₁ v₂ v₃ : E}

/-- The two scaled orthogonal residuals have the same squared norm.
    Cauchy-Schwarz gives the closed disk, including its zero-radius case. -/
theorem projection
    (n₀ : ‖v₀‖ = 1) (n₁ : ‖v₁‖ = 1) (n₂ : ‖v₂‖ = 1) (n₃ : ‖v₃‖ = 1)
    (h01 : inner ℂ v₀ v₁ = (a : ℂ)) (h12 : inner ℂ v₁ v₂ = (a : ℂ))
    (h23 : inner ℂ v₂ v₃ = (a : ℂ)) (h02 : inner ℂ v₀ v₂ = b)
    (h13 : inner ℂ v₁ v₃ = b) (h03 : inner ℂ v₀ v₃ = c)
    (pos : 0 < L a) : disk a b c := by
  let u := residual v₀ v₁ v₂ a (conj b)
  let w := residual v₃ v₂ v₁ a b
  have h20 : inner ℂ v₂ v₀ = conj b := by rw [← inner_conj_symm, h02]
  have su : ‖u‖^2 = L a * δ a b := by
    rw [← delta_conj a b]
    exact residual_sq n₀ n₁ n₂ (real_switch h01) (real_switch h12) h20
  have sw : ‖w‖^2 = L a * δ a b := residual_sq n₃ n₂ n₁ h23 h12 h13
  obtain ⟨ew₂,ew₁⟩ := orthogonal n₂ n₁ h23 h12 h13
  have pair : inner ℂ u w =
      (L a : ℂ)*((L a : ℂ)*c - (a : ℂ)*((a : ℂ)^2*(L a : ℂ) +
        2*(L a : ℂ)*B a b - (B a b)^2)) := by
    rw [show inner ℂ u w = (L a : ℂ) * inner ℂ v₀ w from
      remove_middle v₀ a (conj b) ew₁ ew₂]
    simp only [w, residual, inner_sub_right, inner_smul_right, h03, h02, h01, B, L,
      Complex.ofReal_sub, Complex.ofReal_one, Complex.ofReal_pow]
    ring
  constructor
  · exact nonneg_of_mul_nonneg_right (sw ▸ sq_nonneg ‖w‖) pos
  · have cs := norm_inner_le_norm (𝕜 := ℂ) u w
    rw [pair, norm_mul, Complex.norm_real, Real.norm_of_nonneg pos.le] at cs
    apply (mul_le_mul_iff_right₀ pos).mp
    exact cs.trans (by nlinarith [sq_nonneg (‖u‖ - ‖w‖)])

/-- Stationarity follows from one iterated complex linear isometry. -/
theorem orbit (U : E →ₗᵢ[ℂ] E) {v : E} (n : ‖v‖ = 1)
    (h : inner ℂ v (U v) = (a : ℂ)) (pos : 0 < L a) :
    disk a (inner ℂ v (U (U v))) (inner ℂ v (U (U (U v)))) := by
  have n₁ := (U.norm_map v).trans n
  have n₂ := (U.norm_map (U v)).trans n₁
  have n₃ := (U.norm_map (U (U v))).trans n₂
  have h12 := (U.inner_map_map v (U v)).trans h
  have h23 := (U.inner_map_map (U v) (U (U v))).trans h12
  exact projection n n₁ n₂ n₃ h h12 h23 rfl (U.inner_map_map v (U (U v))) rfl pos

end
end Gram357

#print axioms Gram357.self_one
#print axioms Gram357.real_switch
#print axioms Gram357.delta_conj
#print axioms Gram357.orthogonal
#print axioms Gram357.remove_middle
#print axioms Gram357.residual_sq
#print axioms Gram357.projection
#print axioms Gram357.orbit
