import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Tactic.Linarith
open scoped InnerProductSpace
open Complex

namespace Record390
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedSpace ℝ E] [IsScalarTower ℝ ℂ E]

structure Record (G P : E →L[ℂ] E) (u v : ℝ → E) (a b r k h : ℝ) : Prop where
  pointer : ∀ x y, ⟪x, P y⟫_ℂ = ⟪P x, y⟫_ℂ
  left : ∀ t, HasDerivAt u (-I • G (u t)) t
  right : ∀ t, HasDerivAt v (-I • G (v t)) t
  unit : ∀ t, ‖u t‖ = 1
  costL : ∀ t, ‖G (u t)‖ ≤ k
  costR : ∀ t, ‖G (v t)‖ ≤ k
  energy : ∀ x y, ⟪x, G y⟫_ℂ = ⟪G x, y⟫_ℂ
  launch : (⟪u 0, G (v 0)⟫_ℂ).re = h
  keep : ∀ t ∈ Set.Icc a b, ‖u t - P (u t)‖ ≤ r
  reject : ∀ t ∈ Set.Icc a b, ‖P (v t)‖ ≤ r

variable {G P : E →L[ℂ] E} {u v : ℝ → E} {a b r k h : ℝ}

theorem conservation (m : Record G P u v a b r k h) (t : ℝ) :
    (⟪u t, G (v t)⟫_ℂ).re = h := by
  let f := fun x => (⟪u x, G (v x)⟫_ℂ).re
  have dz (x : ℝ) : HasDerivAt f 0 x := by
    have e := (G.restrictScalars ℝ).hasFDerivAt.comp_hasDerivAt x (m.right x)
    have g := reCLM.hasFDerivAt.comp_hasDerivAt x ((m.left x).inner ℂ e)
    simp [Function.comp_def,inner_smul_left,inner_smul_right,m.energy (u x)] at g
    exact g
  have eq (x y : ℝ) (xy : x < y) : f y = f x := by
    obtain ⟨c,_,l⟩ := exists_hasDerivAt_eq_slope f (fun _ => 0) xy
      (fun t _ => (dz t).continuousAt.continuousWithinAt) (fun t _ => dz t)
    exact sub_eq_zero.mp ((div_eq_zero_iff.mp l.symm).resolve_right (sub_ne_zero.mpr xy.ne'))
  have v0 : f t = f 0 := by
    rcases lt_trichotomy t 0 with l|l|l
    · exact (eq t 0 l).symm
    · rw [l]
    · exact eq 0 t l
  exact v0.trans m.launch

theorem rate (m : Record G P u v a b r k h) (t : ℝ) :
    HasDerivAt (fun x => (⟪u x, P (v x)⟫_ℂ).im)
      ((⟪G (u t), P (v t)⟫_ℂ).re - (⟪u t, P (G (v t))⟫_ℂ).re) t := by
  have e := (P.restrictScalars ℝ).hasFDerivAt.comp_hasDerivAt t (m.right t)
  have g := imCLM.hasFDerivAt.comp_hasDerivAt t ((m.left t).inner ℂ e)
  simp [Function.comp_def,inner_smul_left,inner_smul_right] at g
  rw [sub_eq_neg_add]
  exact g

omit [IsScalarTower ℝ ℂ E] in
theorem edge (m : Record G P u v a b r k h) {t : ℝ} (w : t ∈ Set.Icc a b) :
    |(⟪u t, P (v t)⟫_ℂ).im| ≤ r := by
  refine (abs_im_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
  rw [m.unit,one_mul]
  exact m.reject t w

theorem error (m : Record G P u v a b r k h) {t : ℝ} (w : t ∈ Set.Icc a b) :
    |h + ((⟪G (u t), P (v t)⟫_ℂ).re - (⟪u t, P (G (v t))⟫_ℂ).re)| ≤ 2*k*r := by
  rw [← conservation m t,m.pointer (u t),show
    (⟪u t, G (v t)⟫_ℂ).re + ((⟪G (u t), P (v t)⟫_ℂ).re - (⟪P (u t), G (v t)⟫_ℂ).re) =
      (⟪u t - P (u t), G (v t)⟫_ℂ).re + (⟪G (u t), P (v t)⟫_ℂ).re by
        rw [inner_sub_left, Complex.sub_re]; ring]
  refine (abs_add_le _ _).trans ?_
  have a₁ := (abs_re_le_norm _).trans ((norm_inner_le_norm (𝕜 := ℂ) (u t - P (u t)) (G (v t))).trans
    (mul_le_mul (m.keep t w) (m.costR t) (norm_nonneg _) ((norm_nonneg _).trans (m.keep t w))))
  have a₂ := (abs_re_le_norm _).trans ((norm_inner_le_norm (𝕜 := ℂ) (G (u t)) (P (v t))).trans
    (mul_le_mul (m.costL t) (m.reject t w) (norm_nonneg _) ((norm_nonneg _).trans (m.costL t))))
  linarith

theorem window (m : Record G P u v a b r k h) (ab : a < b) :
    |h| ≤ 2*k*r + 2*r/(b-a) := by
  obtain ⟨c,hc,eq⟩ := exists_hasDerivAt_eq_slope
    (fun x => (⟪u x, P (v x)⟫_ℂ).im)
    (fun t => (⟪G (u t), P (v t)⟫_ℂ).re - (⟪u t, P (G (v t))⟫_ℂ).re)
    ab (fun t _ => (rate m t).continuousAt.continuousWithinAt) (fun t _ => rate m t)
  have d := error m (Set.Ioo_subset_Icc_self hc)
  rw [eq] at d
  have e := abs_le.mp (edge m (Set.left_mem_Icc.mpr ab.le))
  have z := abs_le.mp (edge m (Set.right_mem_Icc.mpr ab.le))
  have slope : |((⟪u b, P (v b)⟫_ℂ).im - (⟪u a, P (v a)⟫_ℂ).im)/(b-a)| ≤ 2*r/(b-a) := by
    rw [abs_div,abs_of_pos (sub_pos.mpr ab)]
    apply div_le_div_of_nonneg_right _ (sub_nonneg.mpr ab.le)
    apply abs_le.mpr
    constructor <;> linarith
  rw [abs_le] at d slope ⊢
  constructor <;> linarith

theorem price {G' : E →L[ℂ] E} {u' v' : ℝ → E} {h' B : ℝ}
    (m : Record G P u v a b r k h) (n : Record G' P u' v' a b r k h')
    (ab : a < b) (gap : h - h' = B) :
    B ≤ 4*k*r + 4*r/(b-a) := by
  have l := abs_le.mp (window m ab)
  have z := abs_le.mp (window n ab)
  rw [show 4*r/(b-a) = 2*(2*r/(b-a)) by ring]
  linarith

end Record390
#print axioms Record390.conservation
#print axioms Record390.rate
#print axioms Record390.edge
#print axioms Record390.error
#print axioms Record390.window
#print axioms Record390.price
