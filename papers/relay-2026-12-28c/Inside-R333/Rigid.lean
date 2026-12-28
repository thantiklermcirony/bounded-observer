import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
# R333. Which pair lengths have reciprocal angle derivatives?

The geometric differentiation and Euler identities are inputs. The reduction
to a cocycle, its solution and the one-variable integration are checked here.
-/
namespace Rigid333

/-- A and B denote the opposite log responses times four times the area.
U, V, W are the squared opposite edges in order. -/
theorem response (U V W Uy Vx Wx Wy A B : ℝ) (hw : 0 < W)
    (euler : Wx + Wy = 2*W)
    (ea : 2*W*(Uy-A) = (U+W-V)*Wy) (eb : 2*W*(Vx-B) = (V+W-U)*Wx) :
    A - B = (Wx-W) + (Uy-U) - (Vx-V) := by
  apply mul_left_cancel₀ (show 2*W ≠ 0 by positivity)
  linear_combination -ea + eb - (U+W-V)*euler

def defect (H : ℝ → ℝ → ℝ) (a b c : ℝ) := H a b + H b c - H a c

/-- Quantitative finite identity before imposing reciprocity. -/
theorem twoProbes (H : ℝ → ℝ → ℝ) (u : ℝ) (hu : 0 < u)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → H (t*a) (t*b) = t^2 * H a b) :
    3*(H u 1 - H 2 1 / 3 * (u^2-1)) =
      defect H (2*u) 2 1 - defect H (2*u) u 1 := by
  have first := hom u 1 2 hu (by norm_num) (by norm_num)
  have second := hom 2 1 u (by norm_num) (by norm_num) hu
  rw [mul_one] at first second
  rw [mul_comm u 2] at second
  unfold defect
  rw [first, second]
  ring

theorem uniformBound (H : ℝ → ℝ → ℝ) (u ε : ℝ) (hu : 0 < u)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → H (t*a) (t*b) = t^2 * H a b)
    (p : |defect H (2*u) 2 1| ≤ ε) (q : |defect H (2*u) u 1| ≤ ε) :
    |H u 1 - H 2 1 / 3 * (u^2-1)| ≤ 2*ε/3 := by
  have h := twoProbes H u hu hom
  rw [abs_le] at p q ⊢
  constructor <;> linarith

theorem solve (H : ℝ → ℝ → ℝ)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → H (t*a) (t*b) = t^2 * H a b)
    (coc : ∀ a b c : ℝ, 0 < a → 0 < b → 0 < c → defect H a b c = 0)
    (u : ℝ) (hu : 0 < u) : H u 1 = H 2 1 / 3 * (u^2-1) := by
  have h := twoProbes H u hu hom
  rw [coc (2*u) 2 1 (by positivity) (by norm_num) (by norm_num),
      coc (2*u) u 1 (by positivity) hu (by norm_num)] at h
  linarith

noncomputable def remainder (w : ℝ → ℝ) (k t : ℝ) := (w t - k*(t*t+1))/t

theorem residualDerivative (w : ℝ → ℝ) (k t d : ℝ)
    (ht : 0 < t) (hd : HasDerivAt w d t) :
    HasDerivAt (remainder w k) ((t*d-w t-k*(t^2-1))/t^2) t := by
  have hi := hasDerivAt_id' t
  have hg := (hd.sub ((((hi.mul hi).add_const (1:ℝ)).const_mul k))).div hi ht.ne'
  convert hg using 1
  · rfl
  · simp only [Pi.sub_apply, Pi.mul_apply]
    ring

theorem integrate (w : ℝ → ℝ) (k : ℝ)
    (hd : ∀ t : ℝ, 0 < t → ∃ d : ℝ, HasDerivAt w d t ∧ t*d-w t = k*(t^2-1))
    (u : ℝ) (hu : 0 < u) :
    w u = k*(u^2+1) + (w 1-2*k)*u := by
  have zero : ∀ t : ℝ, 0 < t → HasDerivAt (remainder w k) 0 t := by
    intro t ht
    obtain ⟨d,hw,h⟩ := hd t ht
    have g := residualDerivative w k t d ht hw
    rw [h, sub_self, zero_div] at g
    exact g
  have eq := (isOpen_Ioi (a := (0:ℝ))).is_const_of_deriv_eq_zero
      (convex_Ioi (0:ℝ)).isPreconnected
      (f := remainder w k)
      (fun t ht => (zero t ht).differentiableAt.differentiableWithinAt)
      (fun t ht => (zero t ht).deriv)
      (show u ∈ Set.Ioi (0:ℝ) from hu) (show 1 ∈ Set.Ioi (0:ℝ) from (zero_lt_one : (0:ℝ) < 1))
  unfold remainder at eq
  rw [div_one] at eq
  have hr := (div_eq_iff hu.ne').mp eq
  linear_combination hr

/-- Classification after the log derivatives of squared lengths have
been identified as the homogeneous function H plus W. -/
theorem quadratic (W H : ℝ → ℝ → ℝ)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → H (t*a) (t*b) = t^2 * H a b)
    (homW : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → W (t*a) (t*b) = t^2 * W a b)
    (coc : ∀ a b c : ℝ, 0 < a → 0 < b → 0 < c → defect H a b c = 0)
    (hd : ∀ t : ℝ, 0 < t → ∃ d : ℝ, HasDerivAt (fun v => W v 1) d t ∧ t*d-W t 1 = H t 1)
    (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    W a b = (H 2 1/3)*(a^2+b^2) + (W 1 1-2*(H 2 1/3))*a*b := by
  have h := homW (a/b) 1 b (by positivity) (by norm_num) hb
  rw [mul_one, mul_div_cancel₀ _ hb.ne'] at h
  have hr := integrate (fun v => W v 1) (H 2 1/3) (fun t ht => by
    obtain ⟨d,g,dg⟩ := hd t ht
    exact ⟨d,g,dg.trans (solve H hom coc t ht)⟩) (a/b) (by positivity)
  rw [h,hr]
  field_simp

/-- Main implication with the common measured response as a premise.
D a b is the derivative of W a b in the log of its first argument.
A is the common reciprocal cross response multiplied by four times area. -/
theorem fromResponses (W D : ℝ → ℝ → ℝ)
    (hp : ∀ a b : ℝ, 0 < a → 0 < b → 0 < W a b)
    (homD : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → D (t*a) (t*b) = t^2 * D a b)
    (homW : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → W (t*a) (t*b) = t^2 * W a b)
    (euler : ∀ a b : ℝ, 0 < a → 0 < b → D a b + D b a = 2*W a b)
    (hd : ∀ t : ℝ, 0 < t → ∃ d : ℝ, HasDerivAt (fun v => W v 1) d t ∧ t*d = D t 1)
    (recip : ∀ a b c : ℝ, 0 < a → 0 < b → 0 < c → ∃ A : ℝ,
      2*W a b*(D b c-A) = (W b c+W a b-W a c)*D b a ∧
      2*W a b*(D a c-A) = (W a c+W a b-W b c)*D a b) :
    ∃ k C : ℝ, ∀ a b : ℝ, 0 < a → 0 < b → W a b = k*(a^2+b^2) + C*a*b := by
  let H := fun a b => D a b - W a b
  refine ⟨H 2 1 / 3, W 1 1 - 2*(H 2 1 / 3), quadratic W H ?_ homW ?_ ?_⟩
  · intro a b t ha hb ht
    unfold H
    rw [homD a b t ha hb ht,homW a b t ha hb ht,mul_sub]
  · intro a b c ha hb hc
    obtain ⟨A,ea,eb⟩ := recip a b c ha hb hc
    have h := response _ _ _ _ _ _ _ A A (hp a b ha hb) (euler a b ha hb) ea eb
    rw [sub_self] at h
    exact h.symm
  · intro t ht
    obtain ⟨d,g,j⟩ := hd t ht
    refine ⟨d,g,?_⟩
    rw [j]

/-- The isosceles length identity removes the unknown overall scale. -/
theorem contrast (k I u : ℝ) :
    k*(1+u^2+2*I*u) - u*(k*(2+2*I)) = k*(u-1)^2 := by ring

theorem inverse (I u m : ℝ) (hi : 0 < 1+I) (hu : u ≠ 1)
    (hm : 2*(1+I)*m = 1+u^2+2*I*u) :
    0 < m-u ∧ (u-1)^2/(2*(m-u)) - 1 = I := by
  have pos := sq_pos_of_ne_zero (sub_ne_zero.mpr hu)
  have h : (1+I)*(2*(m-u)) = (u-1)^2 := by linear_combination hm
  have hpos : 0 < 2*(m-u) := pos_of_mul_pos_right (by rw [h]; exact pos) hi.le
  refine ⟨by linarith, ?_⟩
  rw [← h,mul_div_cancel_right₀ _ hpos.ne']
  ring

#print axioms response
#print axioms twoProbes
#print axioms uniformBound
#print axioms solve
#print axioms residualDerivative
#print axioms integrate
#print axioms quadratic
#print axioms fromResponses
#print axioms contrast
#print axioms inverse

end Rigid333
