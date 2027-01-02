import Mathlib

namespace Cost
noncomputable section

def loss (v c k t : ℝ) := 2*v*c + 4*v^2*(k-t)^2

/-- The common correction is arbitrary. There is no small-angle hypothesis. -/
theorem commonPhase (z a b : ℂ) (hz : Complex.normSq z = 1) :
    ((1-(z*a).re)+(1-(z*b).re))/2 =
      (2-Complex.normSq a-Complex.normSq b)/4 + Complex.normSq (a-b)/8
      + Complex.normSq (1-z*((a+b)/2))/2 := by
  have h : ∀ x : ℂ, Complex.normSq (1-x) = 1+Complex.normSq x-2*x.re := by
    intro x
    simp [Complex.normSq_apply]
    ring
  rw [h, Complex.normSq_mul, hz]
  simp [Complex.normSq_apply]
  ring

theorem commonLower (z a b : ℂ) (hz : Complex.normSq z = 1) :
    (2-Complex.normSq a-Complex.normSq b)/4 + Complex.normSq (a-b)/8 ≤
      ((1-(z*a).re)+(1-(z*b).re))/2 := by
  rw [commonPhase z a b hz]
  exact le_add_of_nonneg_right (div_nonneg (Complex.normSq_nonneg _) (by norm_num))

/-- Use the uncertainty product on the two endpoint observables. -/
theorem spread (c d s : ℝ) (hc : 0 ≤ c) (hd : 0 ≤ d) (h : s^2 ≤ c*d) :
    2*s ≤ c+d := by
  by_contra! g
  have h₁ : 0 < 2*s+(c+d) := by linarith
  nlinarith [sq_nonneg (c-d),mul_pos (sub_pos.mpr g) h₁]

theorem sharp (v c d s a b t : ℝ) (hv : 0 ≤ v)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (h : s^2 ≤ c*d) :
    2*v*s+v^2*(a-b)^2 ≤ max (loss v c a t) (loss v d b t) := by
  have hsum := mul_le_mul_of_nonneg_left (spread c d s hc hd h) hv
  have h₁ := le_max_left (loss v c a t) (loss v d b t)
  have h₂ := le_max_right (loss v c a t) (loss v d b t)
  set z := max (loss v c a t) (loss v d b t)
  unfold loss at h₁ h₂
  linarith only [hsum,h₁,h₂,sq_nonneg (v*(a+b-2*t))]

theorem equalCost (v s a b : ℝ) :
    loss v s a ((a+b)/2) = 2*v*s+v^2*(a-b)^2 ∧
    loss v s b ((a+b)/2) = 2*v*s+v^2*(a-b)^2 := by
  constructor <;> unfold loss <;> ring
theorem interior (v s a b k c : ℝ) (hv : 0 ≤ v)
    (hx : c ≤ s) (ha : a ≤ k) (hb : k ≤ b) :
    loss v c k ((a+b)/2) ≤ 2*v*s+v^2*(a-b)^2 := by
  unfold loss
  linarith only [mul_nonneg hv (sub_nonneg.mpr hx),
    mul_nonneg (sq_nonneg v) (mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb))]

theorem finiteBound (N v u c k : ℝ) (hu : u ≤ 4*v^2) :
    2*v*c*N + k^2*(4*v^2*(N-1)+u) ≤ N*loss v c k 0 := by
  unfold loss
  linarith only [mul_le_mul_of_nonneg_left hu (sq_nonneg k)]

theorem dominant (v s a b : ℝ) (hv : 0 ≤ v) (hv' : v ≤ 602787/10^9)
    (hs : s ≤ 10332/1000) (hab : |a-b| ≤ 122491/10000) :
    2*v*s+v^2*(a-b)^2 < 12511/10^6 := by
  rw [abs_le] at hab
  have h : (a-b)^2 ≤ (122491/10000:ℝ)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hab.2) (sub_nonneg.mpr hab.1)]
  have hvs : 2*v*s ≤ 2*(602787/10^9)*(10332/1000:ℝ) := by
    calc
      _ ≤ 2*v*(10332/1000) := by gcongr
      _ ≤ _ := by gcongr
  have hx : v^2*(a-b)^2 ≤ (602787/10^9:ℝ)^2*(122491/10000)^2 := by gcongr
  linarith

end
end Cost

#print axioms Cost.commonPhase
#print axioms Cost.commonLower
#print axioms Cost.spread
#print axioms Cost.sharp
#print axioms Cost.equalCost
#print axioms Cost.interior
#print axioms Cost.finiteBound
#print axioms Cost.dominant
