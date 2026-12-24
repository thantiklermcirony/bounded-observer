import Mathlib
namespace BO96.Lines

/-- Recover a fraction z at a fixed speed from the two extracted coefficients. -/
theorem fraction {z a : ℝ} (hz : 0 < z) (ha : 0 < a) :
    2*(a*z^2)/(2*(a*z^2)+2*a*z*(1-z)) = z := by
  rw [show 2*(a*z^2)+2*a*z*(1-z) = 2*a*z by ring]
  field_simp

/-- Null condition on the other ray. S is the photon sum, q the recoil magnitude. -/
theorem photon {x S q t : ℝ} (hs : 0 < S+q*t)
    (h : (S-x)^2 = q^2+x^2+2*q*x*t) :
    (S^2-q^2)/(2*(S+q*t)) = x := by
  apply (div_eq_iff (by positivity : 2*(S+q*t) ≠ 0)).mpr
  nlinarith only [h]

theorem shell {z v m : ℝ} (hz : 0 < z) (hm : 0 < m)
    (h : m^2 = z^2 - (v*z)^2) :
    z * Real.sqrt (1-v^2) = m := by
  rw [← Real.sqrt_sq hz.le, ← Real.sqrt_mul (sq_nonneg z)]
  rw [show z^2*(1-v^2)=m^2 by nlinarith only [h], Real.sqrt_sq hm.le]

theorem pairedLines {g G F : ℝ} (hg : 0 < g) (hp : 0 < F) (hlt : F < G) :
    let a := (1/(g/(g+(G-F)/2))-1)
    let b := (1/(g/(g+(G+F)/2))-1)
    a+b=G/g ∧ a*b=(G^2-F^2)/(4*g^2) := by
  have h : 0 < g+(G-F)/2 := by linarith
  have k : 0 < g+(G+F)/2 := by linarith
  dsimp
  constructor <;> field_simp <;> ring

theorem discriminator {g G A B c e₀ e₁ e₂ : ℝ} (hg : 0 < g) (hc : 0 < c)
    (hb : e₀ < e₂)
    (ha : G^2-A^2 = c*(e₁-e₀)) (h : G^2-B^2 = c*(e₂-e₀)) :
    ((G^2-A^2)/(4*g^2))/((G^2-B^2)/(4*g^2)) = (e₁-e₀)/(e₂-e₀) := by
  rw [ha,h]
  have d := sub_pos.mpr hb
  field_simp

#print axioms fraction
#print axioms photon
#print axioms shell
#print axioms pairedLines
#print axioms discriminator
end BO96.Lines
