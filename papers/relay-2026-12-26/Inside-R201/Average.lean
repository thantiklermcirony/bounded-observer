import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Average

-- h j is the j-fold spherical average.  The filter uses j=0,...,3.
noncomputable def residual (C : ℝ) (h : ℕ → ℝ) : ℝ :=
  (C*h 0 - h 1) - 2*(C*h 1 - h 2) + (C*h 2 - h 3)

-- d is (C-t)/(1-b), continued at b=1, t is the angular multiplier.
-- For each constituent the assumed angular identity is
-- C*h_i(j)-h_i(j+1) = w_i*d_i*t_i^j.
-- This includes the logarithmic endpoint. The sum may have a constant A
-- and any offset O*C^j, whose first difference vanishes.
variable {ι : Type} [Fintype ι]
variable {C A O L ε : ℝ} {h : ℕ → ℝ} {w d t b : ι → ℝ}

def Moments (C A : ℝ) (h : ℕ → ℝ) (w d t : ι → ℝ) : Prop :=
  ∀ j : ℕ, j ≤ 2 → C*h j - h (j+1) = (C-1)*A + ∑ i, w i*d i*t i^j

-- Ordinary and logarithmic branches, respectively. The second uses
-- the first four values of the differentiated power from the endpoint.
theorem ordinary {u y δ : ℝ} {g : ℕ → ℝ}
    (power : ∀ j : ℕ, j ≤ 3 → g j = u*y^j) (coeff : u*(C-y)=δ) :
    ∀ j : ℕ, j ≤ 2 → C*g j - g (j+1) = δ*y^j := by
  intro j hj
  rw [power j (by omega), power (j+1) (by omega), ← coeff, pow_succ]
  ring

theorem endpoint {u δ : ℝ} {g : ℕ → ℝ}
    (h0 : g 0 = u) (h1 : g 1 = C*u - δ)
    (h2 : g 2 = C^2*u - 2*C*δ) (h3 : g 3 = C^3*u - 3*C^2*δ) :
    ∀ j : ℕ, j ≤ 2 → C*g j - g (j+1) = δ*C^j := by
  intro j hj
  have hcases : j = 0 ∨ j = 1 ∨ j = 2 := by omega
  rcases hcases with rfl | rfl | rfl
  · rw [h0, h1]
    ring
  · rw [h1, h2]
    ring
  · rw [h2, h3]
    ring

theorem combine {g : ι → ℕ → ℝ}
    (s : ∀ j : ℕ, j ≤ 3 → h j = A + O*C^j + ∑ i, g i j)
    (steps : ∀ i, ∀ j : ℕ, j ≤ 2 → C*g i j - g i (j+1) = w i*d i*t i^j) :
    Moments C A h w d t := by
  intro j hj
  have sum := Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => steps i j hj)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum] at sum
  rw [s j (by omega), s (j+1) (by omega), pow_succ, ← sum]
  ring

theorem identity (hm : Moments C A h w d t) :
    residual C h = ∑ i, w i*d i*(t i-1)^2 := by
  unfold residual
  rw [hm 0 (by decide), hm 1 (by decide), hm 2 (by decide)]
  rw [show (∑ i, w i*d i*(t i-1)^2) =
      (∑ i, w i*d i*t i^0) - 2*(∑ i, w i*d i*t i^1) + (∑ i, w i*d i*t i^2) by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring]
  ring

theorem upper (hc : 0 ≤ C)
    (err : ∀ j : ℕ, j ≤ 3 → |h j - (A+O*C^j)| ≤ ε) :
    residual C h ≤ 4*(C+1)*ε := by
  have a := mul_le_mul_of_nonneg_left (abs_le.mp (err 0 (by decide))).2 hc
  have b1 := mul_le_mul_of_nonneg_left (abs_le.mp (err 1 (by decide))).1
    (show 0 ≤ 2*C+1 by linarith)
  have c := mul_le_mul_of_nonneg_left (abs_le.mp (err 2 (by decide))).2
    (show 0 ≤ C+2 by linarith)
  have d3 := (abs_le.mp (err 3 (by decide))).1
  unfold residual
  linarith only [a,b1,c,d3]


-- First-term comparisons after removal of the constant and quadratic
-- terms of the multiplier series. Monotonicity of the remaining series
-- and the derivative at b=1 are analytic inputs.
theorem scalar_bounds {x y D : ℝ} (hx : -1 ≤ x) (hmax : x ≤ 1) (hl : 0 ≤ L)
    (up : 0 ≤ x → L*x*(2+x) ≤ y-1)
    (down : x ≤ 0 → y-1 ≤ L*x*(2+x))
    (diff : x < 1 → L*(1-x)*(3+x) ≤ (1-x)*D)
    (edge : x = 1 → 4*L ≤ D) :
    2*L ≤ D ∧ L^2*x^2 ≤ (y-1)^2 := by
  constructor
  · rcases hmax.eq_or_lt with e | hlt
    · linarith [edge e]
    · have key : L*(3+x) ≤ D := by
        apply le_of_mul_le_mul_left _ (sub_pos.mpr hlt)
        linarith only [diff hlt]
      nlinarith [mul_nonneg hl (show 0 ≤ 1+x by linarith)]
  · rw [← mul_pow]
    rcases le_total 0 x with hp | hn
    · have nn := mul_nonneg hl hp
      have h : L*x ≤ y-1 := by
        nlinarith [up hp, mul_nonneg nn (show 0 ≤ 1+x by linarith)]
      exact pow_le_pow_left₀ nn h 2
    · have np := mul_nonpos_of_nonneg_of_nonpos hl hn
      have h : -(L*x) ≤ -(y-1) := by
        nlinarith [down hn, mul_nonpos_of_nonpos_of_nonneg np (show 0 ≤ 1+x by linarith)]
      simpa only [neg_sq] using pow_le_pow_left₀ (neg_nonneg.mpr np) h 2

theorem lower (hm : Moments C A h w d t)
    (hw : ∀ i, 0 ≤ w i) (hl : 0 ≤ L) (hd : ∀ i, 2*L ≤ d i)
    (ht : ∀ i, L^2*(b i)^2 ≤ (t i-1)^2) :
    2*L^3*(∑ i, w i*(b i)^2) ≤ residual C h := by
  rw [identity hm, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  calc
    _ = (w i*(2*L))*(L^2*(b i)^2) := by ring
    _ ≤ (w i*d i)*(t i-1)^2 := by
      exact mul_le_mul (mul_le_mul_of_nonneg_left (hd i) (hw i)) (ht i)
        (mul_nonneg (sq_nonneg _) (sq_nonneg _))
        (mul_nonneg (hw i) (le_trans (by linarith) (hd i)))

theorem finite_error {M : ℝ} (hm : Moments C A h w d t)
    (hw : ∀ i, 0 ≤ w i) (hl : 0 ≤ L) (hd : ∀ i, 2*L ≤ d i)
    (ht : ∀ i, L^2*(b i)^2 ≤ (t i-1)^2) (hc : 0 ≤ C)
    (err : ∀ j : ℕ, j ≤ 3 → |h j - (M+O*C^j)| ≤ ε) :
    2*L^3*(∑ i, w i*(b i)^2) ≤ 4*(C+1)*ε :=
  (lower hm hw hl hd ht).trans (upper hc err)

theorem vanish {M : ℝ} (hm : Moments C A h w d t)
    (hw : ∀ i, 0 < w i) (hl : 0 < L) (hd : ∀ i, 2*L ≤ d i)
    (ht : ∀ i, L^2*(b i)^2 ≤ (t i-1)^2) (hc : 0 ≤ C)
    (flat : ∀ j : ℕ, j ≤ 3 → h j = M+O*C^j) : ∀ i, b i = 0 := by
  have err : ∀ j : ℕ, j ≤ 3 → |h j - (M+O*C^j)| ≤ 0 := by
    intro j hj
    rw [flat j hj, sub_self, abs_zero]
  have f := finite_error hm (fun i => (hw i).le) hl.le hd ht hc err
  rw [mul_zero] at f
  intro i
  by_contra hne
  have pos : 0 < ∑ j, w j*(b j)^2 := by
    apply Finset.sum_pos'
    · exact fun j _ => mul_nonneg (hw j).le (sq_nonneg _)
    · exact ⟨i, Finset.mem_univ _, mul_pos (hw i) (sq_pos_of_ne_zero hne)⟩
  exact (not_lt_of_ge f) (mul_pos (mul_pos (by norm_num) (pow_pos hl 3)) pos)

#print axioms Average.ordinary
#print axioms Average.endpoint
#print axioms Average.combine
#print axioms Average.identity
#print axioms Average.upper
#print axioms Average.scalar_bounds
#print axioms Average.lower
#print axioms Average.finite_error
#print axioms Average.vanish

end Average
