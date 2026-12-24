import Mathlib

namespace Inside91.Delays

def energy (x a b : ℝ) : ℝ := (a - x*b)^2 + (1-x^2)*b^2

theorem nextBound {x a b c r : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hc : c = x*b + r*(x*b-a)) : energy x b c ≤ energy x a b := by
  have h : 0 ≤ (1-r^2)*(a-x*b)^2 :=
    mul_nonneg (by nlinarith) (sq_nonneg _)
  unfold energy
  rw [hc]
  linarith only [h]

theorem allHigher (p : ℕ → ℝ) (x M : ℝ) (h : x^2 < 1) (hm : 0 ≤ M)
    (step : ∀ n : ℕ, p (n+2) = x*p (n+1) +
      ((n+1:ℝ)/(n+2))*(x*p (n+1)-p n))
    (base : energy x (p 7) (p 8) ≤ (1-x^2)*M^2) :
    ∀ n : ℕ, 8 ≤ n → |p n| ≤ M := by
  have chain (k : ℕ) : energy x (p (k+7)) (p (k+8)) ≤ (1-x^2)*M^2 := by
    induction k with
    | zero => exact base
    | succ k ih =>
      refine le_trans (nextBound ?_ ?_ (step (k+7))) ih
      · positivity
      · exact (div_le_one (by positivity)).mpr (by linarith)
  intro n hn
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 8 := ⟨n-8, by omega⟩
  have a := chain k
  unfold energy at a
  have b : (p (k+8))^2 ≤ M^2 := by
    apply le_of_mul_le_mul_left _ (sub_pos.mpr h)
    exact le_trans (le_add_of_nonneg_left (sq_nonneg _)) a
  exact abs_le.mpr ⟨by nlinarith, by nlinarith⟩

theorem rowBound (p q r : ℕ → ℝ) (n : ℕ)
    (hp : |p n| ≤ 274/1000) (hq : |q n| ≤ 385/1000)
    (hr : |r n| ≤ 324/1000) : |p n| + |q n| + |r n| < 1 := by
  linarith

def moment (z w : Fin 3 → ℂ) (k : ℕ) := ∑ i, w i * z i ^ k

theorem threeMoments (z w : Fin 3 → ℂ) (hu : ∀ j, star (z j) * z j = 1)
    (hr : ∀ j, star (w j) = w j) (hw : ∑ i, w i = 1) (hz : moment z w 1 = 0) :
    moment z w 2 = - (z 0*z 1*z 2) * star (z 0+z 1+z 2) ∧
    moment z w 3 = z 0*z 1*z 2 * (1 - (z 0+z 1+z 2)*star (z 0+z 1+z 2)) := by
  let s := z 0+z 1+z 2
  let t := z 0*z 1+z 1*z 2+z 2*z 0
  let u := z 0*z 1*z 2
  have ht : u * star s = t := by
    unfold s t u
    rw [star_add, star_add]
    linear_combination z 1*z 2 * hu 0 + z 0*z 2 * hu 1 + z 0*z 1 * hu 2
  have h2 : moment z w 2 = -t := by
    have hc := congrArg star hz
    simp only [moment, Fin.sum_univ_three, pow_one, star_add, star_mul, star_zero, hr] at hc
    simp only [moment, Fin.sum_univ_three, pow_one] at hz hw ⊢
    unfold t
    linear_combination (z 0 + z 1 + z 2) * hz - (z 0*z 1+z 1*z 2+z 2*z 0) * hw +
      z 0*z 1*z 2 * hc - w 0*z 1*z 2 * hu 0 - w 1*z 0*z 2 * hu 1 - w 2*z 0*z 1 * hu 2
  have h3 : moment z w 3 = s * moment z w 2 - t * moment z w 1 + u * (∑ i, w i) := by
    simp only [moment, Fin.sum_univ_three, s, t, u]
    ring
  change moment z w 2 = -u * star s ∧ moment z w 3 = u * (1 - s * star s)
  rw [h3, hw, hz, h2, ← ht]
  constructor <;> ring

theorem needFour (z w : Fin 3 → ℂ) (hu : ∀ j, star (z j) * z j = 1)
    (hr : ∀ j, star (w j) = w j) (hw : ∑ i, w i = 1) (hz : moment z w 1 = 0)
    (h2 : (3:ℝ)/8 * (1 + ‖moment z w 2‖) ≤ 1/2)
    (h3 : (5:ℝ)/16 * (1 + ‖moment z w 3‖) ≤ 1/2) : False := by
  have units (j) : ‖z j‖ = 1 := by
    have h := congrArg norm (hu j)
    rw [norm_mul, norm_star, norm_one] at h
    nlinarith [norm_nonneg (z j)]
  obtain ⟨h, g⟩ := threeMoments z w hu hr hw hz
  rw [h, norm_mul, norm_neg, norm_mul, norm_mul, norm_star, units, units, units] at h2
  rw [g, norm_mul, norm_mul, norm_mul, units, units, units] at h3
  have hb := norm_sub_norm_le (1:ℂ) ((z 0+z 1+z 2)*star (z 0+z 1+z 2))
  rw [norm_one, norm_mul, norm_star] at hb
  nlinarith [norm_nonneg (z 0+z 1+z 2)]

end Inside91.Delays
open Inside91.Delays
#print axioms nextBound
#print axioms allHigher
#print axioms rowBound
#print axioms threeMoments
#print axioms needFour
