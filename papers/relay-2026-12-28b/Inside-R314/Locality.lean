import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Locality314
noncomputable section

/- A, D, X, Y are the real Hessian entries PQ, twice the quadratic QQ
coefficient, PL and QL. B is the specified comparison coefficient. -/

def defect (A D X Y : ℝ) : ℝ := 3*(X-Y) - (A-D)

def within (B A D X Y ε : ℝ) : Prop :=
  |A-B| ≤ ε ∧ |D+B| ≤ ε ∧ |X| ≤ ε ∧ |Y| ≤ ε

/-- Common transition terms cancel between the two probes. -/
theorem balance (a d t u A D X Y : ℝ)
    (hA : A = a+t) (hD : D = d+t) (hX : X = a/3+u) (hY : Y = d/3+u) :
    3*(X-Y) = A-D := by
  linarith

theorem forced_response (A D X Y B : ℝ) (h : 3*(X-Y) = A-D)
    (hA : A = B) (hD : D = -B) :
    |B|/3 ≤ |X| ∨ |B|/3 ≤ |Y| := by
  obtain ⟨hx, hx'⟩ := abs_le.mp (le_refl |X|)
  obtain ⟨hy, hy'⟩ := abs_le.mp (le_refl |Y|)
  have hb : |B| ≤ 3*(|X|+|Y|)/2 := by
    rw [abs_le]
    constructor <;> linarith
  rcases le_total |X| |Y| with hxy | hyx
  · right; linarith
  · left; linarith

theorem silent (A D X Y B : ℝ) (h : 3*(X-Y) = A-D)
    (hA : A = B) (hD : D = -B) (hX : X = 0) (hY : Y = 0) : B = 0 := by
  linarith

/-- Retaining the sign of the measured defect gives a tighter certificate. -/
theorem signed_error (B A D X Y ε : ℝ) (h : within B A D X Y ε) :
    |2*B + defect A D X Y| ≤ 8*ε := by
  unfold within at h
  simp only [abs_le] at h
  obtain ⟨⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩⟩ := h
  unfold defect
  rw [abs_le]
  constructor <;> linarith

theorem robust (B A D X Y ε : ℝ) (h : within B A D X Y ε) :
    2*|B| ≤ 8*ε + |defect A D X Y| := by
  obtain ⟨h₁, h₂⟩ := abs_le.mp (signed_error B A D X Y ε h)
  obtain ⟨h₃, h₄⟩ := abs_le.mp (le_refl |defect A D X Y|)
  have hb : |B| ≤ (8*ε + |defect A D X Y|)/2 := by
    rw [abs_le]
    constructor <;> linarith
  linarith

/-- The minimum possible common tolerance for a given signed defect is
exactly |2B+δ|/8, including for either sign of the comparison coefficient. -/
theorem feasible (B δ ε : ℝ) :
    (∃ A D X Y, defect A D X Y = δ ∧ within B A D X Y ε) ↔ |2*B+δ|/8 ≤ ε := by
  constructor
  · rintro ⟨A, D, X, Y, e, h⟩
    rw [← e]
    linarith only [signed_error B A D X Y ε h]
  · intro h
    let z := (2*B+δ)/8
    have hz : |z| ≤ ε := by
      unfold z
      rw [abs_div, abs_of_pos (show (0:ℝ) < 8 by norm_num)]
      exact h
    refine ⟨B-z, z-B, z, -z, ?_, ?_⟩
    · unfold defect z
      ring
    · unfold within
      rw [sub_right_comm B z B, sub_self, zero_sub, sub_add_cancel, abs_neg]
      exact ⟨hz, hz, hz, hz⟩

/-- At that minimum every entry is forced, even when the signed defect
is nonzero. -/
theorem unique_optimizer (B A D X Y : ℝ)
    (h : within B A D X Y (|2*B + defect A D X Y|/8)) :
    let z := (2*B + defect A D X Y)/8
    A = B-z ∧ D = z-B ∧ X = z ∧ Y = -z := by
  unfold within at h
  rcases le_total 0 (2*B + defect A D X Y) with hp | hn
  · rw [abs_of_nonneg hp] at h
    simp only [abs_le, defect] at h
    obtain ⟨⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩⟩ := h
    dsimp only [defect]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith
  · rw [abs_of_nonpos hn] at h
    simp only [abs_le, defect] at h
    obtain ⟨⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩, ⟨_, _⟩⟩ := h
    dsimp only [defect]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- Explicit zero-defect optimizer, with X = -Y = B/4. -/
theorem quarter (B ε : ℝ) :
    defect (3*B/4) (-3*B/4) (B/4) (-B/4) = 0 ∧
    (within B (3*B/4) (-3*B/4) (B/4) (-B/4) ε ↔ |B|/4 ≤ ε) := by
  constructor
  · unfold defect
    ring
  · unfold within
    rw [show 3*B/4-B = -(B/4) by ring, show -3*B/4+B = B/4 by ring,
      neg_div, abs_neg, abs_div, abs_of_pos (show (0:ℝ) < 4 by norm_num)]
    simp

/-- The linear bound on B is attained by the displayed optimizer. -/
theorem sharp_zero (B ε : ℝ) :
    (∃ A D X Y, 3*(X-Y) = A-D ∧ within B A D X Y ε) ↔ |B|/4 ≤ ε := by
  constructor
  · rintro ⟨A, D, X, Y, e, h⟩
    have t := robust B A D X Y ε h
    rw [defect, e, sub_self, abs_zero] at t
    linarith
  · intro h
    exact ⟨_, _, _, _, sub_eq_zero.mp (quarter B ε).1, (quarter B ε).2.mpr h⟩

/- Fin 3 labels the three axes. The primitive contact h is diagonal in
orientation and squeeze axis. Both transverse contacts have value g. -/
def contact (h g : ℝ) (orientation axis : Fin 3) : ℝ :=
  if orientation = axis then h else g

def cell (h g : ℝ) (axis : Fin 3) : ℝ := ∑ j : Fin 3, contact h g j axis

theorem single_axis (h g : ℝ) (axis : Fin 3) : cell h g axis = h+2*g := by
  fin_cases axis <;> simp [cell, Fin.sum_univ_three, contact] <;> ring

theorem isotropic_total (h g : ℝ) (axis : Fin 3) :
    (∑ i : Fin 3, cell h g i) = 3 * cell h g axis := by
  simp only [Fin.sum_univ_three, single_axis]
  ring

/-- The isotropic three-orientation contact sum for either probe gives
the required one-third law before the common transitions are added. -/
theorem cell_balance (hP gP hQ gQ t u : ℝ) (axis : Fin 3) :
    3*((cell hP gP axis+u) - (cell hQ gQ axis+u)) =
      ((∑ i : Fin 3, cell hP gP i)+t) - ((∑ i : Fin 3, cell hQ gQ i)+t) := by
  rw [isotropic_total hP gP axis, isotropic_total hQ gQ axis]
  ring

/-- For an axial mode supply one edge in direction zero and the two
faces with normals one and two. The selection itself is a model input. -/
def axial (hL gL hF gF : ℝ) (axis : Fin 3) : ℝ :=
  contact hL gL 0 axis + contact hF gF 1 axis + contact hF gF 2 axis

theorem axial_entries (hL gL hF gF : ℝ) :
    axial hL gL hF gF 0 = hL + 2*gF ∧
    (∑ i : Fin 3, axial hL gL hF gF i) = hL + 2*gL + 2*hF + 4*gF := by
  constructor <;> simp [Fin.sum_univ_three, axial, contact] <;> ring

theorem axial_defect (hL gL hF gF : ℝ) :
    3 * axial hL gL hF gF 0 - (∑ i : Fin 3, axial hL gL hF gF i) =
      2*((hL-gL)-(hF-gF)) := by
  obtain ⟨h₁,h₂⟩ := axial_entries hL gL hF gF
  rw [h₁,h₂]
  ring

end

#print axioms balance
#print axioms forced_response
#print axioms silent
#print axioms signed_error
#print axioms robust
#print axioms feasible
#print axioms unique_optimizer
#print axioms quarter
#print axioms sharp_zero
#print axioms single_axis
#print axioms isotropic_total
#print axioms cell_balance
#print axioms axial_entries
#print axioms axial_defect

end Locality314
