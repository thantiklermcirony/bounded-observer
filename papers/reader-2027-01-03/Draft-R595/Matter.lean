import Mathlib

namespace Matter

noncomputable def f (d : ℝ) := (d-3/8)^2
noncomputable def e (d a : ℝ) := 999/1024+a*f d
noncomputable def p (d a : ℝ) := 2*a*d^2*(d-3/8)
noncomputable def dp (d a : ℝ) := 2*a*d^2+4*a*d*(d-3/8)
noncomputable def dr (d a : ℝ) := e d a + 2*a*d*(d-3/8)

theorem meanLaunch : e 1 (1/16)=1 ∧ p 1 (1/16)=5/64 := by
  norm_num [e,p,f]

theorem frozen (a : ℝ) : e (3/8) a=999/1024 ∧ p (3/8) a=0 := by
  norm_num [e,p,f]

theorem budget {r : ℝ} (hr : |r| ≤ 1756406/100000) :
    0 < 1/16+r/320 ∧ 1/16+r/320 < 1/8 := by
  rw [abs_le] at hr
  constructor <;> linarith

theorem firstLaw (d a z : ℝ) :
    dr d a * (-z*d) + z*(d*e d a + p d a)=0 := by
  unfold dr p
  ring

theorem shift (d a : ℝ) :
    p d a + (d*e d a-3*p d a)/2-d/2 =
      (d*(e d a-1)-p d a)/2 := by ring

theorem sound (d a : ℝ) (d0 : 3/8 ≤ d) (d1 : d ≤ 1) (a0 : 0 ≤ a) (a1 : a ≤ 1/8) :
    0 ≤ dp d a ∧ dp d a < dr d a ∧ 0 ≤ p d a ∧ p d a < d*e d a := by
  have hd : 0 < d := by linarith
  have h0 : 0 ≤ d-3/8 := by linarith
  have h1 : d-3/8 ≤ 5/8 := by linarith
  have hx : 2*a*d^2 ≤ 2*(1/8:ℝ)*1^2 := by gcongr
  have hy : 4*a*d*(d-3/8) ≤ 4*(1/8:ℝ)*1*(5/8) := by gcongr
  have hp : 2*a*d*(d-3/8) ≤ 2*(1/8:ℝ)*1*(5/8) := by gcongr
  have he : 999/1024 ≤ e d a := by
    unfold e f
    exact le_add_of_nonneg_right (by positivity)
  have ht : 0 ≤ 2*a*d*(d-3/8) := by positivity
  unfold dp dr p
  refine ⟨by positivity, by linarith, by positivity, ?_⟩
  have h := mul_lt_mul_of_pos_left (show 2*a*d*(d-3/8) < e d a by linarith) hd
  linarith

theorem torque (k s h q : ℝ)
    (rel : 3*q= -4*h*k*s + h/2*(9/2*k*s)) :
    -q/4=7*h*k*s/48 := by linear_combination -rel/12

theorem fourth : 7*(1/3:ℝ)*2*(3/4)/48=7/96 := by norm_num

theorem conversion (N c w z q : ℝ) (hw : w ≠ 0) :
    (-N*q)+w*(N*q/w)+z*c=z*c := by field_simp;ring

theorem momentum (w : ℝ) :
    (w+(w:ℝ),w-w)=(1+(w-1/2)+(w-1/2),(w-1/2)-(w-1/2)) := by
  ext <;> ring

theorem odds (A B C u : ℝ) (hi : 0 < B) (hi' : B ≤ C)
    (hp : 0 ≤ A) (pr : A ≤ 1/u - 1) (hl : 1/u - 1 ≤ C)
    (hu : 0 < u) : 1/(1+C) ≤ u ∧ u ≤ 1/(1+A) := by
  rw [div_le_iff₀ (by linarith : (0:ℝ)<1+C),le_div_iff₀ (by linarith : (0:ℝ)<1+A)]
  constructor
  · have h : 1/u ≤ 1+C := by linarith
    rw [div_le_iff₀ hu] at h
    linarith
  · have h : 1+A ≤ 1/u := by linarith
    rw [le_div_iff₀ hu] at h
    linarith

end Matter
#print axioms Matter.meanLaunch
#print axioms Matter.frozen
#print axioms Matter.budget
#print axioms Matter.firstLaw
#print axioms Matter.shift
#print axioms Matter.sound
#print axioms Matter.torque
#print axioms Matter.fourth
#print axioms Matter.conversion
#print axioms Matter.momentum
#print axioms Matter.odds
