import Selection
import Calibration

namespace Escape
noncomputable section

/- This is the block-reduced certificate. The role of the phase inequality in
   the spin-zero support is specified in Selection/README.md. -/
theorem locked_minimum (d e p q F K a w g : ℝ)
    (he : 0 ≤ e) (hf : F ≤ 1) (hk : K ≤ 1) (ha : 0 ≤ a) (hw : 0 ≤ w)
    (index : w = 0 → 1 ≤ p ∧ p+2 ≤ q ∧ 4*d+2*e+1/4 ≤ p^2 ∧ q^2=10*d+2*e+1/4)
    (ok : Calibration.loss (Calibration.left a g) (Calibration.right F g)
      (Calibration.cross F K a w) = 0) :
    F = 1 ∧ K = 1 ∧ 30 ≤ 2*(5*d+e) ∧
      (2*(5*d+e)=30 → d=3 ∧ e=0 ∧ p=7/2 ∧ q=11/2) := by
  obtain ⟨f,k,_,m⟩ := (Calibration.locks F K a w g hf hk ha hw).mp ok
  obtain ⟨h1,gap,l,r⟩ := index m
  exact ⟨f,k,(Selection.phase_lock_cost he h1 gap l r).2⟩

theorem bracket (a b u s v e : ℝ)
    (hu : 0 ≤ u)
    (h : |s-u*a| ≤ u^2*b) (hub : u ≤ v) (hb : 0 ≤ b)
    (hs : 0 ≤ s) (ha : 0 ≤ a) (hend : (v*a+v^2*b)^2 ≤ e) :
    s^2 ≤ e := by
  have m : s ≤ u*a+u^2*b := by linarith [(abs_le.mp h).2]
  have g : u^2 ≤ v^2 := by nlinarith
  have r : s ≤ v*a+v^2*b := by
    linarith [mul_le_mul_of_nonneg_right hub ha,mul_le_mul_of_nonneg_right g hb]
  exact le_trans (pow_le_pow_left₀ hs r 2) hend

theorem finite_read (miss w : ℝ) :
    Calibration.loss (1/8+miss/8) (3/8-miss/8) ((1-miss)/4+w/18) =
      miss+w/3 := by
  unfold Calibration.loss
  ring

theorem late_law (c : ℝ) :
    let miss := 18*c
    let w := 324*c
    let shift := -miss/4+w/18
    w = 18*miss ∧ miss+w/3=7*miss ∧ shift=3*miss/4 := by
  dsimp
  constructor
  · ring
  constructor <;> ring

theorem energy_area (factor : ℝ) (h : 1 ≤ factor) :
    9/16 ≤ (9/2)*factor/8 ∧ 9/4 ≤ 18*factor/8 ∧
      63/4 ≤ (18+324/3)*factor/8 := by
  constructor
  · linarith
  constructor <;> linarith

theorem offset_rival (b d e z2 : ℝ) (hb : b= -55/12) (hd : d=4/3)
    (he : e=0) (hz : z2=41/96) :
    2*(5*d+e) < 30 ∧ b+4*d+2*e = 3/4 ∧ b+10*d+2*e = 35/4 ∧
    8*z2 = b+6*d+2*e ∧ z2 < d^2 := by
  rw [hb,hd,he,hz]
  norm_num

end
end Escape

#print axioms Escape.locked_minimum
#print axioms Escape.bracket
#print axioms Escape.finite_read
#print axioms Escape.late_law
#print axioms Escape.energy_area
#print axioms Escape.offset_rival
