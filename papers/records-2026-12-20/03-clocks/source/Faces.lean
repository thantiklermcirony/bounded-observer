import Mathlib

/-!
# Normal shifts, moving cell means and their cotangent pairing

Faces are indexed by their left cells on a finite periodic chain. The normal
is evaluated at a straight spacelike edge. The transported scalar is fixed
while the cell endpoints move. The choice of arithmetic face traces and the
averaging of the normal lapses are explicit kinematic inputs.
-/

noncomputable section
namespace MovingFaces

open MeasureTheory

def normalX (h u : ℝ) : ℝ := u / Real.sqrt (h ^ 2 - u ^ 2)

theorem normal_deriv {h : ℝ} (hh : 0 < h) :
    HasDerivAt (normalX h) (1 / h) 0 := by
  have d := ((hasDerivAt_id' (0 : ℝ)).pow 2).const_sub (h ^ 2)
  have ne : h ^ 2 - (0 : ℝ) ^ 2 ≠ 0 := by simpa using pow_ne_zero 2 hh.ne'
  have sq : Real.sqrt (h ^ 2 - (0 : ℝ) ^ 2) = h := by
    rw [zero_pow (by decide : 2 ≠ 0), sub_zero, Real.sqrt_sq hh.le]
  refine ((hasDerivAt_id' (0 : ℝ)).div (d.sqrt ne) (by
    change Real.sqrt (h ^ 2 - (0 : ℝ) ^ 2) ≠ 0
    rw [sq]
    exact hh.ne')).congr_deriv ?_
  simp only [Pi.pow_apply, sq, zero_mul, sub_zero, one_mul]
  field_simp

/-- Under endpoint time displacements t*l and t*r, the gap changes by t*(r-l). -/
theorem tilted_deriv {h : ℝ} (hh : 0 < h) (l r : ℝ) :
    HasDerivAt (fun t => normalX h (t * (r - l))) ((r - l) / h) 0 := by
  have d := (hasDerivAt_id' (0 : ℝ)).mul_const (r - l)
  have a := (normal_deriv hh).comp_of_eq 0 d (by simp)
  simp only [Function.comp_def] at a
  refine a.congr_deriv ?_
  ring

/-- With prescribed face values, a piecewise-linear profile through this
midpoint has mean c by the two trapezoidal areas. -/
theorem midpoint_mean (left right c : ℝ) :
    (left + 2 * (2 * c - (left + right) / 2) + right) / 4 = c := by ring

/-- The derivative includes the change of the cell width in the denominator.
The integral is oriented and the width stays positive near zero. -/
theorem moving_mean {h : ℝ} (hh : 0 < h) (l r c : ℝ) (f : ℝ → ℝ)
    (cf : Continuous f) (avg : (∫ x in (0 : ℝ)..h, f x) = h * c) :
    HasDerivAt (fun t : ℝ => (∫ x in t*l..h + t*r, f x) / (h + t * (r-l)))
      ((r * (f h - c) - l * (f 0 - c)) / h) 0 := by
  let F := fun z : ℝ => ∫ x in (0 : ℝ)..z, f x
  have dF : ∀ z, HasDerivAt F (f z) z := fun z =>
    intervalIntegral.integral_hasDerivAt_right (cf.intervalIntegrable 0 z)
      cf.stronglyMeasurable.stronglyMeasurableAtFilter cf.continuousAt
  have split (t : ℝ) : (∫ x in t*l..h + t*r, f x) = F (h + t*r) - F (t*l) := by
    apply eq_sub_of_add_eq'
    exact intervalIntegral.integral_add_adjacent_intervals
      (cf.intervalIntegrable 0 (t*l)) (cf.intervalIntegrable (t*l) (h+t*r))
  simp_rw [split]
  have right := (dF h).comp_of_eq 0 (((hasDerivAt_id' (0 : ℝ)).mul_const r).const_add h) (by simp)
  have left := (dF 0).comp_of_eq 0 ((hasDerivAt_id' (0 : ℝ)).mul_const l) (by simp)
  simp only [Function.comp_def] at right left
  have width := ((hasDerivAt_id' (0 : ℝ)).mul_const (r-l)).const_add h
  refine ((right.sub left).div width (by simp [hh.ne'])).congr_deriv ?_
  simp [F, avg]
  field_simp
  ring

variable {V : Type*} (e : Equiv.Perm V) (h : ℝ) (N M φ p : V → ℝ)

def face (i : V) : ℝ := (φ i + φ (e i)) / 2
def slope (i : V) : ℝ := (φ (e i) - φ i) / h
def density (i : V) : ℝ := p i / h

def shift (i : V) : ℝ :=
  face e N i * slope e h M i - face e M i * slope e h N i

/-- The two face advances use the mean lapse and opposite normal variations. -/
theorem shift_from_normal (hh : 0 < h) (i : V) :
    HasDerivAt (fun t => face e N i * normalX h (t * (M (e i) - M i)) -
      face e M i * normalX h (t * (N (e i) - N i))) (shift e h N M i) 0 :=
  ((tilted_deriv hh (M i) (M (e i))).const_mul (face e N i)).sub
    ((tilted_deriv hh (N i) (N (e i))).const_mul (face e M i))

theorem shift_eq (i : V) :
    shift e h N M i = (N i * M (e i) - M i * N (e i)) / h := by
  unfold shift face slope
  ring

def change (i : V) : ℝ :=
  (shift e h N M i * (face e φ i - φ i) -
   shift e h N M (e.symm i) * (face e φ (e.symm i) - φ i)) / h

theorem cell_deriv (hh : 0 < h) (i : V) (f : ℝ → ℝ)
    (cf : Continuous f) (avg : (∫ x in (0 : ℝ)..h, f x) = h * φ i)
    (left : f 0 = face e φ (e.symm i)) (right : f h = face e φ i) :
    HasDerivAt (fun t : ℝ =>
      (∫ x in t * shift e h N M (e.symm i)..h + t * shift e h N M i, f x) /
        (h + t * (shift e h N M i - shift e h N M (e.symm i))))
      (change e h N M φ i) 0 := by
  simpa only [left, right, change] using moving_mean hh (shift e h N M (e.symm i))
    (shift e h N M i) (φ i) f cf avg

theorem cell_split (i : V) :
    p i * change e h N M φ i =
      shift e h N M i * slope e h φ i * p i / 2 +
      shift e h N M (e.symm i) * slope e h φ (e.symm i) * p (e (e.symm i)) / 2 := by
  simp only [change, face, slope, Equiv.apply_symm_apply]
  ring

theorem cotangent_pairing [Fintype V] :
    (∑ i, p i * change e h N M φ i) =
      ∑ i, (N i * M (e i) - M i * N (e i)) * slope e h φ i *
        (density h p i + density h p (e i)) / 2 := by
  simp_rw [cell_split]
  rw [Finset.sum_add_distrib,
      Equiv.sum_comp e.symm (fun i => shift e h N M i * slope e h φ i * p (e i) / 2),
      ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [shift_eq]
  unfold density
  ring

#print axioms normal_deriv
#print axioms tilted_deriv
#print axioms midpoint_mean
#print axioms moving_mean
#print axioms shift_from_normal
#print axioms shift_eq
#print axioms cell_deriv
#print axioms cell_split
#print axioms cotangent_pairing

end MovingFaces
