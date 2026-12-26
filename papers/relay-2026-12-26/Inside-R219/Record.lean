import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum

namespace Record219

theorem dressed {a z x y : ℝ} (hx : a-z^2*x ≠ 0) (hy : a-z^2*y ≠ 0) :
    1/(a-z^2*x) - 1/(a-z^2*y) =
    z^2*(1/(a-z^2*x))*(1/(a-z^2*y))*(x-y) := by
  field_simp
  ring

-- Each round trip introduces two more causal factors.
theorem degree (n : ℕ) : 2*(2*n+1)-1 = 4*n+1 := by
  omega

theorem volume (n : ℕ) : 2*(4*n+1)+1=8*n+3 := by ring

theorem norm_energy {s r b c E K T : ℝ} {n : ℕ}
    (hr : 0 ≤ r) (hs : 2*r < s)
    (hp : 0 < b^2*c*K^2*T^(8*n+3))
    (h : s^2*((Nat.factorial (4*n+1) : ℝ)^2*(8*n+3)) ≤
        2*E*(b^2*c*K^2*T^(8*n+3))) :
    2*r^2*((Nat.factorial (4*n+1) : ℝ)^2*(8*n+3)) /
      (b^2*c*K^2*T^(8*n+3)) < E := by
  have ht : (2*r)^2 < s^2 := by nlinarith
  have hn : 0 < (Nat.factorial (4*n+1) : ℝ) := by
    exact_mod_cast Nat.factorial_pos (4*n+1)
  have hf : 0 < (Nat.factorial (4*n+1) : ℝ)^2*(8*n+3) :=
    mul_pos (pow_pos hn 2) (by have : 0 ≤ (n : ℝ) := Nat.cast_nonneg n; linarith)
  have hk := mul_lt_mul_of_pos_right ht hf
  apply (div_lt_iff₀ hp).mpr
  linarith only [hk,h]

theorem half_cost (T : ℝ) : 134217728*(T/2)^(8*3+3)=T^27 := by ring

theorem triangle {a l : ℝ} (ha : a ≠ 0) (hl : l ≠ 0) :
    3*(a*l^2/6)/(a*l/2)=l := by
  field_simp
  ring

theorem clock {d h e r C : ℝ}
    (err : d ≤ C*e+r*h*d) (small : r*h ≤ 1/2) (hd : 0 ≤ d) : d ≤ 2*C*e := by
  linarith only [mul_le_mul_of_nonneg_right small hd,err]

theorem scale {T c a t : ℝ} (ht : t ≠ 0) :
    (T*t)*(c/t)=T*c ∧ (T*t)^2*(a/t^2)=T^2*a := by
  constructor <;> field_simp

end Record219

#print axioms Record219.dressed
#print axioms Record219.degree
#print axioms Record219.volume
#print axioms Record219.norm_energy
#print axioms Record219.half_cost
#print axioms Record219.triangle
#print axioms Record219.clock
#print axioms Record219.scale
