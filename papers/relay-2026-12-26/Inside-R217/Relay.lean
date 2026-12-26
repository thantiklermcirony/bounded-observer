import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Relay217
noncomputable section

-- a is the squared margin. y is the squared displacement at the sample.
theorem diamond {y a p t T : ℝ} (ht : 0 ≤ t) (he : t ≤ T) (hp : 0 < T)
    (ha : 0 ≤ a) (outward : y+2*t*p ≤ a*t^2)
    (inward : y-2*(T-t)*p ≤ a*(T-t)^2) :
    y ≤ a*t*(T-t) ∧ 4*y ≤ a*T^2 := by
  have h : y ≤ a*t*(T-t) := by
    apply le_of_mul_le_mul_left _ hp
    linarith only [mul_le_mul_of_nonneg_left outward (sub_nonneg.mpr he),
      mul_le_mul_of_nonneg_left inward ht]
  exact ⟨h,by linarith only [h,mul_nonneg ha (sq_nonneg (T-2*t))]⟩

theorem short {K T h : ℝ} {d : ℕ} (hh : 0 ≤ h)
    (mar : h*K^(d+2) ≤ 1) (time : T ≤ K^d) :
    h*T*K^2 ≤ 1 := by
  rw [pow_add] at mar
  linarith only [mar,mul_le_mul_of_nonneg_left time (mul_nonneg hh (sq_nonneg K))]

theorem long_energy {K T F A : ℝ} {n : ℕ}
    (hf : 0 ≤ F) (time : K^(n+2) ≤ T) (cap : T*F ≤ A) :
    F*K^n*K^2 ≤ A := by
  rw [pow_add] at time
  linarith only [cap,mul_le_mul_of_nonneg_left time hf]

theorem long_edge {K T : ℝ} {n : ℕ} (hk : 1 ≤ K) (time : K^(n+2) ≤ T) :
    K^n*K^2 ≤ T^2 := by
  have h : 1 ≤ K^(n+2) := one_le_pow₀ hk
  rw [pow_add] at time h
  nlinarith only [time,h]

theorem long_sum {K T F A V S : ℝ} {n : ℕ}
    (hk : 1 ≤ K) (hf : 0 ≤ F) (time : K^(n+3) ≤ T) (cap : T*F ≤ A)
    (estimate : S ≤ (1+V)/K^2 + F*K^(n+1)+K^n/T^2) :
    S*K^2 ≤ 2+V+A := by
  have hp : 0 < K := by linarith
  have ht : 0 < T := lt_of_lt_of_le (pow_pos hp _) time
  have h₁ := long_energy (n:=n+1) hf time cap
  have small : K^(n+2) ≤ T := by
    rw [pow_succ] at time
    linarith only [time,mul_le_mul_of_nonneg_left hk (pow_pos hp (n+2)).le]
  have h₂ := long_edge hk small
  have he : K^n/T^2*K^2 ≤ 1 := by
    rw [div_mul_eq_mul_div, div_le_iff₀ (pow_pos ht 2)]
    linarith
  have he' := div_mul_cancel₀ (1+V) (pow_pos hp 2).ne'
  linarith only [he,he',h₁,mul_le_mul_of_nonneg_right estimate (sq_nonneg K)]

theorem both {K T h F A V S R : ℝ} {n : ℕ}
    (hk : 1 ≤ K) (hh : 0 ≤ h) (hv : 0 ≤ V) (hf : 0 ≤ F) (ha : 0 ≤ A)
    (mar : h*K^(n+5) ≤ 1) (cap : T*F ≤ A)
    (slow : S ≤ h*T)
    (fast : K^(n+3) ≤ T → R ≤ (1+V)/K^2 + F*K^(n+1)+K^n/T^2) :
    S*K^2 ≤ 2+V+A ∨ R*K^2 ≤ 2+V+A := by
  rcases le_total T (K^(n+3)) with l|r
  · left
    linarith only [hv,ha,short hh mar l,mul_le_mul_of_nonneg_right slow (sq_nonneg K)]
  · exact Or.inr (long_sum hk hf r cap (fast r))

theorem difference {x y d E : ℝ} (a : x^2 ≤ E) (b : y^2 ≤ E) (c : d ≤ x+y) (h : 0 ≤ d) :
    d^2 ≤ 4*E := by
  nlinarith only [a,b,sq_nonneg (x-y),mul_nonneg (sub_nonneg.mpr c)
    (show 0 ≤ x+y+d by linarith only [h,c])]

theorem flux (v t x h : ℝ) (eq : h^2+v^2=1) :
    (h*t)^2+(x-v*t)^2=t^2+x^2-2*v*x*t := by
  linarith only [congrArg (fun z : ℝ => z*t^2) eq]

theorem invariant (h E J T : ℝ) (hp : 0 < h) :
    (h*J*E)*(T/h)=T*J*E := by
  field_simp

theorem relay {T t : ℝ} (ht : 0 < T) (h : T/8 ≥ t) :
    T/8 ≤ (T/2-t)/3 ∧ 0 < T/2-t := by
  constructor <;> linarith

end
end Relay217

#print axioms Relay217.diamond
#print axioms Relay217.short
#print axioms Relay217.long_energy
#print axioms Relay217.long_edge
#print axioms Relay217.long_sum
#print axioms Relay217.both
#print axioms Relay217.difference
#print axioms Relay217.flux
#print axioms Relay217.invariant
#print axioms Relay217.relay
