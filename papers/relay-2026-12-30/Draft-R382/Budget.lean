import Mathlib

/-! Nonlinear step bound conditional on the work of every return rotation. -/
namespace Budget382
open Real Set

theorem rotation (e j k : ℝ) (hk : 0 ≤ k)
    (p : ∀ z : ℝ, 0 ≤ e + z*j + k*z^2/2) : j^2 ≤ 2*k*e := by
  rcases hk.eq_or_lt with h|h
  · rw [← h] at p ⊢
    by_cases hj : j = 0
    · simp [hj]
    have bad := p ((-e-1)/j)
    rw [div_mul_cancel₀ _ hj] at bad
    linarith
  have w := p (-j/k)
  field_simp at w
  linarith

theorem root_growth (E J : ℝ → ℝ) (c T : ℝ) (hc : 0 ≤ c) (ht : 0 ≤ T)
    (hd : ∀ x, HasDerivAt E (J x) x)
    (he : ∀ x, 0 ≤ E x) (hj : ∀ x, J x ^ 2 ≤ 4 * c^2 * E x) :
    √(E T) ≤ √(E 0) + c*T := by
  have aux (b : ℝ) (hb : 0 < b) :
      √(E T) ≤ √(E 0) + c*T + b := by
    let g : ℝ → ℝ := fun x => √(E x + b^2) - c*x
    let d : ℝ → ℝ := fun x => J x/(2*√(E x + b^2)) - c
    have pos (x : ℝ) : 0 < E x + b^2 := add_pos_of_nonneg_of_pos (he x) (sq_pos_of_pos hb)
    have deriv (x : ℝ) : HasDerivAt g (d x) x := by
      simpa only [g,d,mul_one, Pi.sub_def] using! (((hd x).add_const (b^2)).sqrt (pos x).ne').sub
        ((hasDerivAt_id' x).const_mul c)
    have neg (x : ℝ) : d x ≤ 0 := by
      dsimp [d]
      rw [sub_nonpos, div_le_iff₀ (by have := pos x; positivity)]
      have h2 : (J x)^2 ≤ (c*(2*√(E x + b^2)))^2 := by
        rw [mul_pow, mul_pow, sq_sqrt (pos x).le]
        nlinarith [hj x, sq_nonneg (c*b)]
      exact le_of_sq_le_sq h2 (by positivity)
    have bound := (antitone_of_hasDerivAt_nonpos deriv neg) ht
    dsimp [g] at bound
    have upper : √(E 0 + b^2) ≤ √(E 0) + b := by
      apply le_of_sq_le_sq _ (by positivity)
      rw [sq_sqrt (pos 0).le]
      nlinarith [sq_sqrt (he 0), mul_nonneg (sqrt_nonneg (E 0)) hb.le]
    linarith [Real.sqrt_le_sqrt (show E T ≤ E T + b^2 by nlinarith)]
  by_contra! h
  have z := aux ((√(E T) - (√(E 0)+c*T))/2) (by linarith)
  linarith

theorem powered (E J : ℝ → ℝ) (k h T : ℝ) (hk : 0 ≤ k) (ht : 0 ≤ T)
    (hd : ∀ x, HasDerivAt E (h*J x) x)
    (p : ∀ x z : ℝ, 0 ≤ E x + z*J x + k*z^2/2) :
    √(E T) ≤ √(E 0) + √(k*h^2/2)*T := by
  refine root_growth E (fun x => h*J x) _ _ (by positivity) ht hd ?_ ?_
  · intro x
    simpa using p x 0
  intro x
  rw [sq_sqrt (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left (rotation _ _ k hk (p x)) (sq_nonneg h)]

theorem step (E J : ℝ → ℝ) (k h T : ℝ) (hk : 0 ≤ k) (ht : 0 ≤ T)
    (hd : ∀ x, HasDerivAt E (h*J x) x)
    (p : ∀ x z : ℝ, 0 ≤ E x + z*J x + k*z^2/2) (zero : E 0 = 0) :
    E T ≤ k*h^2*T^2/2 := by
  have b := powered E J k h T hk ht hd p
  rw [zero, Real.sqrt_zero, zero_add] at b
  have lo : 0 ≤ E T := by simpa using p T 0
  have a := pow_le_pow_left₀ (sqrt_nonneg _) b 2
  rw [sq_sqrt lo, mul_pow, sq_sqrt (by positivity)] at a
  linarith

end Budget382

#print axioms Budget382.rotation
#print axioms Budget382.root_growth
#print axioms Budget382.powered
#print axioms Budget382.step
