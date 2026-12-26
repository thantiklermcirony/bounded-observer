import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace Eliminate214
noncomputable section
open Finset

-- Algebra of derivative data at one point. The finite index I can be Fin 4.
-- The derivatives, product rule and prolonged field equations are inputs.
structure Jet (I : Type*) where
  val : ℝ
  grad : I → ℝ
  hess : I → I → ℝ

abbrev MatrixData (I : Type*) := I → I → ℝ

variable {I : Type*}

def Symmetric (B : MatrixData I) : Prop := ∀ i j, B i j = B j i

def product (u h : Jet I) : Jet I where
  val := u.val * h.val
  grad i := u.val * h.grad i + h.val * u.grad i
  hess i j := u.val * h.hess i j + h.val * u.hess i j +
    u.grad i * h.grad j + h.grad i * u.grad j

-- Data for H = c v^2. Here c denotes the coupling.
def square (c : ℝ) (v : Jet I) : Jet I where
  val := c * v.val^2
  grad i := 2*c*v.val*v.grad i
  hess i j := 2*c*v.val*v.hess i j + 2*c*v.grad i*v.grad j

variable [Fintype I]

def form (B : MatrixData I) (p q : I → ℝ) : ℝ :=
  ∑ i, ∑ j, B i j * p i * q j

def wave (B : MatrixData I) (u : Jet I) : ℝ :=
  ∑ i, ∑ j, B i j * u.hess i j

def core (B : MatrixData I) (c u : ℝ) (H : Jet I) : ℝ :=
  2*H.val*wave B H - form B H.grad H.grad + 4*c*u^2*H.val^2

def cleared (B : MatrixData I) (c : ℝ) (u f : Jet I) : ℝ :=
  2*u.val^2*f.val*wave B f - 2*u.val*f.val^2*wave B u -
    2*u.val*f.val*form B u.grad f.grad + 3*f.val^2*form B u.grad u.grad -
    u.val^2*form B f.grad f.grad + 4*c*u.val^4*f.val^2

variable {B : MatrixData I}

theorem form_symm (hb : Symmetric B) (p q : I → ℝ) : form B p q = form B q p := by
  unfold form
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [hb j i]
  ring

theorem product_wave (hb : Symmetric B) (u h : Jet I) :
    wave B (product u h) =
    u.val * wave B h + h.val * wave B u + 2*form B u.grad h.grad := by
  have cross : 2*form B u.grad h.grad = form B u.grad h.grad + form B h.grad u.grad := by
    rw [form_symm hb h.grad u.grad, two_mul]
  rw [cross]
  simp only [wave, form, product, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem product_mixed (B : MatrixData I) (u h : Jet I) :
    form B u.grad (product u h).grad =
    u.val * form B u.grad h.grad + h.val * form B u.grad u.grad := by
  simp only [form, product, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem product_quadratic (hb : Symmetric B) (u h : Jet I) :
    form B (product u h).grad (product u h).grad =
    u.val^2 * form B h.grad h.grad + h.val^2 * form B u.grad u.grad +
    2*u.val*h.val * form B u.grad h.grad := by
  have cross : 2*u.val*h.val * form B u.grad h.grad =
      u.val*h.val * form B u.grad h.grad + u.val*h.val * form B h.grad u.grad := by
    rw [form_symm hb h.grad u.grad]
    ring
  rw [cross]
  simp only [form, product, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem square_wave (B : MatrixData I) (c : ℝ) (v : Jet I) :
    wave B (square c v) = 2*c*v.val*wave B v + 2*c*form B v.grad v.grad := by
  simp only [wave, form, square, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem square_quadratic (B : MatrixData I) (c : ℝ) (v : Jet I) :
    form B (square c v).grad (square c v).grad = 4*c^2*v.val^2*form B v.grad v.grad := by
  simp only [form, square, mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

-- Exact factorization uses no division and holds at zeros of u or v.
theorem core_factor (B : MatrixData I) (c u : ℝ) (v : Jet I) :
    core B c u (square c v) = 4*c^2*v.val^3 * (wave B v + c*u^2*v.val) := by
  unfold core
  rw [square_wave, square_quadratic]
  simp only [square]
  ring

theorem core_forward {c u : ℝ} {v : Jet I} (hv : wave B v = -c*u^2*v.val) :
    core B c u (square c v) = 0 := by
  rw [core_factor, hv]
  ring

theorem clear_product (hb : Symmetric B) (c : ℝ) (u H : Jet I) :
    cleared B c u (product u H) = u.val^4 * core B c u.val H := by
  unfold cleared core
  rw [product_wave hb, product_mixed, product_quadratic hb]
  simp only [product]
  ring

theorem cleared_factor (hb : Symmetric B) (c : ℝ) (u v : Jet I) :
    cleared B c u (product u (square c v)) =
    u.val^4 * (4*c^2*v.val^3) * (wave B v + c*u.val^2*v.val) := by
  rw [clear_product hb, core_factor]
  ring

-- Recover the second wave equation on the nonzero patch only.
theorem core_reverse {c u : ℝ} {v : Jet I} (hc : c ≠ 0) (hv : v.val ≠ 0)
    (h : core B c u (square c v) = 0) : wave B v = -c*u^2*v.val := by
  rw [core_factor] at h
  have nz : 4*c^2*v.val^3 ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ hc)) (pow_ne_zero _ hv)
  have z := (mul_eq_zero.mp h).resolve_left nz
  rw [eq_neg_of_add_eq_zero_left z]
  ring

-- To apply the identity to f = -A:D^2 u, retain the next two orders.
-- A is constant. The jet of f therefore uses no derivatives of A.
structure Fourth (I : Type*) extends Jet I where
  third : I → I → I → ℝ
  fourth : I → I → I → I → ℝ

def source (A : MatrixData I) (u : Fourth I) : Jet I where
  val := -wave A u.toJet
  grad k := -(∑ i, ∑ j, A i j * u.third i j k)
  hess k l := -(∑ i, ∑ j, A i j * u.fourth i j k l)

-- The first hypothesis on f includes its two differentiated equations.
theorem eliminate (hb : Symmetric B) {A : MatrixData I} {u : Fourth I} {v : Jet I} {c : ℝ}
    (hf : source A u = product u.toJet (square c v))
    (hv : wave B v = -c*u.val^2*v.val) :
    core B c u.val (square c v) = 0 ∧ cleared B c u.toJet (source A u) = 0 := by
  have h := core_forward hv
  refine ⟨h, ?_⟩
  rw [hf, clear_product hb, h, mul_zero]

-- Pointwise reverse construction. The displayed jet operations encode
-- the quotient rule and the positive square root on an open positive patch.
omit [Fintype I] in
theorem jet_eq {u v : Jet I} (h : u.val = v.val) (hg : ∀ i, u.grad i = v.grad i)
    (hh : ∀ i j, u.hess i j = v.hess i j) : u = v := by
  have g := funext hg
  have r := funext (fun i => funext (hh i))
  cases u
  cases v
  congr 1

def quotient (u f : Jet I) : Jet I :=
  let H := f.val / u.val
  let p := fun i => (f.grad i - H*u.grad i) / u.val
  { val := H
    grad := p
    hess := fun i j => (f.hess i j - H*u.hess i j - u.grad i*p j - p i*u.grad j)/u.val }

omit [Fintype I] in
theorem quotient_product {u : Jet I} (hu : u.val ≠ 0) (f : Jet I) :
    product u (quotient u f) = f := by
  apply jet_eq
  · exact mul_div_cancel₀ _ hu
  · intro i
    simp only [product, quotient, mul_div_cancel₀ _ hu]
    ring
  · intro i j
    simp only [product, quotient, mul_div_cancel₀ _ hu]
    ring

def positiveRoot (c : ℝ) (H : Jet I) : Jet I :=
  let v := Real.sqrt (H.val/c)
  let p := fun i => H.grad i / (2*c*v)
  { val := v
    grad := p
    hess := fun i j => (H.hess i j - 2*c*p i*p j) / (2*c*v) }

omit [Fintype I] in
theorem root_square {c : ℝ} {H : Jet I} (hc : 0 < c) (hh : 0 < H.val) :
    0 < (positiveRoot c H).val ∧ square c (positiveRoot c H) = H := by
  have hp := div_pos hh hc
  have hv := Real.sqrt_pos.2 hp
  have hd : 2*c*Real.sqrt (H.val/c) ≠ 0 := (mul_pos (mul_pos (by norm_num) hc) hv).ne'
  refine ⟨hv, ?_⟩
  apply jet_eq
  · simp only [square, positiveRoot, Real.sq_sqrt hp.le, mul_div_cancel₀ _ hc.ne']
  · intro i
    exact mul_div_cancel₀ _ hd
  · intro i j
    simp only [square, positiveRoot, mul_div_cancel₀ _ hd]
    ring

-- At a regular jet the cleared equation recovers both original waves.
-- Existence of a smooth field on a region is not a jet-level assertion.
theorem recover_positive (hb : Symmetric B) {A : MatrixData I} {u : Fourth I} {c : ℝ}
    (hc : 0 < c) (hu : u.val ≠ 0) (hp : 0 < (source A u).val / u.val)
    (hz : cleared B c u.toJet (source A u) = 0) :
    ∃ v : Jet I, 0 < v.val ∧ source A u = product u.toJet (square c v) ∧
      wave A u.toJet = -c*u.val*v.val^2 ∧ wave B v = -c*u.val^2*v.val := by
  let H := quotient u.toJet (source A u)
  have hprod : product u.toJet H = source A u := quotient_product hu _
  obtain ⟨hv, hsq⟩ := root_square hc (show 0 < H.val from hp)
  let v := positiveRoot c H
  have hf : source A u = product u.toJet (square c v) := by
    rw [show square c v = H from hsq, hprod]
  refine ⟨v, hv, hf, ?_, ?_⟩
  · have h := congrArg Jet.val hf
    change -wave A u.toJet = u.val * (c * v.val^2) at h
    rw [neg_eq_iff_eq_neg.mp h]
    ring
  · rw [hf, clear_product hb] at hz
    exact core_reverse hc.ne' hv.ne' ((mul_eq_zero.mp hz).resolve_left (pow_ne_zero _ hu))

end
end Eliminate214

#print axioms Eliminate214.form_symm
#print axioms Eliminate214.product_wave
#print axioms Eliminate214.product_mixed
#print axioms Eliminate214.product_quadratic
#print axioms Eliminate214.square_wave
#print axioms Eliminate214.square_quadratic
#print axioms Eliminate214.core_factor
#print axioms Eliminate214.core_forward
#print axioms Eliminate214.clear_product
#print axioms Eliminate214.cleared_factor
#print axioms Eliminate214.core_reverse
#print axioms Eliminate214.eliminate
#print axioms Eliminate214.jet_eq
#print axioms Eliminate214.quotient_product
#print axioms Eliminate214.root_square
#print axioms Eliminate214.recover_positive
