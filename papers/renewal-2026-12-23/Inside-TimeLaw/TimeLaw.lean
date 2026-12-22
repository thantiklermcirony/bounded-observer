import Gain
import Turns
open Real
namespace TimeLaw

def Phases (R : ℝ → ℝ → Prop) (k : ℝ) : Prop :=
  ∀ x y, R x y → Gain.All (cosh (x/2)) 1 (cos (2*π*y)) (sin (2*π*y)) k

theorem center {y : ℝ} (h : cos (π/4)<cos (2*π*y)) :
    ∃ m : ℤ, |y-m|≤1/8 := by
  let m := ⌊y+1/2⌋
  have lo : (m:ℝ) ≤ y+1/2 := Int.floor_le _
  have hi : y+1/2<(m:ℝ)+1 := Int.lt_floor_add_one _
  have bound : |y-m|≤1/2 := abs_le.mpr ⟨by linarith,by linarith⟩
  refine ⟨m,?_⟩
  by_contra! q
  have z : cos (2*π*|y-m|) < cos (π/4) :=
    cos_lt_cos_of_nonneg_of_le_pi (by positivity) (by nlinarith [pi_pos]) (by nlinarith [pi_pos])
  have id : cos (2*π*|y-m|) = cos (2*π*y) := by
    rw [← abs_of_pos (show 0<2*π by positivity),← abs_mul,cos_abs,abs_of_pos (by positivity : 0<2*π)]
    rw [show 2*π*(y-m)=2*π*y-m*(2*π) by ring,cos_sub_int_mul_two_pi]
  linarith

open Topology
theorem near {R : ℝ → ℝ → Prop} {k : ℝ} (h : Phases R k) :
    ∃ d, 0<d ∧ Turns.Guard R d := by
  have z : cos (π/4)<1 := by
    simpa using (cos_lt_cos_of_nonneg_of_le_pi (x:=0) (y:=π/4)
      le_rfl (by linarith [pi_pos]) (by positivity))
  let f : ℝ → ℝ := fun x => k^2*(cosh (x/2)-1)-(cosh (x/2)-cos (π/4))
  have f0 : f 0 < 0 := by simp only [f,zero_div,cosh_zero];linarith
  have fc : Continuous f := by unfold f; fun_prop
  obtain ⟨e,pe,cond⟩ := Metric.eventually_nhds_iff.mp (fc.continuousAt.eventually (gt_mem_nhds f0))
  refine ⟨e/2,by positivity,?_⟩
  intro x y xy hx
  have a : f x < 0 := cond (show dist x 0 < e by rw [Real.dist_eq,sub_zero];linarith)
  have b := h x y xy 1 0 (by norm_num)
  unfold f at a
  apply center
  linarith

theorem slope {t x y : ℝ} (phase : ∃ m : ℤ, y=t*x+m) :
    1-cos (2*π*y) ≤ 2*(2*π*t)^2*(sinh (x/2))^2 := by
  obtain ⟨j,rfl⟩ := phase
  rw [show 2*π*(t*x+j)=2*(2*π*t*(x/2))+j*(2*π) by ring,
    cos_add_int_mul_two_pi,cos_two_mul_eq_one_sub]
  have c : |sin (2*π*t*(x/2))| ≤ |2*π*t*sinh (x/2)| := by
    apply Real.abs_sin_le_abs.trans
    rw [abs_mul,abs_mul (2*π*t) (sinh _),abs_sinh]
    exact mul_le_mul_of_nonneg_left (self_le_sinh_iff.mpr (abs_nonneg _)) (abs_nonneg _)
  nlinarith [sq_le_sq.mpr c]

theorem finite {R : ℝ → ℝ → Prop} {t k : ℝ}
    (common : ∀ x y, R x y → ∃ j : ℤ, y=t*x+j)
    (hk : 1≤k) (cost : 2*|2*π*t| *k ≤ k^2-1) : Phases R k := by
  intro x y h
  rw [Gain.sharp (cosh_pos _).le hk (cos_sq_add_sin_sq _),
    one_pow, show cosh (x/2)^2-1=sinh (x/2)^2 by linarith [cosh_sq_sub_sinh_sq (x/2)]]
  have pos : 0≤k := by linarith
  have b := (sq_le_sq₀ (by positivity) (by nlinarith)).mpr cost
  rw [mul_pow,mul_pow,sq_abs] at b
  have u := mul_le_mul_of_nonneg_left (slope (common x y h)) (sq_nonneg k)
  have v := mul_le_mul_of_nonneg_right b (sq_nonneg (sinh (x/2)))
  linarith only [u,v]

theorem one (R : ℝ → ℝ → Prop) (a : Turns.Tests R) :
    (∃ k : ℝ, 1 ≤ k ∧ Phases R k) ↔
    (∃ t : ℝ, ∀ x y, R x y → ∃ j : ℤ, y=t*x+j) := by
  constructor
  · rintro ⟨k,_,h⟩
    obtain ⟨d,p,g⟩ := near h
    exact Turns.common a g p
  · rintro ⟨t,h⟩
    let r := |2*π*t|
    let k := r+Real.sqrt (1+r^2)
    have z : 1≤k := by
      have t0 : 1≤Real.sqrt (1+r^2) := by
        apply (Real.le_sqrt (by norm_num) (by positivity)).mpr
        nlinarith
      exact t0.trans (le_add_of_nonneg_left (abs_nonneg _))
    exact ⟨k,z,finite h z ((Gain.solve z (abs_nonneg _)).mpr le_rfl)⟩

end TimeLaw

#print axioms TimeLaw.center
#print axioms TimeLaw.near
#print axioms TimeLaw.slope
#print axioms TimeLaw.finite
#print axioms TimeLaw.one
