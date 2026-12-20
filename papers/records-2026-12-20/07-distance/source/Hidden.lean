import Mathlib

/-!
# Hidden Fisher directions and local scalar curvature

Three visible orthonormal coordinates. The analytic inputs are smooth
positive probabilities, vanishing first conditional derivatives at the
base point, the Riemann coordinate formula and the KL Taylor expansion.
This file checks the component contraction, a finite measurement design,
summation over all conditional labels and the sharp two-sided bounds.
-/

noncomputable section
namespace HiddenFisher

/-- Three diagonal and three off-diagonal entries of a symmetric Hessian. -/
structure Hess where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  e : ℝ
  f : ℝ

def tr (H : Hess) : ℝ := H.a + H.b + H.c
def frob (H : Hess) : ℝ :=
  H.a^2 + H.b^2 + H.c^2 + 2*(H.d^2+H.e^2+H.f^2)

/-- Product-rule contribution to the sectional curvature of an i,j
plane, with diagonal Hessian entries a,b and mixed entry d.
The metric correction has the form (dq)_i (dq)_j times a weight.
Here we omit the common weight, whose derivatives drop out at dq=0. -/
def sectionTerm (a b d : ℝ) : ℝ :=
  (a*b+d*d) - ((2*d*d)+(2*d*d))/2

def jump (H : Hess) : ℝ :=
  sectionTerm H.a H.b H.d + sectionTerm H.a H.c H.e +
  sectionTerm H.b H.c H.f

theorem contraction (H : Hess) :
    jump H = ((tr H)^2 - frob H)/2 := by
  unfold jump sectionTerm tr frob
  ring

/-- H(u,u) on a normalized cube diagonal u=(1,s,t)/sqrt(3)
where s,t take values +1 and -1. -/
def diagValue (H : Hess) (s t : ℝ) : ℝ :=
  (tr H + 2*(s*H.d + t*H.e + s*t*H.f))/3

/-- Each antipodal axis pair has weight 2/15, each opposite cube-corner
pair has weight 3/20. The quadratic terms agree at antipodes. -/
def design (H : Hess) (g : ℝ → ℝ) : ℝ :=
  2/15*(g H.a + g H.b + g H.c) +
  3/20*(g (diagValue H 1 1) + g (diagValue H 1 (-1)) +
    g (diagValue H (-1) 1) + g (diagValue H (-1) (-1)))

theorem normalized (H : Hess) : design H (fun _ => 1) = 1 := by
  unfold design
  norm_num

theorem firstMoment (H : Hess) : design H id = tr H / 3 := by
  unfold design diagValue tr
  simp only [id_eq]
  ring

theorem secondMoment (H : Hess) :
    design H (fun x => x^2) = ((tr H)^2 + 2*frob H)/15 := by
  unfold design diagValue tr frob
  ring

/-- Directional KL cost versus pooling probabilities before the KL cost.
Each expression is the coefficient of radius^4 per Hessian, before the
weight p(visible)/q(hidden | visible) is applied. -/
def separate (H : Hess) := design H (fun x => x^2) / 8
def pooled (H : Hess) := (design H id)^2 / 8

theorem invert (H : Hess) : jump H = 54*pooled H - 30*separate H := by
  rw [contraction, pooled, separate, firstMoment, secondMoment]
  ring

theorem lowerGap (H : Hess) :
    jump H + 30*separate H = 3/4*(tr H)^2 := by
  rw [invert, pooled, firstMoment]
  ring

theorem upperGap (H : Hess) :
    24*separate H - jump H =
    3/10*((H.a-H.b)^2+(H.a-H.c)^2+(H.b-H.c)^2+
      6*(H.d^2+H.e^2+H.f^2)) := by
  rw [contraction, separate, secondMoment]
  unfold tr frob
  ring

theorem bounds (H : Hess) :
    -30*separate H ≤ jump H ∧ jump H ≤ 24*separate H := by
  have hl : 0 ≤ jump H + 30*separate H := by rw [lowerGap]; positivity
  have hu : 0 ≤ 24*separate H - jump H := by rw [upperGap]; positivity
  constructor <;> linarith

theorem sharp :
    (∃ H, 0 < separate H ∧ jump H = -30*separate H) ∧
    (∃ H, 0 < separate H ∧ jump H = 24*separate H) := by
  refine ⟨⟨⟨1,-1,0,0,0,0⟩,?_⟩,⟨⟨1,1,1,0,0,0⟩,?_⟩⟩ <;>
    norm_num [separate, secondMoment, contraction, tr, frob]

variable {ι : Type} [Fintype ι]

def total (w : ι → ℝ) (H : ι → Hess) (f : Hess → ℝ) : ℝ :=
  ∑ i, w i * f (H i)

theorem totalFormula (w : ι → ℝ) (H : ι → Hess) :
    total w H jump = 54*total w H pooled - 30*total w H separate := by
  unfold total
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [invert]
  ring

theorem totalBounds {w : ι → ℝ} (hw : ∀ i, 0 ≤ w i) (H : ι → Hess) :
    -30*total w H separate ≤ total w H jump ∧
      total w H jump ≤ 24*total w H separate := by
  unfold total
  rw [Finset.mul_sum, Finset.mul_sum]
  constructor
  · apply Finset.sum_le_sum
    intro i _
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (bounds (H i)).1 (hw i)
  · apply Finset.sum_le_sum
    intro i _
    rw [mul_left_comm (24:ℝ)]
    exact mul_le_mul_of_nonneg_left (bounds (H i)).2 (hw i)

theorem cancellation (w : ι → ℝ) (H : ι → Hess) :
    total w H jump = 0 ↔ 9*total w H pooled = 5*total w H separate := by
  rw [totalFormula]
  constructor <;> intro h <;> linarith

theorem accuracy {a m da dm : ℝ} (w : ι → ℝ) (H : ι → Hess)
    (ha : |a-total w H separate| ≤ da) (hm : |m-total w H pooled| ≤ dm) :
    |54*m-30*a-total w H jump| ≤ 54*dm+30*da := by
  rw [totalFormula]
  have hma := abs_le.mp hm
  have haa := abs_le.mp ha
  apply abs_le.mpr
  constructor <;> linarith

#print axioms contraction
#print axioms normalized
#print axioms firstMoment
#print axioms secondMoment
#print axioms invert
#print axioms lowerGap
#print axioms upperGap
#print axioms bounds
#print axioms sharp
#print axioms totalFormula
#print axioms totalBounds
#print axioms cancellation
#print axioms accuracy
end HiddenFisher
