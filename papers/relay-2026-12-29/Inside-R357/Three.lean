import Calibrate

/-! Three unmonitored waiting lengths for a two-phase launch.
    The launch weight and gap are unknown. -/
namespace Three357
open Calibrate357
open scoped ComplexConjugate
noncomputable section

def yes (h : ℝ) (w : ℂ) (k : ℕ) := 1-h*(1-(w^k).re)

def ratio (h : ℝ) (w : ℂ) := (1-yes h w 2)/(1-yes h w 1)

variable {h g r : ℝ} {w u : ℂ}

theorem first (h : ℝ) (w : ℂ) : 1-yes h w 1 = h*(1-w.re) := by
  simp [yes]

theorem second (h : ℝ) (w : ℂ) :
    1-yes h w 2 = h*(1-w.re^2+w.im^2) := by
  simp only [yes,pow_two,Complex.mul_re]
  ring

theorem third (h : ℝ) (w : ℂ) :
    1-yes h w 3 = h*(1-w.re^3+3*w.re*w.im^2) := by
  simp only [yes,pow_succ,pow_zero,one_mul,Complex.mul_re,Complex.mul_im]
  ring

theorem ratio_eq (hh : 0 < h) (hw : w.re < 1) (e : ratio h w = r) :
    1-w.re^2+w.im^2 = r*(1-w.re) := by
  rw [ratio,first,second] at e
  have a := (div_eq_iff (mul_pos hh (sub_pos.mpr hw)).ne').mp e
  exact mul_left_cancel₀ hh.ne' (a.trans (by ring : r*(h*(1-w.re)) = h*(r*(1-w.re))))

theorem upper (hh : 0 < h) (hw : w.re < 1) (e : ratio h w = r) :
    1+w.re ≤ r := by
  apply le_of_mul_le_mul_right _ (sub_pos.mpr hw)
  rw [←ratio_eq hh hw e]
  nlinarith [sq_nonneg w.im]

theorem third_ratio (hh : 0 < h) (hw : w.re < 1) (e : ratio h w = r) :
    (1-yes h w 3)/(1-yes h w 1) = 1+(3*r-2)*w.re-2*w.re^2 := by
  rw [first,third]
  apply (div_eq_iff (mul_pos hh (sub_pos.mpr hw)).ne').mpr
  linear_combination 3*h*w.re*(ratio_eq hh hw e)

theorem triple (hh : 0 < h) (hg : 0 < g) (hw : w.re < 1) (hu : u.re < 1)
    (a : yes h w 1 = yes g u 1) (b : yes h w 2 = yes g u 2) (c : yes h w 3 = yes g u 3) :
    h = g ∧ (w = u ∨ w = conj u) := by
  have e : ratio g u = ratio h w := by rw [ratio,ratio,a,b]
  have p := third_ratio hh hw rfl
  rw [a,c,third_ratio hg hu e] at p
  have pos : 0 < 3*ratio h w-2-2*u.re-2*w.re := by
    linarith [upper hh hw rfl, upper hg hu e]
  have eq : (u.re-w.re)*(3*ratio h w-2-2*u.re-2*w.re) = 0 := by
    linear_combination p
  have rev := sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_right pos.ne')
  have h1 := first h w
  rw [a,first,rev] at h1
  have f := ratio_eq hg hu e
  rw [rev] at f
  have m : (w.im-u.im)*(w.im+u.im) = 0 := by
    nlinarith [ratio_eq hh hw rfl]
  refine ⟨(mul_right_cancel₀ (sub_pos.mpr hw).ne' h1).symm,?_⟩
  rcases mul_eq_zero.mp m with z|z
  · exact Or.inl (Complex.ext rev.symm (sub_eq_zero.mp z))
  · apply Or.inr
    apply Complex.ext
    · exact rev.symm
    · rw [Complex.conj_im]
      linarith

theorem visible {q : ℝ} {z : ℂ} (ha : allowed q) (hz : ‖z‖ = 1) (hn : z ≠ 1) :
    (response q z).re < 1 := by
  have t : z.re < 1 := lt_of_le_of_ne (bounds hz).2 (fun e => hn (pole hz e))
  have k : 0 < 1+q+2*q*z.re := by
    nlinarith [ha.room,mul_nonneg ha.1 (show 0 ≤ 1+z.re by linarith [(bounds hz).1])]
  rw [real_part q hz]
  nlinarith [mul_pos (sub_pos.mpr t) k]

theorem three_readings {q p : ℝ} {x y : ℂ}
    (hq : allowed q) (hp : allowed p) (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (nx : x ≠ 1) (ny : y ≠ 1) (hh : 0 < h) (hg : 0 < g)
    (obs : ∀ k : ℕ, 1 ≤ k → k ≤ 3 →
      yes h (response q x) k = yes g (response p y) k) :
    q = p ∧ h = g ∧ (x = y ∨ x = conj y) := by
  obtain ⟨weights,phases⟩ := triple hh hg (visible hq hx nx) (visible hp hy ny)
    (obs 1 le_rfl (by decide)) (obs 2 (by decide) (by decide)) (obs 3 (by decide) le_rfl)
  have ne := mt (detect_one hq hx).mp nx
  rcases phases with e|e
  · obtain ⟨a,b⟩ := identifies hq hp hx hy e ne
    exact ⟨a,weights,Or.inl b⟩
  · have u : conj (response p y) = response p (conj y) := by simp [response]
    have t : ‖conj y‖ = 1 := by simpa using hy
    obtain ⟨a,b⟩ := identifies hq hp hx t (e.trans u) ne
    exact ⟨a,weights,Or.inr b⟩

end
end Three357

#print axioms Three357.first
#print axioms Three357.second
#print axioms Three357.third
#print axioms Three357.ratio_eq
#print axioms Three357.upper
#print axioms Three357.third_ratio
#print axioms Three357.triple
#print axioms Three357.visible
#print axioms Three357.three_readings
