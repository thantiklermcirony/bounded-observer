import Contact
noncomputable section
open Contact Real
namespace Dispersion

def stiffness (v q : ℝ) := speed v - v * cos q
def energy (v q : ℝ) := Real.sqrt (2 * stiffness v q)

theorem symbol (v q : ℝ) :
    2 * stiffness v q = (1-v)^2 + 4*v*sin (q/2)^2 := by
  rw [stiffness,speed,show cos q = 1 - 2*sin (q/2)^2 by
    have e := Real.cos_two_mul' (q/2)
    rw [show 2*(q/2) = q by ring] at e
    linarith [Real.sin_sq_add_cos_sq (q/2)]]
  ring

theorem factor (v q : ℝ) :
    (1-v*cos q)^2+(v*sin q)^2 = 2*stiffness v q := by
  unfold stiffness speed
  linear_combination v^2 * Real.sin_sq_add_cos_sq q

theorem shell (v q : ℝ) :
    energy v q ^ 2 = (1-v)^2 + 4*v*sin (q/2)^2 := by
  have h : 0 ≤ 2 * stiffness v q := by rw [← factor]; positivity
  rw [energy,Real.sq_sqrt h,symbol]

theorem spatial (v q x : ℝ) :
    v/2*(sin (x-q)+sin (x+q))-speed v*sin x = -stiffness v q * sin x := by
  rw [Real.sin_sub,Real.sin_add,stiffness]
  ring

theorem profile {v : ℝ} (h : v ≠ 0) (j : ℕ) :
    v/2*((v^j-(1/v)^j)+(v^(j+2)-(1/v)^(j+2))) =
      speed v*(v^(j+1)-(1/v)^(j+1)) := by
  rw [pow_add,pow_add (1/v) j 2,pow_succ,pow_succ (1/v) j,speed]
  field_simp
  ring

theorem ratios (v q : ℝ) :
    stiffness v q = speed v * (1 - Repair.align v * cos q) := by
  have t := (scales v).2.2.2.2.2.2.2
  rw [stiffness,mul_sub,← mul_assoc,t,mul_one]

theorem ambiguity (v z t : ℝ)
    (e : z^2+t^2 = 1+v^2) (f : z*t = v) :
    (z^2=1 ∧ t^2=v^2) ∨ (t^2=1 ∧ z^2=v^2) := by
  have g : (z^2-1)*(t^2-1)=0 := by
    linear_combination (z*t+v)*f-e
  rcases mul_eq_zero.mp g with k|k
  · left; constructor <;> linarith
  · right; constructor <;> linarith

end Dispersion

#print axioms Dispersion.symbol
#print axioms Dispersion.factor
#print axioms Dispersion.shell
#print axioms Dispersion.spatial
#print axioms Dispersion.profile
#print axioms Dispersion.ratios
#print axioms Dispersion.ambiguity
