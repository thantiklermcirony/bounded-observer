import Calibration
import Mathlib.Analysis.Complex.Basic

namespace PairLaw
noncomputable section

theorem admissible (n : ℕ) :
    (2*n+1)*(2*n+2)=2+6*n+4*n^2 ∧
    2 ≤ (2*n+1)*(2*n+2) ∧ ((2*n+1)*(2*n+2)=2 ↔ n=0) := by
  refine ⟨by ring,by nlinarith,?_⟩
  constructor
  · intro h
    nlinarith
  · intro h
    simp [h]

theorem reflection {k b : ℂ} (h : k + Complex.I*b ≠ 0) :
    let s := (k - Complex.I*b)/(k + Complex.I*b)
    Complex.I*k*(s-1) = b*(1+s) := by
  dsimp
  field_simp
  linear_combination -2*k*b*Complex.I_mul_I

theorem signed_ratio {k b : ℂ} (hb : b ≠ 0) (h : k + Complex.I*b ≠ 0) :
    (k - Complex.I*b)/(k + Complex.I*b) =
      ((-k/b)+Complex.I)/((-k/b)-Complex.I) := by
  have h2 : -k/b-Complex.I ≠ 0 := by
    intro h0
    have e := sub_eq_zero.mp h0
    rw [div_eq_iff hb] at e
    apply h
    linear_combination -e
  apply (div_eq_div_iff h h2).mpr
  field_simp
  ring

theorem recovered (c : ℝ) (hc : 0 < c)
    (u v a base : ℝ → ℝ → ℝ) (hn : ∀ x y, 0 < x → 0 < y → v x y ≠ u x y) :
    ∀ x y, 0 < x → 0 < y →
      Calibration.residual (u x y) (v x y) (a x y) (base x y)
        (Synthesis.excess (fun k => k*c) (fun _ => -1) (fun _ _ => 1) x y) = 0 := by
  apply (Calibration.inside (fun k => k*c) (fun _ => -1)
    u v a base (continuous_id.mul continuous_const) (by intro t; ring)
    (fun _ h => mul_pos h hc) (by intro t _; norm_num) hn).mpr
  exact ⟨by intro t; ring, by norm_num, fun _ _ => rfl⟩

theorem doubling_obstruction (x a : ℝ) (hx : 0 < x) (ha : 1 < a) :
    2*x*a ≠ x+x := by
  have m := mul_pos hx (sub_pos.mpr ha)
  linarith

theorem doubled_example :
    (1:ℝ)/(1+(3/2)^2) = 4/13 ∧ (1:ℝ)/(1+3^2) = 1/10 ∧
    (1:ℝ)/(1+(15/4)^2) = 16/241 ∧ (16:ℝ)/241 < 1/10 := by norm_num

end
end PairLaw

#print axioms PairLaw.admissible
#print axioms PairLaw.reflection
#print axioms PairLaw.signed_ratio
#print axioms PairLaw.recovered
#print axioms PairLaw.doubling_obstruction
#print axioms PairLaw.doubled_example
