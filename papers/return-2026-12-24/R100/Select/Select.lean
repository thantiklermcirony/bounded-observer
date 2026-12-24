import Mathlib

namespace BO100.Select
noncomputable section

def update (u v : ℝ) := (u+v)/(1+u*v)

theorem condition (u v : ℝ) :
    ((1+u)*(1+v)-(1-u)*(1-v))/((1+u)*(1+v)+(1-u)*(1-v)) = update u v := by
  unfold update
  rw [show (1+u)*(1+v)-(1-u)*(1-v) = (2:ℝ)*(u+v) by ring,
      show (1+u)*(1+v)+(1-u)*(1-v) = (2:ℝ)*(1+u*v) by ring,
      mul_div_mul_left _ _ (by norm_num : (2:ℝ) ≠ 0)]

theorem reverse (u v : ℝ) (h : 1+u*v ≠ 0) (k : 1-v^2 ≠ 0) :
    update (update u v) (-v) = u := by
  have hk : 1 + (u+v)/(1+u*v) * (-v) ≠ 0 := by
    rw [show 1 + (u+v)/(1+u*v) * (-v) = (1-v^2)/(1+u*v) by field_simp; ring]
    exact div_ne_zero k h
  unfold update
  apply (div_eq_iff hk).mpr
  field_simp
  ring

theorem stretch (u v : ℝ) (h : 1+u*v ≠ 0) :
    1-update u v ^ 2 = (1-u^2)*(1-v^2)/(1+u*v)^2 := by
  unfold update
  field_simp
  ring

theorem deficit (x y z c η : ℝ) (hc : c^2+η^2=1) (hp : 0 < 1+c*x) :
    1-c*x-z^2/(1+c*x) = ((1-(x^2+y^2+z^2))+η^2*x^2+y^2)/(1+c*x) := by
  field_simp
  linear_combination -x^2*hc

theorem select (x y z c η : ℝ) (hc : c^2+η^2=1) (hp : 0 < 1+c*x)
    (ball : x^2+y^2+z^2 ≤ 1) (sign : η ≠ 0) :
    z^2/(1+c*x) ≤ 1-c*x ∧
    (z^2/(1+c*x) = 1-c*x ↔ x=0 ∧ y=0 ∧ z^2=1) := by
  have d := deficit x y z c η hc hp
  have u := sub_nonneg.mpr ball
  have v : 0 ≤ η^2*x^2 := by positivity
  refine ⟨?_, ?_⟩
  · apply sub_nonneg.mp
    rw [d]
    exact div_nonneg (by linarith [sq_nonneg y]) hp.le
  constructor
  · intro e
    rw [e,sub_self,eq_comm,div_eq_zero_iff] at d
    have a := d.resolve_right hp.ne'
    have b : η^2*x^2 = 0 := by linarith [sq_nonneg y]
    have xs := (mul_eq_zero.mp b).resolve_left (pow_ne_zero 2 sign)
    have xx : x = 0 := by nlinarith
    have yy : y = 0 := by nlinarith
    exact ⟨xx,yy, by rw [xx,yy] at a; linarith⟩
  · rintro ⟨rfl,rfl,hz⟩
    simp [hz]

#print axioms condition
#print axioms reverse
#print axioms stretch
#print axioms deficit
#print axioms select
end
end BO100.Select
