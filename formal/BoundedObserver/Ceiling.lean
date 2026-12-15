import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Einstein

/-!
# Reading the ceiling off three measurements

Capstone v2.1, Theorem 17. In the two-horizon chart with ceiling `ℓ`, the law is
`(a + b) / (1 + a b / ℓ²)`. The ceiling is then fixed by three readings: the two single effects
and their combination. Nothing is fitted.

Main results:

* `ladd_one`: with ceiling 1 the law is Einstein composition.
* `ceiling_identity`: `ℓ² (a + b - s) = a b s`, where `s` is the combined reading.
* `ceiling_sq_eq`: `ℓ² = a b s / (a + b - s)` whenever the combination falls short of the sum.
* `ladd_sub_add`: the shortfall `a + b - s` is `a b (a + b) / (ℓ² + a b)`. The law saturates: for
  positive effects the combination is below the sum.

The identity is exact in this chart and only in this chart. That a measured system is in this
chart is not proved here; three readings that give different ceilings for different pairs show
that it is not.
-/

noncomputable section

namespace BoundedObserver

/-- The two-horizon law with ceiling `ℓ`. -/
def ladd (ℓ a b : ℝ) : ℝ := (a + b) / (1 + a * b / ℓ ^ 2)

/-- With ceiling 1 the law is Einstein composition. -/
theorem ladd_one (a b : ℝ) : ladd 1 a b = eadd a b := by
  unfold ladd eadd
  rw [one_pow, div_one]

theorem ladd_eq {ℓ a b : ℝ} (hℓ : ℓ ≠ 0) :
    ladd ℓ a b = (a + b) * ℓ ^ 2 / (ℓ ^ 2 + a * b) := by
  have hL : ℓ ^ 2 ≠ 0 := pow_ne_zero 2 hℓ
  have k : a * b / ℓ ^ 2 * ℓ ^ 2 = a * b := div_mul_cancel₀ _ hL
  have e : 1 + a * b / ℓ ^ 2 = (ℓ ^ 2 + a * b) / ℓ ^ 2 := by
    rw [eq_div_iff hL]
    linear_combination k
  unfold ladd
  rw [e, div_div_eq_mul_div]

/-- Capstone Theorem 17, in the form that needs no division: `ℓ² (a + b - s) = a b s`. -/
theorem ceiling_identity {ℓ a b : ℝ} (hℓ : ℓ ≠ 0) (hE : ℓ ^ 2 + a * b ≠ 0) :
    ℓ ^ 2 * (a + b - ladd ℓ a b) = a * b * ladd ℓ a b := by
  have k : (a + b) * ℓ ^ 2 / (ℓ ^ 2 + a * b) * (ℓ ^ 2 + a * b) = (a + b) * ℓ ^ 2 :=
    div_mul_cancel₀ _ hE
  rw [ladd_eq hℓ]
  linear_combination -k

/-- Capstone Theorem 17: the ceiling from three readings. -/
theorem ceiling_sq_eq {ℓ a b : ℝ} (hℓ : ℓ ≠ 0) (hE : ℓ ^ 2 + a * b ≠ 0)
    (hs : a + b - ladd ℓ a b ≠ 0) : ℓ ^ 2 = a * b * ladd ℓ a b / (a + b - ladd ℓ a b) := by
  rw [eq_div_iff hs]
  exact ceiling_identity hℓ hE

/-- The shortfall of the combination below the sum. -/
theorem ladd_sub_add {ℓ a b : ℝ} (hℓ : ℓ ≠ 0) (hE : ℓ ^ 2 + a * b ≠ 0) :
    a + b - ladd ℓ a b = a * b * (a + b) / (ℓ ^ 2 + a * b) := by
  have k : (a + b) * ℓ ^ 2 / (ℓ ^ 2 + a * b) * (ℓ ^ 2 + a * b) = (a + b) * ℓ ^ 2 :=
    div_mul_cancel₀ _ hE
  rw [ladd_eq hℓ, eq_div_iff hE]
  linear_combination -k

end BoundedObserver
