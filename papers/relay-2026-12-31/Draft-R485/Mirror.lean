import Span

namespace Mirror485
open Span485 Module Submodule
variable {K V W α : Type} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

def back (r : α → α) (w : List α) := w.reverse.map r

def Mirrored (T : α → Module.End K V) (r : α → α) (B : V →ₗ[K] V →ₗ[K] K) : Prop :=
  ∀ a x y, B (T a x) y = B x (T (r a) y)

theorem rewind (T : α → Module.End K V) (r : α → α)
    (B : V →ₗ[K] V →ₗ[K] K) (h : Mirrored T r B) (x : V) (v w : List α) :
    B (run T x v) (run T x w) = B x (run T x (back r v ++ w)) := by
  induction v generalizing w with
  | nil => rfl
  | cons a v ih =>
    change B (T a (run T x v)) (run T x w) = _
    rw [h]
    change B (run T x v) (run T x (r a::w)) = _
    rw [ih]
    simp [back]

theorem liftPair {s : Set (V × W)} (B : V →ₗ[K] V →ₗ[K] K) (C : W →ₗ[K] W →ₗ[K] K)
    (h : ∀ x ∈ s, ∀ y ∈ s, B x.1 y.1 = C x.2 y.2)
    {x y : V × W} (hx : x ∈ span K s) (hy : y ∈ span K s) :
    B x.1 y.1 = C x.2 y.2 := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    induction hy using Submodule.span_induction with
    | mem y hy => exact h x hx y hy
    | zero => simp
    | add _ _ _ _ p q => simp [p,q]
    | smul _ _ _ p => simp [p]
  | zero => simp
  | add _ _ _ _ p q => simp [p,q]
  | smul _ _ _ p => simp [p]

variable [FiniteDimensional K V] [FiniteDimensional K W]

omit [FiniteDimensional K W] in
theorem projection (s : Submodule K (V × W))
    (B : V →ₗ[K] V →ₗ[K] K) (C : W →ₗ[K] W →ₗ[K] K)
    (pd : ∀ z, C z z = 0 → z = 0)
    (h : ∀ z ∈ s, B z.1 z.1 = C z.2 z.2) :
    finrank K s ≤ finrank K V := by
  let F := (LinearMap.fst K V W).domRestrict s
  apply LinearMap.finrank_le_finrank_of_injective (f := F)
  intro a b e
  have e₁ : a.val.1 = b.val.1 := e
  have t := h (a.val-b.val) (s.sub_mem a.property b.property)
  have e₂ : a.val.2 - b.val.2 = 0 := pd _ (by simpa [e₁] using t.symm)
  exact Subtype.ext (Prod.ext e₁ (sub_eq_zero.mp e₂))

theorem shorter (T : α → Module.End K V) (U : α → Module.End K W)
    (r : α → α) (B : V →ₗ[K] V →ₗ[K] K) (C : W →ₗ[K] W →ₗ[K] K)
    (hT : Mirrored T r B) (hU : Mirrored U r C) (pd : ∀ z, C z z = 0 → z = 0)
    (x : V) (y : W) (hx : x ≠ 0) (k : ℕ) (b : finrank K V ≤ k)
    (h : ∀ w : List α, w.length ≤ k+k → B x (run T x w) = C y (run U y w)) :
    ∀ w, B x (run T x w) = C y (run U y w) := by
  have nz : (x,y) ≠ 0 := fun e => hx (congrArg Prod.fst e)
  have gram : ∀ z ∈ reach (pair T U) (x,y) k, B z.1 z.1 = C z.2 z.2 := by
    intro z hz
    apply liftPair B C _ hz hz
    rintro _ ⟨v,hv,rfl⟩ _ ⟨w,hw,rfl⟩
    rw [together,together]
    exact (rewind T r B hT x v w).trans ((h _ (by simp [back]; omega)).trans
        (rewind U r C hU y v w).symm)
  have lim := (projection _ B C pd gram).trans b
  have one : 0 < k := (finrank_pos_iff.mpr (nontrivial_of_ne x 0 hx)).trans_le b
  obtain _|l := k
  · omega
  have z := propagate (pair T U) (x,y) nz ((B x).coprod (-(C y))) l lim
  simp only [together,LinearMap.coprod_apply,LinearMap.neg_apply,← sub_eq_add_neg,sub_eq_zero] at z
  exact z fun w hw => h w (by omega)

end Mirror485

#print axioms Mirror485.rewind
#print axioms Mirror485.liftPair
#print axioms Mirror485.projection
#print axioms Mirror485.shorter
