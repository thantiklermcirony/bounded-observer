import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReaderSubtraction

/-- Models give total observations as functions of direction v.
Each unknown nonnegative residual vanishes in a possibly different direction.
The common calibrated contribution grows with slope at least m. -/
theorem diameter {D : Type*} (R S : D → ℝ) (C : ℝ → D → ℝ)
    (r s m e : ℝ) (slope : ∀ x y, x ≤ y → ∀ v, m*(y-x) ≤ C y v-C x v)
    (hR : ∀ v, C r v ≤ R v) (hS : ∀ v, C s v ≤ S v)
    (a : ∃ u, R u=C r u) (b : ∃ v, S v=C s v)
    (err : ∀ v, |R v-S v| ≤ e) : m*|r-s| ≤ e := by
  obtain ⟨u,hu⟩ := a
  obtain ⟨v,hv⟩ := b
  rcases le_total r s with l|l
  · rw [abs_of_nonpos (sub_nonpos.mpr l)]
    linarith [slope r s l u,hS u,(abs_le.mp (err u)).1]
  · rw [abs_of_nonneg (sub_nonneg.mpr l)]
    linarith [slope s r l v,hR v,(abs_le.mp (err v)).2]

theorem unique {D : Type*} (R : D → ℝ) (C : ℝ → D → ℝ)
    (r s m : ℝ) (hm : 0<m) (slope : ∀ x y, x ≤ y → ∀ v, m*(y-x) ≤ C y v-C x v)
    (hR : ∀ v, C r v ≤ R v) (hS : ∀ v, C s v ≤ R v)
    (a : ∃ u, R u=C r u) (b : ∃ v, R v=C s v) : r=s := by
  have h := diameter R R C r s m 0 slope hR hS a b (by simp)
  by_contra f
  exact (not_lt.mpr h) (mul_pos hm (abs_pos.mpr (sub_ne_zero.mpr f)))

theorem residual (R S C D e k : ℝ)
    (h : |R-S| ≤ e) (t : |C-D| ≤ k) : |(R-C)-(S-D)| ≤ e+k := by
  rcases abs_le.mp h with ⟨a,b⟩
  rcases abs_le.mp t with ⟨c,d⟩
  rw [abs_le]; constructor <;> linarith

theorem fluid (r s p q t h m : ℝ) (ht : 0 ≤ t) (hh : 0 ≤ h) (unit : t+h=1)
    (time : 2*m*(s-r) ≤ s-r+3*(q-p)) (space : 2*m*(s-r) ≤ s-r-(q-p)) :
    m*(s-r) ≤ ((s+3*q)*t+(s-q)*h)/2-((r+3*p)*t+(r-p)*h)/2 := by
  have x := mul_le_mul_of_nonneg_right time ht
  have y := mul_le_mul_of_nonneg_right space hh
  have z : 2*m*(s-r)*(t+h) = 2*m*(s-r) := by rw [unit,mul_one]
  linarith

theorem dust_limit (r s q d : ℝ)
    (h : |r-s| ≤ 2*d) (w : |q| ≤ d) : |q-(r-s)/2| ≤ 2*d := by
  rcases abs_le.mp h with ⟨a,b⟩
  rcases abs_le.mp w with ⟨c,f⟩
  rw [abs_le]; constructor <;> linarith

end ReaderSubtraction
#print axioms ReaderSubtraction.diameter
#print axioms ReaderSubtraction.unique
#print axioms ReaderSubtraction.residual
#print axioms ReaderSubtraction.fluid
#print axioms ReaderSubtraction.dust_limit
