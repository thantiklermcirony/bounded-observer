import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Wedge
noncomputable section
abbrev Region := ℝ → ℝ → ℝ → ℝ → Prop

-- Null coordinates in the three-contact basis. No metric on the last line.
structure Input (P : Region) : Prop where
  side : ∀ {x y z w}, P x y z w → 0 ≤ x ∧ 0 ≤ y
  rays : ∀ {x y}, 0 ≤ x → 0 ≤ y → P x y 0 0
  addX : ∀ {x y z w d}, P x y z w → 0 ≤ d → P (x+d) y z w
  addY : ∀ {x y z w d}, P x y z w → 0 ≤ d → P x (y+d) z w
  scale : ∀ {t : ℝ}, 0 < t → ∀ x y z w, P x y z w ↔ P (x/t) (y/t) (z/t) (w/t)
  closedX : IsClosed {x | P x 1 0 1}
  closedY : IsClosed {y | P 0 y 0 1}
  pointed : ¬ P 0 0 0 1
  thick : ∃ x y z w, P x y z w ∧ w ≠ 0
  boost : ∀ {t : ℝ}, 0 < t → ∀ x y z w, P x y z w ↔ P (t*x) (y/t) z w
  flip : ∀ x y z w, P x y z w ↔ P x y (-z) (-w)
  other : ∀ x y z w, P x y z w ↔ P (x-4*z+4*y) y (2*y-z) (-w)

variable {P : Region}

theorem unitStep (a : Input P) (x y z w : ℝ) :
    P x y z w ↔ P (x+4*z+4*y) y (z+2*y) w := by
  have h := (a.flip x y z w).trans (a.other x y (-z) (-w))
  convert h using 2 <;> ring

theorem forward (a : Input P) {s : ℝ} (hs : 0 < s) (x y z w : ℝ) :
    P x y z w ↔ P (x+2*s*z+s^2*y) y (z+s*y) w := by
  let t := s/2
  have pos : 0 < t := by unfold t; linarith
  have h := ((a.boost pos (x/t) (t*y) z w).symm.trans
    (unitStep a (x/t) (t*y) z w)).trans (a.boost pos _ _ _ _)
  rw [mul_div_cancel₀ _ pos.ne',mul_div_cancel_left₀ _ pos.ne'] at h
  convert h using 2 <;> unfold t <;> field_simp
  ring

theorem shear (a : Input P) (s x y z w : ℝ) :
    P x y z w ↔ P (x+2*s*z+s^2*y) y (z+s*y) w := by
  rcases lt_trichotomy s 0 with hs | hs | hs
  · have h := (forward a (neg_pos.mpr hs) (x+2*s*z+s^2*y) y (z+s*y) w).symm
    convert h using 2 <;> ring
  · simp [hs]
  · exact forward a hs x y z w

theorem reduce (a : Input P) {y : ℝ} (hy : 0 < y) (x z w : ℝ) :
    P x y z w ↔ P (x*y-z^2) 1 0 w := by
  have h := (shear a (-z/y) x y z w).trans (a.boost hy _ _ _ _)
  rw [div_self hy.ne'] at h
  convert h using 2 <;> field_simp <;> ring

theorem normalize (a : Input P) {w : ℝ} (hw : w ≠ 0) (d : ℝ) :
    P d 1 0 w ↔ P (d/w^2) 1 0 1 := by
  have sign : P d 1 0 w ↔ P d 1 0 |w| := by
    rcases le_total 0 w with pos | neg
    · rw [abs_of_nonneg pos]
    · rw [abs_of_nonpos neg]
      simpa using a.flip d 1 0 w
  have h := (sign.trans (a.scale (abs_pos.mpr hw) _ _ _ _)).trans
    (reduce a (one_div_pos.mpr (abs_pos.mpr hw)) _ _ _)
  rw [div_self (abs_pos.mpr hw).ne',zero_div] at h
  rw [← sq_abs w]
  convert h using 2
  field_simp
  ring

theorem floor (a : Input P) :
    ∃ c : ℝ, 0 < c ∧ ∀ d, P d 1 0 1 ↔ c ≤ d := by
  let S := {d | P d 1 0 1}
  have ne : S.Nonempty := by
    obtain ⟨x,y,z,w,h,hw⟩ := a.thick
    have hy := (a.side h).2
    have q := (reduce a (by linarith : 0 < y+1) x z w).mp (a.addY h zero_le_one)
    exact ⟨_,(normalize a hw _).mp q⟩
  have low : BddBelow S := ⟨0,fun _ h => (a.side h).1⟩
  have hc : P (sInf S) 1 0 1 := a.closedX.csInf_mem ne low
  have good : 0 < sInf S := by
    apply lt_of_le_of_ne (a.side hc).1
    intro he
    rw [← he] at hc
    have sub : Set.Ioi (0 : ℝ) ⊆ {y | P 0 y 0 1} := by
      intro t ht
      have h := (a.boost (one_div_pos.mpr (show 0 < t from ht)) 0 1 0 1).mp hc
      simpa using h
    have z := closure_minimal sub a.closedY
    rw [closure_Ioi] at z
    exact a.pointed (z (show (0 : ℝ) ∈ Set.Ici (0 : ℝ) by simp))
  refine ⟨sInf S,good,fun d => ⟨fun h => csInf_le low h,fun h => ?_⟩⟩
  have result := a.addX hc (sub_nonneg.mpr h)
  rwa [show sInf S + (d - sInf S) = d by ring] at result

theorem positive (a : Input P) {c : ℝ} (bound : ∀ d, P d 1 0 1 ↔ c ≤ d)
    {y : ℝ} (hy : 0 < y) (x z w : ℝ) :
    P x y z w ↔ z^2+c*w^2 ≤ x*y := by
  rw [reduce a hy]
  by_cases hw : w = 0
  · subst w
    simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true,
      zero_pow, mul_zero, add_zero]
    exact ⟨fun h => sub_nonneg.mp (a.side h).1,
      fun h => a.rays (sub_nonneg.mpr h) zero_le_one⟩
  rw [normalize a hw,bound,le_div_iff₀ (sq_pos_of_ne_zero hw)]
  constructor <;> intro h <;> linarith

theorem shape (a : Input P) :
    ∃ c : ℝ, 0 < c ∧ ∀ x y z w : ℝ,
      P x y z w ↔ 0 ≤ x ∧ 0 ≤ y ∧ z^2+c*w^2 ≤ x*y := by
  obtain ⟨c,pos,bound⟩ := floor a
  refine ⟨c,pos,fun x y z w => ⟨fun h => ?_,fun h => ?_⟩⟩
  · obtain ⟨hx,hy⟩ := a.side h
    refine ⟨hx,hy,?_⟩
    rcases hy.eq_or_lt with e | f
    · subst y
      rw [mul_zero]
      by_contra! hn
      let t := (z^2+c*w^2)/(x+1)
      have ht : 0 < t := div_pos hn (by linarith)
      have r := a.addY h ht.le
      rw [zero_add] at r
      have g := (positive a bound ht x z w).mp r
      have eq : t*(x+1) = z^2+c*w^2 := div_mul_cancel₀ _ (by linarith)
      linarith
    · exact (positive a bound f x z w).mp h
  · obtain ⟨hx,hy,r⟩ := h
    rcases hy.eq_or_lt with e | f
    · subst y
      rw [mul_zero] at r
      have ez : z = 0 := by nlinarith [mul_nonneg pos.le (sq_nonneg w)]
      have ew : w = 0 := by
        by_contra ne
        linarith [mul_pos pos (sq_pos_of_ne_zero ne),sq_nonneg z]
      rw [ez,ew]
      exact a.rays hx le_rfl
    · exact (positive a bound f x z w).mpr r

end
end Wedge

#print axioms Wedge.unitStep
#print axioms Wedge.forward
#print axioms Wedge.shear
#print axioms Wedge.reduce
#print axioms Wedge.normalize
#print axioms Wedge.floor
#print axioms Wedge.positive
#print axioms Wedge.shape
