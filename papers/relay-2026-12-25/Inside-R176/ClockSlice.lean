import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- The scalar part of the curvature comparison. A and D are the two
   isotropic response coefficients of the unit-clock representative. -/
noncomputable section
namespace ClockSlice

theorem chart (a d ax dx u w : ℝ)
    (tangent : a * u + d * w = 0) :
    a * (ax * u + dx * w) = -(d * ax - a * dx) * w := by
  linear_combination ax * tangent

theorem rate {a y : ℝ → ℝ} {t d ax dx u w : ℝ}
    (ha : HasDerivAt a (ax * u + dx * w) t)
    (hy : HasDerivAt y w t)
    (tangent : a t * u + d * w = 0) :
    HasDerivAt (fun z => (a z / 2)^2 + (d * ax - a t * dx) / 2 * y z) 0 t := by
  have p := ha.div_const (2 : ℝ)
  simp only [sq]
  convert (p.mul p).add (hy.const_mul ((d * ax - a t * dx) / 2)) using 1
  linear_combination -(ax / 2) * tangent

theorem conserved (B l C v z m y H : ℝ)
    (shell : y + l*z + C*z^2/2 + m = 0)
    (tick : 2*v*H = l+C*z)
    (zero : B = l^2 - 2*C*m) :
    4*v^2*H^2 + 2*C*y = B := by
  linear_combination (2*v*H + (l+C*z)) * tick + 2*C*shell - zero

theorem chord (B C v y₁ y₂ H₁ H₂ : ℝ)
    (e₁ : 4*v^2*H₁^2 + 2*C*y₁ = B)
    (e₂ : 4*v^2*H₂^2 + 2*C*y₂ = B) :
    2*v^2*(H₂^2-H₁^2) = -C*(y₂-y₁) := by
  linear_combination (e₂ - e₁) / 2

theorem finiteSign (C v y₁ y₂ H₁ H₂ : ℝ)
    (tick : v ≠ 0)
    (law : 2*v^2*(H₂^2-H₁^2) = -C*(y₂-y₁))
    (curved : y₁ < y₂) :
    H₁^2 < H₂^2 ↔ 0 < -2*C := by
  have p : 0 < 2*v^2 := mul_pos (by norm_num) (sq_pos_of_ne_zero tick)
  rw [← sub_pos, ← mul_pos_iff_of_pos_left p, law,
      mul_pos_iff_of_pos_right (sub_pos.mpr curved)]
  constructor <;> intro h <;> linarith

theorem unchanged (v H₁ H₂ c : ℝ) (hv : v ≠ 0)
    (p : 2*v*H₁ = c) (q : 2*v*H₂ = c) : H₁^2 = H₂^2 := by
  rw [mul_left_cancel₀ (mul_ne_zero (by norm_num) hv) (p.trans q.symm)]

theorem calibrated (C r k : ℝ) (hk : k ≠ 0)
    (conversion : k^2 = -2*C) (time : 2*r^2 = -C) :
    (2*r/k)^2 = 1 := by
  rw [div_pow, div_eq_iff (pow_ne_zero 2 hk)]
  linarith


open Filter Topology

theorem continuation {f : ℝ → ℝ} (hc : Continuous f)
    (hl : ∀ t, f t ≠ 0 → ∀ᶠ x in 𝓝 t, f x = f t)
    (p q : ℝ) : f p = f q := by
  have aux : ∀ t, f t ≠ 0 → ∀ x, f x = f t := by
    intro t ht
    have cc : IsClopen {x | f x = f t} := by
      refine ⟨isClosed_eq hc continuous_const, isOpen_iff_mem_nhds.mpr ?_⟩
      intro x hx
      change f x = f t at hx
      exact (hl x (by rwa [hx])).mono (fun _ h => h.trans hx)
    have a := cc.eq_univ ⟨t, rfl⟩
    intro x
    exact show x ∈ {z | f z = f t} by rw [a]; trivial
  by_cases hp : f p = 0
  · by_cases hq : f q = 0
    · exact hp.trans hq.symm
    · exact aux q hq p
  · exact (aux p hp q).symm

theorem comparison {a y τ : ℝ → ℝ}
    (hc : Continuous τ)
    (hl : ∀ t, τ t ≠ 0 → ∀ᶠ x in 𝓝 t, τ x = τ t)
    (jets : ∀ t, ∃ d ax dx u w : ℝ, HasDerivAt a (ax * u + dx * w) t ∧
      HasDerivAt y w t ∧ a t * u + d * w = 0 ∧ τ t = d * ax - a t * dx)
    (p q : ℝ) :
    2 * ((a q / 2)^2 - (a p / 2)^2) = -τ p * (y q - y p) := by
  let F : ℝ → ℝ := fun z => (a z / 2)^2 + τ p / 2 * y z
  have hf : ∀ t, HasDerivAt F 0 t := by
    intro t
    obtain ⟨d, ax, dx, u, w, ha, hy, tang, eq⟩ := jets t
    unfold F
    rw [continuation hc hl p t, eq]
    exact rate ha hy tang
  have he : F q = F p := is_const_of_deriv_eq_zero
    (fun t => (hf t).differentiableAt) (fun t => (hf t).deriv) q p
  unfold F at he
  linear_combination 2 * he

theorem thirds (τ a b c x y z : ℝ)
    (ab : 2 * (b - a) = -τ * (y - x))
    (ac : 2 * (c - a) = -τ * (z - x)) :
    (b - a) * (z - x) = (c - a) * (y - x) := by
  linear_combination (z - x) / 2 * ab - (y - x) / 2 * ac

theorem mark (x x₁ y y₁ b : ℝ) (h : y ≠ y₁)
    (hb : b = (x-x₁)/(y-y₁)) : x₁ + b*(y-y₁) = x := by
  rw [hb, div_mul_cancel₀ _ (sub_ne_zero.mpr h)]
  ring

theorem tensor (C v P Q h : ℝ) (hv : v ≠ 0)
    (metric : v*P = -2*C*Q) (momentum : 4*v*Q = h) :
    P = (-C / (2*v^2)) * h := by
  field_simp
  linear_combination 2*v*metric - C*momentum

theorem matchWave (C v h₁ h₂ y₁ y₂ c : ℝ) (hv : v ≠ 0)
    (ch : 2*v^2*(h₂-h₁) = -C*(y₂-y₁))
    (wave : 2*v^2*c = -C) :
    h₂-h₁ = c*(y₂-y₁) := by
  apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) (pow_ne_zero 2 hv))
  linear_combination ch - (y₂-y₁)*wave

theorem annulus (R dR a da : ℝ) (nz : dR ≠ 0) :
    R*da+2*dR*(a-(a+R*da/(2*dR))) = 0 := by
  field_simp
  ring

theorem energy (C v z m y H w : ℝ)
    (shell : y + C*z^2/2 + m/3 = 0)
    (tick : 2*v*H = C*z)
    (tensorLaw : 2*v^2*w = -C)
    (hv : v ≠ 0) (hw : w ≠ 0) :
    3 * (H^2 / w - y) = m := by
  have e : H^2 = w*(y+m/3) := by
    apply mul_left_cancel₀ (show (4 : ℝ)*v^2 ≠ 0 by positivity)
    linear_combination (2*v*H+C*z)*tick + 2*C*shell - 2*(y+m/3)*tensorLaw
  rw [e, mul_div_cancel_left₀ _ hw]
  ring

theorem clocks (H w r : ℝ) (hr : r ≠ 0) :
    (H/r)^2 / (w/r^2) = H^2 / w := by
  rw [div_pow, div_div_div_cancel_right₀ (pow_ne_zero 2 hr)]

theorem equalSource (H₁ H₂ w₁ w₂ y₁ y₂ m₁ m₂ : ℝ)
    (a : 3 * (H₁^2 / w₁ - y₁) = m₁)
    (b : 3 * (H₂^2 / w₂ - y₂) = m₂) :
    H₂^2 / w₂ - H₁^2 / w₁ = y₂ - y₁ ↔ m₂ = m₁ := by
  constructor <;> intro h <;> linarith


/- One shift-invariant scalar, C=-2, lambda = log V. -/
theorem track {q v c m : ℝ → ℝ} {t a b : ℝ}
    (hv : HasDerivAt v (a * (-q t)) t)
    (hc : HasDerivAt c b t)
    (hm : HasDerivAt m (v t * (-q t)) t)
    (unit : ∀ x, c x * v x = 1) (f : ℝ) (flux : v t * f = q t) :
    HasDerivAt m (-(q t / c t)) t ∧ b = c t * (a * f) := by
  have hn : v t ≠ 0 := fun h => by simpa [h] using unit t
  have cn : c t ≠ 0 := fun h => by simpa [h] using unit t
  have xy := (hc.mul hv).unique (show HasDerivAt (fun x => c x * v x) 0 t by
    simp_rw [unit]
    exact hasDerivAt_const _ _)
  constructor
  · have r : v t * (-q t) = -(q t / c t) := by
      field_simp
      linear_combination -q t * unit t
    rw [← r]
    exact hm
  · apply mul_right_cancel₀ hn
    linear_combination xy - c t * a * flux

theorem pairResponse (q A D : ℝ) (positive : q^2 + A ≠ 0)
    (h : (q^2 + A) * D = A) : D = A / (q^2 + A) := by
  rw [eq_div_iff positive, mul_comm]
  exact h

theorem anySpeed (r : ℝ) (hr : r < 1) :
    (4*r/(1-r)) / (4 + 4*r/(1-r)) = r := by
  have hp : 0 < 1-r := by linarith
  have d : 4 + 4*r/(1-r) = 4/(1-r) := by field_simp; ring
  rw [d,div_div_div_cancel_right₀ hp.ne']
  ring

theorem characteristic (p pp s : ℝ) (hp : p ≠ 0) :
    p - 2*s*pp/p^2 = p * (1 - 2*s*pp/p^3) ∧
    2/p - p*(1/p^2) = 1/p := by
  constructor <;> field_simp
  ring

theorem sourceMomentum (q c v slope : ℝ) (hc : c*v = 1)
    (measured : slope = -q*v) : q = -c*slope := by
  rw [measured]
  linear_combination -q * hc

theorem clockScale (r c v : ℝ) (hr : r ≠ 0) (hv : c * v = 1) :
    c / r * (r * v) = 1 := by
  field_simp
  exact hv

end ClockSlice

#print axioms ClockSlice.chart
#print axioms ClockSlice.rate
#print axioms ClockSlice.conserved
#print axioms ClockSlice.chord
#print axioms ClockSlice.finiteSign
#print axioms ClockSlice.unchanged
#print axioms ClockSlice.calibrated
#print axioms ClockSlice.continuation
#print axioms ClockSlice.comparison
#print axioms ClockSlice.thirds
#print axioms ClockSlice.mark
#print axioms ClockSlice.tensor
#print axioms ClockSlice.matchWave
#print axioms ClockSlice.annulus
#print axioms ClockSlice.energy
#print axioms ClockSlice.clocks
#print axioms ClockSlice.equalSource
#print axioms ClockSlice.track
#print axioms ClockSlice.pairResponse
#print axioms ClockSlice.anySpeed
#print axioms ClockSlice.characteristic
#print axioms ClockSlice.sourceMomentum
#print axioms ClockSlice.clockScale
