import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
R336. From two local rates to a sum of measured triangle areas.

All three arguments of area are squared lengths. The square root is
total on the reals in Lean. For actual triangles the Heron identity
and nonnegative area identify this expression with geometric area.
The reference area and the local rate model are hypotheses.
-/

namespace Speed336
noncomputable section
open Real

def reading (p hi hf x y : ℝ) : ℝ := p * √((hf*y)/(hi*x))

variable {M N : ℝ}

/-- Local masses cancel even when they vary with the edge. -/
theorem edge {mi mf c : ℝ} (p : ℝ) (hM : 0 < M) (hN : 0 < N)
    (hi : 0 < mi) (hf : 0 < mf) (hc : 0 < c) :
    reading p (mi/M) (mf/N) (c/mi) (1/(c*mf)) = (p/c) * √(M/N) := by
  have hr : (mf/N * (1/(c*mf))) / (mi/M * (c/mi)) = (M/N) / c^2 := by
    field_simp
  rw [reading, hr, Real.sqrt_div (div_nonneg hM.le hN.le), Real.sqrt_sq hc.le]
  ring

/-- Exchange the two records and the product loses its scale. -/
theorem paired (p : ℝ) {hi hf x y : ℝ} (hi' : 0 < hi) (hf' : 0 < hf)
    (hx : 0 < x) (hy : 0 < y) :
    reading p hi hf x y * reading p hf hi y x = p^2 := by
  have h := Real.sqrt_pos.2 (div_pos (mul_pos hf' hy) (mul_pos hi' hx))
  unfold reading
  rw [← inv_div (hf*y) (hi*x), Real.sqrt_inv]
  field_simp

def heron (a b c : ℝ) : ℝ := 2*(a*b + b*c + c*a) - a^2 - b^2 - c^2

def area (a b c : ℝ) : ℝ := √(heron a b c) / 4

theorem area_eq {a b c A : ℝ} (hA : 0 ≤ A) (h : 16*A^2 = heron a b c) :
    area a b c = A := by
  have he : heron a b c = (4*A)^2 := by rw [← h]; ring
  rw [area, he, Real.sqrt_sq (mul_nonneg (by norm_num) hA)]
  ring

theorem heron_scale (s a b c : ℝ) :
    heron (s*a) (s*b) (s*c) = s^2 * heron a b c := by
  unfold heron
  ring

theorem area_scale {s : ℝ} (hs : 0 ≤ s) (a b c : ℝ) :
    area (s*a) (s*b) (s*c) = s * area a b c := by
  unfold area
  rw [heron_scale, Real.sqrt_mul (sq_nonneg s), Real.sqrt_sq hs]
  ring

variable {E F : Type*} [Fintype F]

def total (tri : F → E × E × E) (q : E → ℝ) : ℝ :=
  ∑ f, area (q (tri f).1) (q (tri f).2.1) (q (tri f).2.2)

theorem total_scale (tri : F → E × E × E) {s : ℝ} (hs : 0 ≤ s)
    {q q' : E → ℝ} (hq : ∀ e, q' e = s * q e) :
    total tri q' = s * total tri q := by
  unfold total
  simp only [hq, area_scale hs, Finset.mul_sum]

variable {detG : ℝ}

theorem speed_sq {s : ℝ} (hM : 0 < M) (hN : 0 < N) (hG : 0 < detG)
    (hs : s = √(M/N) * (1 / √detG)) : s^2 = M / (N*detG) := by
  rw [hs, mul_pow, div_pow, Real.sq_sqrt (div_nonneg hM.le hN.le),
      Real.sq_sqrt hG.le]
  ring

/-- The finite sum from actual readings. The reference area condition
is where the geometric input enters the calculation. -/
theorem speed (tri : F → E × E × E) (p c mi mf : E → ℝ)
    (hM : 0 < M) (hN : 0 < N) (hG : 0 < detG) (hi : ∀ e, 0 < mi e)
    (hf : ∀ e, 0 < mf e) (hc : ∀ e, 0 < c e)
    (href : total tri (fun e => p e / c e) = 1 / √detG) :
    let q := fun e => reading (p e) (mi e/M) (mf e/N) (c e/mi e) (1/(c e*mf e))
    total tri q = √(M/N) * (1 / √detG) ∧ (total tri q)^2 = M / (N*detG) := by
  intro q
  have he : ∀ e, q e = √(M/N) * (p e/c e) := by
    intro e
    exact (edge (p e) hM hN (hi e) (hf e) (hc e)).trans (mul_comm _ _)
  have ht := total_scale tri (Real.sqrt_nonneg _) he
  rw [href] at ht
  exact ⟨ht, speed_sq hM hN hG ht⟩

end

#print axioms edge
#print axioms paired
#print axioms area_eq
#print axioms heron_scale
#print axioms area_scale
#print axioms total_scale
#print axioms speed_sq
#print axioms speed

end Speed336
