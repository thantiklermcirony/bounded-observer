import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.NormNum

namespace Surface219

-- Even ray moments of the endpoints a+b and a-b.
def ray (a b : ℝ) (k : ℕ) : ℝ := (a+b)^(k+1)-(a-b)^(k+1)

theorem fourth {a b : ℝ} (hb : 0 < b) :
    b^4 ≤ ray a b 4 / (2*b) := by
  unfold ray
  apply (le_div_iff₀ (by linarith : 0 < 2*b)).mpr
  have h₁ := mul_nonneg (sq_nonneg a) (show 0 ≤ b^3 from pow_nonneg hb.le 3)
  have h₂ := mul_nonneg (sq_nonneg (a^2)) hb.le
  ring_nf at h₁ h₂ ⊢
  linarith only [h₁,h₂]

theorem eighth {a b : ℝ} (hb : 0 < b) :
    b^8 ≤ ray a b 8 / (2*b) := by
  unfold ray
  apply (le_div_iff₀ (by linarith : 0 < 2*b)).mpr
  have h₁ := mul_nonneg (sq_nonneg a) (pow_nonneg hb.le 7)
  have h₂ := mul_nonneg (sq_nonneg (a^2)) (pow_nonneg hb.le 5)
  have h₃ := mul_nonneg (sq_nonneg (a^3)) (pow_nonneg hb.le 3)
  have h₄ := mul_nonneg (sq_nonneg (a^4)) hb.le
  ring_nf at h₁ h₂ h₃ h₄ ⊢
  linarith only [h₁,h₂,h₃,h₄]

theorem supported {ι : Type} (I : Finset ι) (w e : ι → ℝ)
    (he : ∀ i ∈ I, 0 ≤ e i) (h : ∑ i ∈ I, (w i)^2*e i = 0) :
    ∀ i ∈ I, w i ≠ 0 → e i = 0 := by
  intro i hi hn
  have u : (w i)^2*e i ≤ ∑ j ∈ I, (w j)^2*e j :=
    Finset.single_le_sum (fun j hj => mul_nonneg (sq_nonneg (w j)) (he j hj)) hi
  rw [h] at u
  by_contra ne
  exact (not_lt_of_ge u) (mul_pos (sq_pos_of_ne_zero hn) (lt_of_le_of_ne (he i hi) (Ne.symm ne)))

theorem hidden_mass {ι : Type} (I : Finset ι) (v a b : ι → ℝ)
    (hb : ∀ i ∈ I, 0 < b i)
    (h : ∑ i ∈ I, (v i)^2*(ray (a i) (b i) 8/(2*b i)) = 0) :
    ∀ i ∈ I, v i = 0 := by
  have hp : ∀ i ∈ I, 0 < ray (a i) (b i) 8/(2*b i) := by
    intro i hi
    exact lt_of_lt_of_le (pow_pos (hb i hi) 8) (eighth (hb i hi))
  intro i hi
  by_contra hn
  have t := supported I v (fun j => ray (a j) (b j) 8/(2*b j))
    (fun j hj => (hp j hj).le) h i hi hn
  exact (ne_of_gt (hp i hi)) t

theorem reciprocal {q d : ℝ} (h : q ≠ 0) (hd : q+d ≠ 0) :
    1/(q+d)=1/q-d/q^2+d^2/(q^2*(q+d)) := by
  field_simp
  ring

theorem transverse {a b c : ℝ} (hc : 0 < c) (ha : c ≤ a) (hb : c ≤ b) :
    -a^2-2*a*b ≤ -3*c^2 := by
  have t := mul_le_mul ha hb hc.le (by linarith : 0 ≤ a)
  nlinarith

theorem leak {s z k : ℝ} (h : z^2 ≤ k*(s^2+s*z)) :
    z^2 ≤ (2*k+k^2)*s^2 := by
  nlinarith only [h,sq_nonneg (k*s-z)]

end Surface219

#print axioms Surface219.fourth
#print axioms Surface219.eighth
#print axioms Surface219.supported
#print axioms Surface219.hidden_mass
#print axioms Surface219.reciprocal
#print axioms Surface219.transverse
#print axioms Surface219.leak
