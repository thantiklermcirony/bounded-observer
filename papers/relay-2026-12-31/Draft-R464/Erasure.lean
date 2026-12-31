import Mathlib

/-! Scalar entries of traceless stiffness matrices. Labels a,b,c,ab,ac,bc,abc. -/
namespace Erasure464

structure Coeff where
  a : ℝ
  b : ℝ
  c : ℝ
  ab : ℝ
  ac : ℝ
  bc : ℝ
  abc : ℝ

variable (t : Coeff)

def tree : Prop :=
  t.a+t.ab = 0 ∧ t.b+t.bc = 0 ∧ t.c+t.ac = 0 ∧
  t.ab+t.abc = 0 ∧ t.ac+t.abc = 0 ∧ t.bc+t.abc = 0

def alternating : Prop :=
  t.a=t.abc ∧ t.b=t.abc ∧ t.c=t.abc ∧
  t.ab= -t.abc ∧ t.ac= -t.abc ∧ t.bc= -t.abc

def form (x y z : ℝ) : ℝ :=
  t.a*x^2+t.b*y^2+t.c*z^2+t.ab*(x+y)^2+t.ac*(x+z)^2+
  t.bc*(y+z)^2+t.abc*(x+y+z)^2

def six : Prop :=
  form t 1 0 0=0 ∧ form t 0 1 0=0 ∧ form t 0 0 1=0 ∧
  form t 1 (-1) 0=0 ∧ form t 1 0 (-1)=0 ∧ form t 0 1 (-1)=0

def corner : ℝ := 4*(t.a+t.b+t.c+t.abc)
def halfway : ℝ := 2*(t.a+t.b+t.c+t.abc)+4*(t.ab+t.ac+t.bc)

theorem tree_iff : tree t ↔ alternating t := by
  unfold tree alternating
  constructor <;> rintro ⟨h1,h2,h3,h4,h5,h6⟩ <;> refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem six_iff : six t ↔ alternating t := by
  unfold six alternating form
  constructor <;> rintro ⟨h1,h2,h3,h4,h5,h6⟩ <;> refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem form_iff : (∀ x y z : ℝ, form t x y z = 0) ↔ alternating t := by
  constructor
  · intro h
    apply (six_iff t).mp
    exact ⟨h _ _ _,h _ _ _,h _ _ _,h _ _ _,h _ _ _,h _ _ _⟩
  · rintro ⟨ha,hb,hc,hd,he,hf⟩ x y z
    unfold form
    rw [ha,hb,hc,hd,he,hf]
    ring

theorem erased_iff : tree t ↔ ∀ x y z : ℝ, form t x y z = 0 :=
  (tree_iff t).trans (form_iff t).symm

theorem residual :
    corner t + 4*halfway t =
    12*((t.a+t.ab)+(t.b+t.bc)+(t.c+t.ac))+
    4*((t.ab+t.abc)+(t.ac+t.abc)+(t.bc+t.abc)) := by
  unfold corner halfway
  ring

theorem error (e : ℝ)
    (a : |t.a+t.ab| ≤ e) (b : |t.b+t.bc| ≤ e) (c : |t.c+t.ac| ≤ e)
    (d : |t.ab+t.abc| ≤ e) (f : |t.ac+t.abc| ≤ e) (g : |t.bc+t.abc| ≤ e) :
    |corner t + 4*halfway t| ≤ 48*e := by
  rw [residual]
  simp only [abs_le] at *
  constructor <;> linarith

theorem exact_values (h : tree t) :
    corner t = 16*t.abc ∧ halfway t = -4*t.abc := by
  unfold corner halfway
  obtain ⟨a,b,c,d,e,f⟩ := (tree_iff t).mp h
  constructor <;> linarith

theorem seventh (h : six t) (z : halfway t = 0) :
    t.a=0 ∧ t.b=0 ∧ t.c=0 ∧ t.ab=0 ∧ t.ac=0 ∧ t.bc=0 ∧ t.abc=0 := by
  obtain ⟨a,b,c,d,e,f⟩ := (six_iff t).mp h
  unfold halfway at z
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem sharp (e : ℝ) :
    let q : Coeff := ⟨0,0,0,e,e,e,0⟩
    corner q + 4 * halfway q = 48*e := by
  dsimp [corner,halfway]
  ring

theorem productResponse (a b c x y z : ℝ) (h : tree t) :
    2*((1-a)*t.a+(1-b)*t.b+(1-c)*t.c+
      (1-(a*b-x*y))*t.ab+(1-(a*c-x*z))*t.ac+(1-(b*c-y*z))*t.bc+
      (1-((a*b-x*y)*c-(a*y+b*x)*z))*t.abc) =
    2*(((1-a)*(1-b)-x*y)*(1-c)-((1-a)*y+(1-b)*x)*z)*t.abc := by
  obtain ⟨ha,hb,hc,hd,he,hf⟩ := (tree_iff t).mp h
  rw [ha,hb,hc,hd,he,hf]
  ring

theorem planeEnergy (a b c : ℝ) :
    2*((a-c)^2+(b-c)^2+c^2+2*(a+b-c)^2)-(a^2+b^2)/2-2*c^2 =
      8*(c-3*(a+b)/4)^2+(a+b)^2/4+3*(a-b)^2/4 := by
  ring

theorem planeBound (a b c : ℝ) :
    (a^2+b^2)/2+2*c^2 ≤ 2*((a-c)^2+(b-c)^2+c^2+2*(a+b-c)^2) := by
  linarith [planeEnergy a b c, sq_nonneg (c-3*(a+b)/4), sq_nonneg (a+b), sq_nonneg (a-b)]

theorem readings {ι : Type} (x y : ι → ℝ) (j : ι) (hj : x j ≠ 0) :
    (∀ i k, x i*y k-x k*y i=0) ↔ ∃ c, ∀ i, y i = c*x i := by
  constructor
  · intro h
    refine ⟨y j / x j, fun i => ?_⟩
    rw [div_mul_eq_mul_div, eq_div_iff hj]
    linarith [h i j]
  · rintro ⟨c,h⟩ i k
    rw [h i, h k]
    ring

theorem metric (x y z : ℝ) :
    form t x y z =
      ((t.a+t.ab)+(t.ac+t.abc))*x^2+((t.b+t.bc)+(t.ab+t.abc))*y^2+
      ((t.c+t.ac)+(t.bc+t.abc))*z^2+
      2*((t.ab+t.abc)*x*y+(t.ac+t.abc)*x*z+(t.bc+t.abc)*y*z) := by
  unfold form
  ring

theorem rectangle {a b : ℝ} (ha : 0 < a) (hab : a < b) :
    (a-b)*(2*a)*(2*b)*(b-a) < 0 := by
  have hb : 0 < b := ha.trans hab
  exact mul_neg_of_neg_of_pos
    (mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (sub_neg.mpr hab)
      (by positivity)) (by positivity)) (sub_pos.mpr hab)

open Matrix
theorem fixed_axes {ι : Type} [Fintype ι] [DecidableEq ι] (H : Matrix ι ι ℝ)
    (a b c d : ℝ) :
    Commute (a • (1:Matrix ι ι ℝ) + b • H) (c • (1:Matrix ι ι ℝ) + d • H) := by
  apply Commute.add_left <;> apply Commute.add_right
  · exact ((Commute.one_left _).smul_left a)
  · exact ((Commute.one_left _).smul_left a)
  · exact ((Commute.one_right _).smul_right c)
  · exact ((Commute.refl H).smul_left b).smul_right d

theorem extra_step (x : ℝ) :
    2*(1-Real.cos (2*x))-8*(1-Real.cos x) = -16*(Real.sin (x/2))^4 := by
  have h := Real.cos_two_mul' (x/2)
  rw [show 2*(x/2)=x by ring] at h
  have s : Real.cos (x/2)^2 = 1-Real.sin (x/2)^2 := by linarith [Real.sin_sq_add_cos_sq (x/2)]
  rw [Real.cos_two_mul, h, s]
  ring

theorem added_acoustic (x b k : ℝ) :
    (2*x)^2*(b+k)-x^2*(4*(b+k))=0 := by ring

def Z (h : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![h,0;0,-h]
def X (h : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![0,h;h,0]

theorem incompatible (h : ℝ) :
    let P := (16:ℝ) • (Z h - X h)
    let Q := (-16:ℝ) • X h
    (P*Q-Q*P) 0 1 = -512*h^2 := by
  simp [Z, X]
  ring

theorem nonzero :
    let P := (16:ℝ) • (Z (1/200) - X (1/200))
    let Q := (-16:ℝ) • X (1/200)
    (P*Q-Q*P) 0 1 = -8/625 := by
  exact (incompatible (1/200)).trans (by norm_num)

end Erasure464

#print axioms Erasure464.tree_iff
#print axioms Erasure464.six_iff
#print axioms Erasure464.form_iff
#print axioms Erasure464.erased_iff
#print axioms Erasure464.residual
#print axioms Erasure464.error
#print axioms Erasure464.exact_values
#print axioms Erasure464.seventh
#print axioms Erasure464.sharp
#print axioms Erasure464.productResponse
#print axioms Erasure464.planeEnergy
#print axioms Erasure464.planeBound
#print axioms Erasure464.readings
#print axioms Erasure464.metric
#print axioms Erasure464.rectangle
#print axioms Erasure464.fixed_axes
#print axioms Erasure464.extra_step
#print axioms Erasure464.added_acoustic
#print axioms Erasure464.incompatible
#print axioms Erasure464.nonzero
