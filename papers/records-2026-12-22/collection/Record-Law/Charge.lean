import Mathlib
open Set Filter Topology
namespace Charge
theorem compensation (r R t c d0 d1 : ℝ) (hr : r ≠ 0)
    (clock : R+r*d0 = 0) (rod : d1+t*d0 = 0) :
    d1+c*d0 = (t-c)*R/r := by
  apply (eq_div_iff hr).mpr
  linear_combination r*rod + (c-t)*clock

theorem density (b db f df r dr : ℝ) (hr : r ≠ 0) :
    (2*b*((df*r-f*dr)/r^2)+(f/r)*db)/r =
    2*(b/r^2)*df+f*(db/r^2-2*b*dr/r^3) := by
  field_simp
  ring

theorem tilt (w : ℝ) (R : ℝ → ℝ) (hc : ContinuousAt R 0) :
    HasDerivAt (fun t => t*w*R t) (w*R 0) 0 := by
  rw [hasDerivAt_iff_tendsto_slope_zero]
  simp only [zero_add,zero_mul,sub_zero,smul_eq_mul]
  apply ((continuousAt_const.mul hc : ContinuousAt (fun t => w*R t) 0).tendsto.mono_left
    nhdsWithin_le_nhds).congr'
  filter_upwards [self_mem_nhdsWithin] with t ht
  have h : t ≠ 0 := ht
  field_simp
  rfl

theorem ramp (j divj w a L : ℝ) (hL : L ≠ 0) :
    L/2 * (w*(2*j/L+a*divj) - (a*w)*divj) = w*j := by
  field_simp
  ring

theorem recover {ι : Type} (J D₁ D₂ : ι → ℝ) (L : ℝ)
    (h : ∀ i, D₁ i = D₂ i)
    (id : ∀ i, L/2 * (D₁ i - D₂ i) = J i) :
    J = 0 := by
  funext i
  simpa [h] using (id i).symm

theorem error (x y p q e₁ e₂ : ℝ) (h : |x-p| ≤ e₁) (k : |y-q| ≤ e₂) :
    |(x-y)-(p-q)| ≤ e₁+e₂ := by
  rw [show x-y-(p-q)=x-p-(y-q) by ring]
  exact (abs_sub _ _).trans (add_le_add h k)

#print axioms compensation
#print axioms density
#print axioms tilt
#print axioms ramp
#print axioms recover
#print axioms error
end Charge
