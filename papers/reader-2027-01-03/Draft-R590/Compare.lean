import Mathlib
/- R590. Algebra of comparing the same two boundary increments in either order.
   The positive cone and the ray resources are treated in the paper. -/
namespace Compare

def weight (c d t : ℝ) := 1 + c*t + d*t^2
noncomputable def first (a b c d u t : ℝ) :=
    (1+t*a)*(1+t*(b+t*u)/weight c d t)
def top (a b c d u t : ℝ) := a*b+u-b*c+(a*u-b*d)*t

theorem expansion (a b c d u t : ℝ) (hw : weight c d t ≠ 0) :
    first a b c d u t = 1+t*(a+b)+t^2*top a b c d u t / weight c d t := by
  unfold first
  field_simp
  unfold weight top
  ring

def poly (a b c d u f g v t : ℝ) :=
    top a b c d u t * weight f g t - top b a f g v t * weight c d t

theorem witnessed (a b c d u f g v t : ℝ) (hc : weight c d t ≠ 0)
    (hf : weight f g t ≠ 0) :
    (first a b c d u t - first b a f g v t)*weight c d t*weight f g t =
    t^2*poly a b c d u f g v t := by
  rw [expansion _ _ _ _ _ _ hc, expansion _ _ _ _ _ _ hf]
  unfold poly
  field_simp
  ring

theorem extrapolate (a b c d u f g v : ℝ) :
    (u-b*c)-(v-a*f) =
    4*poly a b c d u f g v 1 - 6*poly a b c d u f g v 2 +
    4*poly a b c d u f g v 3 - poly a b c d u f g v 4 := by
  unfold poly top weight
  ring

theorem equal_curvature (a b c d u f g v : ℝ)
    (tie : ∀ t : ℝ, t ∈ ({1,2,3,4} : Set ℝ) →
     weight c d t ≠ 0 ∧ weight f g t ≠ 0 ∧ first a b c d u t = first b a f g v t) :
    u-b*c = v-a*f := by
  have z (t : ℝ) (ht : t ∈ ({1,2,3,4} : Set ℝ)) (ht0 : t ≠ 0) :
      poly a b c d u f g v t=0 := by
    obtain ⟨hc,hf,he⟩ := tie t ht
    have e := witnessed a b c d u f g v t hc hf
    rw [he,sub_self,zero_mul,zero_mul] at e
    exact (mul_eq_zero.mp e.symm).resolve_left (pow_ne_zero _ ht0)
  apply sub_eq_zero.mp
  rw [extrapolate a b c d u f g v,z 1 (by simp) (by norm_num),
    z 2 (by simp) (by norm_num),z 3 (by simp) (by norm_num),z 4 (by simp) (by norm_num)]
  norm_num

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
def curvature (A : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (e x y : V) :=
    2*A x y-4*A e x*A e y

theorem recover (A B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (e : V)
    (ha : A e e=1) (hb : B e e=1)
    (same : ∀ x y, curvature A e x y = curvature B e x y) : A=B := by
  have rows (y : V) : A e y=B e y := by
    have h := same e y
    unfold curvature at h
    rw [ha,hb] at h
    linarith
  ext x y
  have h := same x y
  unfold curvature at h
  rw [rows,rows] at h
  linarith

theorem mixed_basis {S T : Set V} (A B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (s : Submodule.span ℝ S = ⊤) (t : Submodule.span ℝ T = ⊤)
    (same : ∀ x ∈ S, ∀ y ∈ T, A x y=B x y) : A=B := by
  have rows (x : V) (hx : x ∈ S) : A x=B x := by
    apply LinearMap.ext
    intro y
    have hy : y ∈ Submodule.span ℝ T := by rw [t]; exact Submodule.mem_top
    induction hy using Submodule.span_induction with
    | mem w hw => exact same x hx w hw
    | zero => simp
    | add u v _ _ iu iv => rw [map_add,map_add,iu,iv]
    | smul r v _ iv => rw [map_smul,map_smul,iv]
  apply LinearMap.ext
  intro x
  have h : x ∈ Submodule.span ℝ S := by rw [s]; exact Submodule.mem_top
  induction h using Submodule.span_induction with
  | mem v hv => exact rows v hv
  | zero => simp
  | add u v _ _ iu iv => rw [map_add,map_add,iu,iv]
  | smul r v _ iv => rw [map_smul,map_smul,iv]
end Compare
#print axioms Compare.expansion
#print axioms Compare.witnessed
#print axioms Compare.extrapolate
#print axioms Compare.equal_curvature
#print axioms Compare.recover
#print axioms Compare.mixed_basis
