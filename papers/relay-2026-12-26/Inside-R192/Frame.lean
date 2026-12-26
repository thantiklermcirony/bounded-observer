import Mathlib.Analysis.InnerProductSpace.Spectrum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

import Mathlib.Tactic.Module

namespace Frame
noncomputable section
open scoped InnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/- Use the density form P as the real inner product, and write the current
   as J(y,x) = ⟪y,A x⟫. A complex Hermitian problem can be realified.
   No positivity of either light-ray form is assumed. -/
def Scales (A : V →ₗ[ℝ] V) (S : V ≃ₗ[ℝ] V) (l : ℝ) : Prop :=
  (∀ y x, ⟪S y,S x⟫_ℝ + ⟪S y,A (S x)⟫_ℝ = l * (⟪y,x⟫_ℝ + ⟪y,A x⟫_ℝ)) ∧
  (∀ y x, ⟪S y,S x⟫_ℝ - ⟪S y,A (S x)⟫_ℝ = l⁻¹ * (⟪y,x⟫_ℝ - ⟪y,A x⟫_ℝ))

/- Lean assigns division by zero the value zero. Here that convention
   deliberately assigns score zero to both exceptional signs. -/
def score (a : ℝ) := |(1+a)/(1-a)|

theorem scoreLaw (u v : ℝ) (h : u+v ≠ 0) :
    score ((u-v)/(u+v)) = |u/v| := by
  have p : 1 + (u-v)/(u+v) = (2*u)/(u+v) := by field_simp; ring
  have q : 1 - (u-v)/(u+v) = (2*v)/(u+v) := by field_simp; ring
  unfold score
  rw [p,q,div_div_div_cancel_right₀ h,mul_div_mul_left _ _ (by norm_num : (2:ℝ) ≠ 0)]

theorem transport {A : V →ₗ[ℝ] V} {S : V ≃ₗ[ℝ] V} {l a : ℝ}
    (hl : 1 < l) (change : Scales A S l) (eig : Module.End.HasEigenvalue A a) :
    ∃ b, Module.End.HasEigenvalue A b ∧ score b = l^2 * score a := by
  obtain ⟨x,hx⟩ := eig.exists_hasEigenvector
  have ne := S.map_ne_zero_iff.mpr (Module.End.hasEigenvector_iff.mp hx).2
  have lp : 0 < l := lt_trans zero_lt_one hl
  let u := l^2 * (1+a)
  let v := 1-a
  have pair (y : V) :
      (2*l)*⟪S y,S x⟫_ℝ = (u+v)*⟪y,x⟫_ℝ ∧
      (2*l)*⟪S y,A (S x)⟫_ℝ = (u-v)*⟪y,x⟫_ℝ := by
    have h := change.1 y x
    have g := change.2 y x
    rw [hx.apply_eq_smul, real_inner_smul_right] at h g
    have g' := congrArg (fun r : ℝ => l*r) g
    rw [mul_inv_cancel_left₀ lp.ne'] at g'
    unfold u v
    constructor <;> linarith only [g', congrArg (fun r : ℝ => l*r) h]
  have den : u+v ≠ 0 := by
    intro bad
    have h := (pair x).1
    rw [bad,zero_mul] at h
    exact ne (inner_self_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (by positivity)))
  refine ⟨(u-v)/(u+v), ?_, ?_⟩
  · apply Module.End.hasEigenvalue_of_hasEigenvector (x := S x)
    refine Module.End.hasEigenvector_iff.mpr ⟨Module.End.mem_eigenspace_iff.mpr ?_, ne⟩
    apply ext_inner_left ℝ
    intro z
    obtain ⟨y,rfl⟩ := S.surjective z
    rw [real_inner_smul_right]
    apply mul_left_cancel₀ (show 2*l ≠ 0 by positivity)
    rw [(pair y).2, mul_left_comm, (pair y).1, ← mul_assoc, div_mul_cancel₀ _ den]
  · rw [scoreLaw u v den]
    unfold u v score
    rw [mul_div_assoc, abs_mul, abs_of_nonneg (sq_nonneg l)]

theorem finiteRigidity (D : Set ℝ) (fin : D.Finite) {l : ℝ} (hl : 1 < l)
    (step : ∀ a ∈ D, ∃ b ∈ D, score b = l^2 * score a) (x : ℝ) (hx : x ∈ D) :
    x = 1 ∨ x = -1 := by
  obtain ⟨a,ha,high⟩ := Set.exists_max_image D score fin ⟨x,hx⟩
  obtain ⟨b,hb,e⟩ := step a ha
  by_contra bad
  have hp : 0 < score x := abs_pos.mpr (div_ne_zero (by intro h; exact bad (Or.inr (by linarith)))
    (by intro h; exact bad (Or.inl (by linarith))))
  have h := mul_lt_mul_of_pos_right (show 1 < l^2 by nlinarith) (hp.trans_le (high x hx))
  rw [one_mul, ← e] at h
  exact (high b hb).not_gt h

theorem involution [FiniteDimensional ℝ V] {A : V →ₗ[ℝ] V} {S : V ≃ₗ[ℝ] V} {l : ℝ}
    (hl : 1 < l) (change : Scales A S l) (sym : A.IsSymmetric) :
    A.comp A = LinearMap.id := by
  apply (sym.eigenvectorBasis rfl).toBasis.ext
  intro i
  let a : ℝ := sym.eigenvalues rfl i
  let x := (sym.eigenvectorBasis rfl) i
  have eig : Module.End.HasEigenvalue A a := sym.hasEigenvalue_eigenvalues rfl i
  have act : A x = a • x := sym.apply_eigenvectorBasis rfl i
  have signs := finiteRigidity _ (Module.End.finite_hasEigenvalue A) hl
    (fun _ h => transport hl change h) a eig
  change A (A x) = x
  rw [act,map_smul,act,smul_smul]
  rcases signs with h | h <;> simp [h]

theorem currentBound [FiniteDimensional ℝ V] {A : V →ₗ[ℝ] V} {S : V ≃ₗ[ℝ] V} {l : ℝ}
    (hl : 1 < l) (change : Scales A S l) (sym : A.IsSymmetric) (x : V) :
    |⟪x,A x⟫_ℝ| ≤ ‖x‖^2 := by
  have sq : A (A x) = x := DFunLike.congr_fun (involution hl change sym) x
  have iso : ‖A x‖^2 = ‖x‖^2 := by
    rw [← real_inner_self_eq_norm_sq, sym, sq, real_inner_self_eq_norm_sq]
  have p := sq_nonneg ‖x + A x‖
  have q := sq_nonneg ‖x + -(A x)‖
  rw [norm_add_sq_real, iso] at p
  rw [norm_add_sq_real, inner_neg_right, norm_neg, iso] at q
  exact abs_le.mpr ⟨by linarith only [p], by linarith only [q]⟩

theorem split [FiniteDimensional ℝ V] {A : V →ₗ[ℝ] V} {S : V ≃ₗ[ℝ] V} {l : ℝ}
    (hl : 1 < l) (change : Scales A S l) (sym : A.IsSymmetric) (x : V) :
    ∃ y z, x = y + z ∧ A y = y ∧ A z = -z ∧ ⟪y,z⟫_ℝ = 0 := by
  have sq : A (A x) = x := DFunLike.congr_fun (involution hl change sym) x
  let y := (1/2:ℝ) • (x + A x)
  let z := (1/2:ℝ) • (x - A x)
  have p : A y = y := by
    unfold y
    rw [map_smul, map_add, sq, add_comm]
  have q : A z = -z := by
    unfold z
    rw [map_smul, map_sub, sq, ← neg_sub x (A x), smul_neg]
  refine ⟨y,z,?_,p,q,?_⟩
  · unfold y z
    module
  · have h := sym y z
    rw [p,q,inner_neg_right] at h
    linarith only [h]

/- A pure one-sign representation can have one nonsingular light form.
   A single nonzero rest state rules out both one-sign exceptions. -/
theorem twoKernels [FiniteDimensional ℝ V] {A : V →ₗ[ℝ] V} {S : V ≃ₗ[ℝ] V} {l : ℝ}
    (hl : 1 < l) (change : Scales A S l) (sym : A.IsSymmetric)
    (x : V) (ne : x ≠ 0) (rest : ⟪x,A x⟫_ℝ = 0) :
    (∃ y : V, y ≠ 0 ∧ ∀ u, ⟪u,y⟫_ℝ - ⟪u,A y⟫_ℝ = 0) ∧
    (∃ z : V, z ≠ 0 ∧ ∀ u, ⟪u,z⟫_ℝ + ⟪u,A z⟫_ℝ = 0) := by
  obtain ⟨y,z,e,p,q,_⟩ := split hl change sym x
  refine ⟨⟨y,?_,by intro u; rw [p,sub_self]⟩, ⟨z,?_,by intro u; rw [q,inner_neg_right,add_neg_cancel]⟩⟩
  · intro h
    rw [h,zero_add] at e
    rw [e,q,inner_neg_right,neg_eq_zero] at rest
    exact ne (e.trans (inner_self_eq_zero.mp rest))
  · intro h
    rw [h,add_zero] at e
    rw [e,p] at rest
    exact ne (e.trans (inner_self_eq_zero.mp rest))

/- Two unit axes and their normalized sum suffice for a mixed relation. -/
theorem mixed (A B : V →ₗ[ℝ] V) {a : ℝ} (unit : a*a = 1/2)
    (aa : A.comp A = LinearMap.id) (bb : B.comp B = LinearMap.id)
    (diag : (a • (A+B)).comp (a • (A+B)) = LinearMap.id) (x : V) :
    A (B x) + B (A x) = 0 := by
  have h := DFunLike.congr_fun diag x
  have p : A (A x) = x := DFunLike.congr_fun aa x
  have q : B (B x) = x := DFunLike.congr_fun bb x
  simp only [LinearMap.comp_apply, LinearMap.smul_apply, map_smul,
    LinearMap.add_apply, map_add, p, q, LinearMap.id_apply] at h
  rw [← smul_add, smul_smul, unit] at h
  calc
    A (B x) + B (A x) =
        (2:ℝ) • ((1/2:ℝ) • (x + B (A x) + (A (B x) + x))) - (2:ℝ) • x := by module
    _ = 0 := by rw [h,sub_self]

/- An independent anticommuting involution exchanges the two signs. This
   supplies equal multiplicity even without a distinguished rest state. -/
theorem exchange (A B : V →ₗ[ℝ] V) (bb : B.comp B = LinearMap.id)
    (anti : ∀ x, A (B x) + B (A x) = 0) (r : ℝ) :
    ∃ e : (Module.End.eigenspace A r) ≃ₗ[ℝ] (Module.End.eigenspace A (-r)),
      ∀ x, (e x : V) = B x := by
  have move (t : ℝ) (x : V) (hx : A x = t • x) : A (B x) = (-t) • B x := by
    rw [neg_smul, ← map_smul, ← hx]
    exact eq_neg_of_add_eq_zero_left (anti x)
  have undo (x : V) : B (B x) = x := DFunLike.congr_fun bb x
  let e : (Module.End.eigenspace A r) ≃ₗ[ℝ] (Module.End.eigenspace A (-r)) :=
    { toFun := fun x => ⟨B x, Module.End.mem_eigenspace_iff.mpr
        (move r x (Module.End.mem_eigenspace_iff.mp x.property))⟩
      invFun := fun y => ⟨B y, Module.End.mem_eigenspace_iff.mpr (by
        simpa only [neg_neg] using move (-r) y (Module.End.mem_eigenspace_iff.mp y.property))⟩
      left_inv := by intro x; exact Subtype.ext (undo x)
      right_inv := by intro y; exact Subtype.ext (undo y)
      map_add' := by intro x y; exact Subtype.ext (map_add B (x : V) (y : V))
      map_smul' := by intro t x; exact Subtype.ext (map_smul B t (x : V)) }
  exact ⟨e, fun x => rfl⟩

end

end Frame

#print axioms Frame.scoreLaw
#print axioms Frame.transport
#print axioms Frame.finiteRigidity
#print axioms Frame.involution
#print axioms Frame.currentBound
#print axioms Frame.split
#print axioms Frame.twoKernels
#print axioms Frame.mixed
#print axioms Frame.exchange
