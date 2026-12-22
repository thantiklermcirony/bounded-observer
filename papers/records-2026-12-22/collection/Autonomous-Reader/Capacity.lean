import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Capacity

-- u is the uncertainty demand |d|/(2 sigma); a² = K E, b² = a² + v.
theorem finite (u a b v : ℝ) (hu : 0 < u) (ha : 0 ≤ a)
    (hv' : 0 ≤ v) (hv : b^2 = a^2+v) (need : u ≤ a+b) :
    (max 0 (u^2-v))^2 ≤ 4*u^2*a^2 := by
  have h : u-a ≤ b := by linarith
  have h₁ : u^2-v ≤ 2*u*a := by
    rcases le_total (u-a) 0 with h'|h'
    · nlinarith [mul_nonneg hu.le ha]
    · have h₂ : (u-a)^2 ≤ b^2 := by gcongr
      nlinarith
  have h₂ : max 0 (u^2-v) ≤ 2*u*a := max_le (by positivity) h₁
  have h₃ : (max 0 (u^2-v))^2 ≤ (2*u*a)^2 := by gcongr
  linarith

theorem squeezed (c v s : ℝ) (hv : 0 < v) (hs : 0 < s) :
    (s^2*v)*(c/(2*v))*((s⁻¹-s)^2/4) = c/8*(1-s^2)^2 := by
  field_simp
  ring

theorem dual (c k d : ℝ) (hk : 0 < k)
    (h : d^2 = 2*k*c) : d^2/(16*k) = c/8 := by
  rw [h]
  field_simp
  ring

theorem temporary (c k p q : ℝ) (hc : 0 ≤ c) (hk : k ≠ 0)
    (he : 1 ≤ 4*p^2*q^2) :
    c/8 ≤ (k^2*p^2*c/2)*(q^2/k^2) := by
  have h := mul_le_mul_of_nonneg_left he hc
  have h₁ : (k^2*p^2*c/2)*(q^2/k^2)=p^2*q^2*c/2 := by
    field_simp
  rw [h₁]
  linarith

theorem energy_difference (c e v d : ℝ) :
    (e+d*v+d^2*c/2)+(e-d*v+d^2*c/2)-2*e=d^2*c := by ring

theorem terms_cancel (a i j r t s : ℝ) :
    ((r*a+j*t)+(r*a+i*s)-(j*t+i*s))/2 = r*a := by ring

theorem cone (N det alpha : ℝ) (ha : 0 < alpha) (hd : 0 < det) :
    (alpha*N*det)*(N/(alpha*det)) = N^2 := by
  field_simp

theorem lapse (N det : ℝ) (hd : 0 < det) :
    (N/det)*((N*det)^3/det^2)=N^4 := by
  field_simp

theorem rescale (N d a w : ℝ) (hd : 0 < d) (ha : 0 < a) (hw : 0 < w) :
    (a/w^2)*(w*N)*(w^3*d)/w^2=a*N*d ∧
    (w*N)/((a/w^2)*(w^3*d))=N/(a*d) := by
  constructor <;> field_simp

#print axioms finite
#print axioms squeezed
#print axioms dual
#print axioms temporary
#print axioms energy_difference
#print axioms terms_cancel
#print axioms cone
#print axioms lapse
#print axioms rescale
end Capacity
