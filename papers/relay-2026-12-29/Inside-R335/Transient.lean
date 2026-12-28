import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
R335. The real update for symmetric feedback. The one-step estimate is
pointwise. It imposes no uniform contraction factor near the boundary.
-/

namespace Transient335
noncomputable section

def p (k u : ℝ) : ℝ := (k+u)/(2*(1+k))
def D (k u : ℝ) : ℝ := 1-2*p k u*u+(p k u)^2
def F (k u : ℝ) : ℝ := ((1+(p k u)^2)*u-2*p k u)/D k u
def factor (k u : ℝ) : ℝ := 1-(1-u^2)/((1+k)*D k u)

theorem room {u : ℝ} (hu : -1 < u) (hu' : u < 0) : 0 < 1-u^2 := by
  nlinarith [mul_pos (sub_pos.mpr (show u < 1 by linarith)) (show 0 < 1+u by linarith)]

theorem denominator (k : ℝ) {u : ℝ} (hu : -1 < u) (hu' : u < 0) :
    0 < D k u := by
  unfold D
  nlinarith [room hu hu',sq_nonneg (u-p k u)]

theorem recurrence {k u : ℝ} (hk : 0 < k) (hu : -1 < u) (hu' : u < 0) :
    F k u+k = (u+k)*factor k u := by
  have h := denominator k hu hu'
  unfold F factor
  field_simp
  unfold D p
  field_simp
  ring

theorem strictFactor {k u : ℝ} (hk : 0 < k) (hu : -1 < u) (hu' : u < 0) :
    0 < factor k u ∧ factor k u < 1 := by
  have hd := denominator k hu hu'
  have hr := room hu hu'
  have h : 1-u^2 ≤ D k u := by
    unfold D
    nlinarith [sq_nonneg (u-p k u)]
  unfold factor
  constructor
  · apply sub_pos.mpr
    apply (div_lt_one (by positivity)).mpr
    nlinarith [mul_pos hk hd]
  · exact sub_lt_self _ (div_pos hr (by positivity))

theorem atFixed {k : ℝ} (hk : 0 < k) :
    factor k (-k) = k ∧ F k (-k) = -k := by
  have h : p k (-k) = 0 := by simp [p]
  unfold factor F D
  rw [h]
  constructor <;> field_simp <;> ring

/-- The error decreases strictly away from the fixed point. -/
theorem closer {k u : ℝ} (hk : 0 < k) (hu : -1 < u) (hu' : u < 0) (hne : u ≠ -k) :
    |F k u+k| < |u+k| := by
  have he := strictFactor hk hu hu'
  rw [recurrence hk hu hu', abs_mul, abs_of_pos he.1]
  apply mul_lt_of_lt_one_right _ he.2
  exact abs_pos.mpr (by intro g; apply hne; linarith)

theorem preserves {k u : ℝ} (hk : 0 < k) (hk' : k < 1) (hu : -1 < u) (hu' : u < 0) :
    -1 < F k u ∧ F k u < 0 := by
  obtain ⟨hp,hl⟩ := strictFactor hk hu hu'
  have h := recurrence hk hu hu'
  constructor
  · nlinarith [mul_pos (show 0 < u+1 by linarith) hp,
      mul_pos (sub_pos.mpr hk') (sub_pos.mpr hl)]
  · nlinarith [mul_neg_of_neg_of_pos hu' hp,mul_pos hk (sub_pos.mpr hl)]

theorem squareIdentity (k u : ℝ) :
    4*(1+k)*(k+u^2)-(k+u)^2 =
      3*(1+k)*(k+u^2) + k*(1-u)^2 := by ring

theorem derivativeGap {k : ℝ} (hk : 0 < k) (u : ℝ) :
    0 < (1+k)*(1-(p k u)^2)-(1-u^2) := by
  have he : (1+k)*(1-(p k u)^2)-(1-u^2) =
      (4*(1+k)*(k+u^2)-(k+u)^2)/(4*(1+k)) := by
    unfold p
    field_simp
    ring
  rw [he,squareIdentity]
  positivity

def rate (k u : ℝ) : ℝ :=
  (1-(p k u)^2)*((1+k)*(1-(p k u)^2)-(1-u^2))/((1+k)*(D k u)^2)

theorem derivative {k u : ℝ} (hk : 0 < k) (hu : -1 < u) (hu' : u < 0) :
    HasDerivAt (F k) (rate k u) u := by
  have hd := denominator k hu hu'
  have hi := hasDerivAt_id' u
  have hp : HasDerivAt (p k) (1/(2*(1+k))) u := (hi.const_add k).div_const _
  have h2 := hp.mul hp
  have hN := ((h2.const_add (1:ℝ)).mul hi).sub (hp.const_mul (2:ℝ))
  have hD := ((((hp.const_mul (2:ℝ)).mul hi).const_sub (1:ℝ))).add h2
  have h := hN.div hD (show 1-2*p k u*u+p k u*p k u ≠ 0 by
    rw [← sq]; exact hd.ne')
  convert h using 1
  · funext x
    simp [F,D,sq]
  · unfold rate D
    unfold D at hd
    simp only [Pi.mul_apply,Pi.sub_apply,Pi.add_apply]
    rw [← sq (p k u)]
    field_simp
    ring

theorem ratePos {k u : ℝ} (hk : 0 < k) (hu : -1 < u) (hu' : u < 0) :
    0 < rate k u := by
  have hd := denominator k hu hu'
  have hg := derivativeGap hk u
  have hp : 0 < 1-(p k u)^2 := by
    apply pos_of_mul_pos_right _ (show 0 ≤ 1+k by positivity)
    linarith [room hu hu']
  unfold rate
  exact div_pos (mul_pos hp hg) (by positivity)

theorem increasing {k : ℝ} (hk : 0 < k) : StrictMonoOn (F k) (Set.Ioo (-1) 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ioo _ _)
  · intro u hu
    exact (derivative hk hu.1 hu.2).continuousAt.continuousWithinAt
  · intro u hu
    have hh := interior_subset hu
    rw [(derivative hk hh.1 hh.2).deriv]
    exact ratePos hk hh.1 hh.2

end

#print axioms room
#print axioms denominator
#print axioms recurrence
#print axioms strictFactor
#print axioms atFixed
#print axioms closer
#print axioms preserves
#print axioms squareIdentity
#print axioms derivativeGap
#print axioms derivative
#print axioms ratePos
#print axioms increasing

end Transient335
