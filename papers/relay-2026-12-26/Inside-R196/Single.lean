import Window
import Mathlib.Algebra.Module.LinearMap.Basic

namespace Single
open Window

section
variable {D Y : Type*} [AddCommGroup D] [Module ℝ D] [AddCommGroup Y] [Module ℝ Y]

-- A shell on which every nonzero source would have infinite inverse-square norm.
theorem scatter (A : Y →ₗ[ℝ] Y) (U : D →ₗ[ℝ] Y) (C : Y →ₗ[ℝ] D)
    (free : Function.Injective A)
    (shell : ∀ y d, A y = U d → d = 0)
    (y : Y) (c : D) (eq : A y = U (c + C y)) : y = 0 ∧ c = 0 := by
  have h := shell _ _ eq
  rw [h,map_zero] at eq
  have hy : y = 0 := free (eq.trans (map_zero A).symm)
  exact ⟨hy,by simpa [hy] using h⟩

end

theorem cost {b c d q w x : ℝ} (hb : 0 ≤ b) (hc : 0 ≤ c)
    (coupled : c ≤ q*d) (density : b*d^2 ≤ w*x) :
    b*c^2 ≤ (w*q^2)*x := by
  have k : c^2 ≤ (q*d)^2 := pow_le_pow_left₀ hc coupled 2
  calc
    b*c^2 ≤ b*(q*d)^2 := mul_le_mul_of_nonneg_left k hb
    _ = q^2*(b*d^2) := by ring
    _ ≤ q^2*(w*x) := mul_le_mul_of_nonneg_left density (sq_nonneg _)
    _ = (w*q^2)*x := by ring

theorem finite {b c d q w x y p : ℝ} (hb : 0 ≤ b) (hc : 0 ≤ c)
    (coupled : c ≤ q*d) (density : b*d^2 ≤ w*x)
    (hw : 0 ≤ w) (hx : 0 ≤ x) (hp : 0 < p) (hr : p ≤ read x y) :
    p*(b*c^2) ≤ (w*q^2)*(1-p) :=
  tile hx hp hr (mul_nonneg hw (sq_nonneg _)) (cost hb hc coupled density)

def Test (E T : ℝ) : Prop :=
  ∃ p b c : ℝ, 0 < p ∧ 0 < b ∧ 0 < c ∧
    ∀ r : ℝ, 0 < r → ∃ w q d x y : ℝ,
      0 ≤ w ∧ w*q^2 < r ∧ 0 ≤ x ∧ p ≤ read x y ∧
      (T < E → c ≤ q*d ∧ b*d^2 ≤ w*x)

theorem ceiling {E T : ℝ} (h : Test E T) : E ≤ T := by
  obtain ⟨p,b,c,hp,hb,hc,u⟩ := h
  have r := mul_pos hp (mul_pos hb (pow_pos hc 2))
  obtain ⟨w,q,d,x,y,hw,hs,hx,hr,h⟩ := u _ r
  by_contra! bad
  obtain ⟨j,k⟩ := h bad
  have a := finite hb.le hc.le j k hw hx hp hr
  linarith only [a,hs,mul_nonneg (mul_nonneg hw (sq_nonneg q)) hp.le]

end Single

#print axioms Single.scatter
#print axioms Single.cost
#print axioms Single.finite
#print axioms Single.ceiling
