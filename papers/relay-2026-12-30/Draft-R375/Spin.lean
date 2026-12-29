import Mathlib

/-!
R375. A vanishing resolvent residual produces a rotating pair of observables.
The identity is stationary. Only three specified product rules are assumed.
-/
namespace Spin375
noncomputable section

variable {E : Type*} [Ring E] [Algebra ℝ E]
variable {A B C Z X : E} {D : E →ₗ[ℝ] E}

def Rule (D : E →ₗ[ℝ] E) (U V : E) : Prop :=
  D (U * V) = D U * V + U * D V

def face (A : E) : E := (2:ℝ)⁻¹ • (1 + A)

def axis (A Z : E) (x y : ℝ) : E := x • A + y • Z

/-- The two first-order equations and zero residual close a rotating plane. -/
theorem rotation (hb : D B = B - A) (hc : D C = C - B)
    (hy : A - (2:ℝ) • B + (2:ℝ) • C = 0) :
    D A = (2:ℝ) • C ∧ D ((2:ℝ) • C) = -A := by
  have e := congrArg D hy
  rw [map_add,map_sub,map_smul,map_smul,hb,hc,map_zero] at e
  constructor
  · linear_combination (norm := module) e - (2:ℝ) • hy
  · rw [map_smul,hc]
    linear_combination (norm := module) hy

theorem tangent (ha : D A = Z) (hz : D Z = -A) (x y : ℝ) :
    D (axis A Z x y) = axis A Z (-y) x := by
  rw [axis,axis,map_add,map_smul,map_smul,ha,hz]
  module

theorem stationary (hu : Rule D 1 1) : D 1 = 0 := by
  unfold Rule at hu
  rw [one_mul,one_mul,mul_one] at hu
  linear_combination (norm := module) -hu

theorem anticommute (hu : D 1 = 0) (ha : A*A = 1)
    (hd : D A = Z) (haa : Rule D A A) : A*Z + Z*A = 0 := by
  unfold Rule at haa
  rw [ha,hu,hd] at haa
  rw [add_comm, ← haa]

theorem square (ha : A*A = 1) (hd : D A = Z) (hz : D Z = -A)
    (haz : A*Z + Z*A = 0) (hl : Rule D A Z) (hr : Rule D Z A) :
    Z*Z = 1 := by
  have e := congrArg D haz
  unfold Rule at hl hr
  rw [map_add,hl,hr,hd,hz,mul_neg,neg_mul,ha,map_zero] at e
  linear_combination (norm := module) (1/2:ℝ) • e

/-- The algebraic conclusion from the three product rules. -/
theorem pair (hu : D 1 = 0) (ha : A*A = 1)
    (hb : D B = B - A) (hc : D C = C - B)
    (hy : A - (2:ℝ) • B + (2:ℝ) • C = 0)
    (haa : Rule D A A) (hl : Rule D A ((2:ℝ) • C)) (hr : Rule D ((2:ℝ) • C) A) :
    let W := (2:ℝ) • C
    D A = W ∧ D W = -A ∧ A*W + W*A = 0 ∧ W*W = 1 := by
  obtain ⟨hd,hz⟩ := rotation hb hc hy
  have haz := anticommute hu ha hd haa
  exact ⟨hd,hz,haz,square ha hd hz haz hl hr⟩

theorem face_left (ha : A*A = 1) : face A * A = face A := by
  rw [face,smul_mul_assoc,add_mul,one_mul,ha,add_comm A]

theorem face_right (ha : A*A = 1) : A * face A = face A := by
  rw [face,mul_smul_comm,mul_add,mul_one,ha,add_comm A]

theorem face_idem (ha : A*A = 1) : face A * face A = face A := by
  calc
    _ = face A * ((2:ℝ)⁻¹ • (1+A)) := rfl
    _ = _ := by rw [mul_smul_comm,mul_add,mul_one,face_left ha]; module

theorem face_orthogonal (ha : A*A = 1) : face A * face (-A) = 0 := by
  change face A * ((2:ℝ)⁻¹ • (1 + -A)) = 0
  rw [mul_smul_comm,mul_add,mul_one,mul_neg,face_left ha,add_neg_cancel,smul_zero]

theorem face_sum (A : E) : face A + face (-A) = 1 := by
  unfold face
  module

theorem interchange (haz : A*Z + Z*A = 0) : Z * face A = face (-A) * Z := by
  simp only [face,mul_smul_comm,smul_mul_assoc,mul_add,add_mul,mul_one,one_mul,neg_mul]
  linear_combination (norm := module) (1/2:ℝ) • haz

/-- Off-diagonal corners of a two-by-two matrix algebra. -/
theorem corners (ha : A*A = 1) (hz : Z*Z = 1) (haz : A*Z + Z*A = 0) :
    let U := face A * Z
    let V := Z * face A
    U * V = face A ∧ V * U = face (-A) ∧ U * U = 0 ∧ V * V = 0 := by
  dsimp only
  refine ⟨?_,?_,?_,?_⟩
  · rw [←mul_assoc, mul_assoc (face A) Z Z, hz, mul_one, face_idem ha]
  · rw [←mul_assoc, mul_assoc Z (face A) (face A), face_idem ha,
        interchange haz, mul_assoc, hz, mul_one]
  · rw [←mul_assoc, mul_assoc (face A) Z (face A), interchange haz, ←mul_assoc,
        face_orthogonal ha, zero_mul, zero_mul]
  · rw [mul_assoc, ←mul_assoc (face A) Z (face A), mul_assoc (face A) Z (face A),
        interchange haz, ←mul_assoc (face A) (face (-A)) Z, face_orthogonal ha,
        zero_mul, mul_zero]

theorem compress {c : ℝ} (ha : A*A = 1) (he : A*X + X*A = (2*c) • (1:E)) :
    face A * X * face A = c • face A := by
  calc
    _ = (2:ℝ)⁻¹ • (face A * (A*X + X*A) * face A) := by
      rw [mul_add,add_mul,←mul_assoc (face A) A X,face_left ha,
          mul_assoc (face A) (X*A) (face A),mul_assoc X A (face A),face_right ha,
          ←mul_assoc (face A) X (face A)]
      module
    _ = _ := by
      rw [he,mul_smul_comm,mul_one,smul_mul_assoc,face_idem ha]
      module

theorem compress_both {c : ℝ} (ha : A*A = 1) (he : A*X + X*A = (2*c) • (1:E)) :
    face A * X * face A = c • face A ∧
    face (-A) * X * face (-A) = (-c) • face (-A) := by
  refine ⟨compress ha he, compress (by rw [neg_mul_neg,ha]) ?_⟩
  rw [neg_mul,mul_neg,←neg_add,he]
  module

theorem sandwich_zero (ha : A*A = 1) (haz : A*Z + Z*A = 0) :
    face A * Z * face A = 0 ∧ face (-A) * Z * face (-A) = 0 := by
  have e := compress_both (X := Z) (c := 0) ha (by rw [haz,mul_zero,zero_smul])
  simpa only [neg_zero,zero_smul] using e

theorem sandwich (ha : A*A = 1) (haz : A*Z + Z*A = 0) (x y : ℝ) :
    face A * axis A Z x y * face A = x • face A ∧
    face (-A) * axis A Z x y * face (-A) = (-x) • face (-A) := by
  apply compress_both ha
  simp only [axis,mul_add,add_mul,mul_smul_comm,smul_mul_assoc,ha]
  linear_combination (norm := module) y • haz

theorem axis_pair (ha : A*A = 1) (hz : Z*Z = 1) (haz : A*Z + Z*A = 0)
    (x y u v : ℝ) :
    axis A Z x y * axis A Z u v + axis A Z u v * axis A Z x y =
      (2*(x*u+y*v)) • (1:E) := by
  simp only [axis,mul_add,add_mul,mul_smul_comm,smul_mul_assoc,ha,hz]
  linear_combination (norm := module) (x*v+y*u) • haz

theorem axis_square (ha : A*A = 1) (hz : Z*Z = 1) (haz : A*Z + Z*A = 0)
    (x y : ℝ) : axis A Z x y * axis A Z x y = (x*x+y*y) • (1:E) := by
  linear_combination (norm := module) (1/2:ℝ) • axis_pair ha hz haz x y x y

/-- Two different axes give precisely their real dot product on each face. -/
theorem axis_sandwich (ha : A*A = 1) (hz : Z*Z = 1) (haz : A*Z + Z*A = 0)
    (x y u v : ℝ) (hu : x*x+y*y = 1) :
    let W := axis A Z x y
    let U := axis A Z u v
    face W * U * face W = (x*u+y*v) • face W ∧
    face (-W) * U * face (-W) = (-(x*u+y*v)) • face (-W) := by
  have h : axis A Z x y * axis A Z x y = 1 := by rw [axis_square ha hz haz,hu,one_smul]
  exact compress_both h (axis_pair ha hz haz x y u v)

/-- The signed two-read observable itself is scalar for all second axes. -/
theorem signed_axis (ha : A*A = 1) (hz : Z*Z = 1) (haz : A*Z + Z*A = 0)
    (x y u v : ℝ) (hu : x*x+y*y = 1) :
    let W := axis A Z x y
    let U := axis A Z u v
    face W * U * face W - face (-W) * U * face (-W) = (x*u+y*v) • (1:E) := by
  obtain ⟨h1,h2⟩ := axis_sandwich ha hz haz x y u v hu
  dsimp only
  rw [h1, h2, neg_smul, sub_neg_eq_add, ←smul_add, face_sum]

#print axioms rotation
#print axioms tangent
#print axioms stationary
#print axioms anticommute
#print axioms square
#print axioms pair
#print axioms face_left
#print axioms face_right
#print axioms face_idem
#print axioms face_orthogonal
#print axioms face_sum
#print axioms interchange
#print axioms corners
#print axioms compress
#print axioms compress_both
#print axioms sandwich_zero
#print axioms sandwich
#print axioms axis_pair
#print axioms axis_square
#print axioms axis_sandwich
#print axioms signed_axis

end
end Spin375
