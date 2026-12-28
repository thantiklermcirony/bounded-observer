import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Algebra.Equiv
import Mathlib.Algebra.Algebra.Subalgebra.Lattice
import Mathlib.Algebra.Star.StarAlgHom

/-!
# R348 · The intertwiner determines multiplication

Let T be complex linear, preserve the identity and intertwine the labelled
updates X ↦ φ(X) Cₐ. A shared idle label identifies the tick. Right multiplication
is then determined on the full algebra of forward translates. If that algebra
is the source, T is multiplicative everywhere. No positivity, inner product,
finite dimension or isometry assumption is used here.

For adjoints we require star-compatible ticks and either matching adjoint
labels or unitary controls. The latter case needs no extra labels. The final
equivalence statements assume the given linear map is a linear equivalence.
-/

namespace Algebra348
noncomputable section

variable {A B σ : Type*} [Ring A] [Ring B] [Algebra ℂ A] [Algebra ℂ B]
    {φ : A ≃ₐ[ℂ] A} {ψ : B ≃ₐ[ℂ] B} {C : σ → A} {D : σ → B}
    {T : A →ₗ[ℂ] B}

/-- Equality of the two labelled actions under a unital linear map. -/
structure Intertwines (T : A →ₗ[ℂ] B) (φ : A ≃ₐ[ℂ] A) (ψ : B ≃ₐ[ℂ] B)
    (C : σ → A) (D : σ → B) : Prop where
  unit : T 1 = 1
  idle : ∃ e, C e = 1 ∧ D e = 1
  action : ∀ a x, T (φ x * C a) = ψ (T x) * D a

def translates (φ : A ≃ₐ[ℂ] A) (C : σ → A) : Set A :=
  {x | ∃ (a : σ) (n : ℕ), (φ^[n]) (C a) = x}

variable (h : Intertwines T φ ψ C D)
include h

theorem tick (x : A) : T (φ x) = ψ (T x) := by
  obtain ⟨e, hc, hd⟩ := h.idle
  simpa only [hc, hd, mul_one] using h.action e x

theorem ticks (n : ℕ) (x : A) : T ((φ^[n]) x) = (ψ^[n]) (T x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply', tick h, ih, Function.iterate_succ_apply']

theorem right_control (a : σ) (x : A) : T (x * C a) = T x * D a := by
  obtain ⟨y, rfl⟩ := φ.surjective x
  rw [h.action, tick h]

theorem control (a : σ) : T (C a) = D a := by
  simpa only [one_mul, h.unit] using right_control h a 1

theorem translated_control (n : ℕ) (a : σ) :
    T ((φ^[n]) (C a)) = (ψ^[n]) (D a) := by
  rw [ticks h, control h]

theorem right_translate (a : σ) (n : ℕ) (x : A) :
    T (x * (φ^[n]) (C a)) = T x * (ψ^[n]) (D a) := by
  induction n generalizing x with
  | zero => exact right_control h a x
  | succ n ih =>
    obtain ⟨y, rfl⟩ := φ.surjective x
    rw [Function.iterate_succ_apply', ← map_mul, tick h, ih, map_mul, tick h,
      Function.iterate_succ_apply']

/-- Only the right factor needs to be generated. -/
theorem right_generated {y : A} (hy : y ∈ Algebra.adjoin ℂ (translates φ C)) :
    ∀ x, T (x * y) = T x * T y := by
  induction hy using Algebra.adjoin_induction with
  | mem y hy =>
    obtain ⟨a,n,rfl⟩ := hy
    intro x
    rw [right_translate h, translated_control h]
  | algebraMap r =>
    intro x
    rw [Algebra.algebraMap_eq_smul_one, mul_smul_comm, mul_one, map_smul, map_smul,
      h.unit, mul_smul_comm, mul_one]
  | add u v _ _ iu iv =>
    intro x
    rw [mul_add, map_add, iu, iv, map_add, mul_add]
  | mul u v _ _ iu iv =>
    intro x
    rw [← mul_assoc, iv, iu, iv, mul_assoc]

variable (gen : Algebra.adjoin ℂ (translates φ C) = ⊤)
include gen

theorem multiplicative (x y : A) : T (x * y) = T x * T y :=
  right_generated h (y := y) (by rw [gen]; trivial) x

omit h in
theorem algebra_equivalence (F : A ≃ₗ[ℂ] B)
    (hf : Intertwines F.toLinearMap φ ψ C D) :
    ∃ G : A ≃ₐ[ℂ] B, ∀ x, G x = F x :=
  ⟨AlgEquiv.ofLinearEquiv F (multiplicative hf gen), fun _ => rfl⟩

theorem unique {S : A →ₗ[ℂ] B} (hs : Intertwines S φ ψ C D) : T = S := by
  apply LinearMap.ext
  intro y
  have hy : y ∈ Algebra.adjoin ℂ (translates φ C) := by rw [gen]; trivial
  induction hy using Algebra.adjoin_induction with
  | mem y hy =>
    obtain ⟨a,n,rfl⟩ := hy
    rw [translated_control h, translated_control hs]
  | algebraMap r => rw [Algebra.algebraMap_eq_smul_one, map_smul, map_smul, h.unit, hs.unit]
  | add u v _ _ iu iv => rw [map_add, map_add, iu, iv]
  | mul u v _ _ iu iv => rw [multiplicative h gen, multiplicative hs gen, iu, iv]

/-- If the translated target controls generate, a unital linear intertwiner
already has full range. Injectivity is a separate question. -/
theorem onto_of_target (target : Algebra.adjoin ℂ (translates ψ D) = ⊤) :
    Function.Surjective T := by
  intro y
  have hy : y ∈ Algebra.adjoin ℂ (translates ψ D) := by rw [target]; trivial
  induction hy using Algebra.adjoin_induction with
  | mem y hy =>
    obtain ⟨a,n,rfl⟩ := hy
    exact ⟨_, translated_control h n a⟩
  | algebraMap r =>
    exact ⟨r • (1:A), by rw [map_smul, h.unit, Algebra.algebraMap_eq_smul_one]⟩
  | add _ _ _ _ iu iv =>
    obtain ⟨u, rfl⟩ := iu
    obtain ⟨v, rfl⟩ := iv
    exact ⟨u+v, map_add _ _ _⟩
  | mul _ _ _ _ iu iv =>
    obtain ⟨u, rfl⟩ := iu
    obtain ⟨v, rfl⟩ := iv
    exact ⟨u*v, multiplicative h gen _ _⟩

theorem target_generated (onto : Function.Surjective T) :
    Algebra.adjoin ℂ (translates ψ D) = ⊤ := by
  apply top_unique
  intro y hy
  clear hy
  obtain ⟨x, rfl⟩ := onto y
  have hx : x ∈ Algebra.adjoin ℂ (translates φ C) := by rw [gen]; trivial
  induction hx using Algebra.adjoin_induction with
  | mem x hx =>
    obtain ⟨a,n,rfl⟩ := hx
    rw [translated_control h]
    exact Algebra.subset_adjoin ⟨a,n,rfl⟩
  | algebraMap r =>
    rw [Algebra.algebraMap_eq_smul_one, map_smul, h.unit]
    exact Submodule.smul_mem (Algebra.adjoin ℂ (translates ψ D)).toSubmodule r
      (Algebra.adjoin ℂ (translates ψ D)).one_mem
  | add u v _ _ iu iv =>
    rw [map_add]
    exact (Algebra.adjoin ℂ (translates ψ D)).add_mem iu iv
  | mul u v _ _ iu iv =>
    rw [multiplicative h gen]
    exact (Algebra.adjoin ℂ (translates ψ D)).mul_mem iu iv

variable [StarRing A] [StarRing B] [StarModule ℂ A] [StarModule ℂ B]

omit h gen [StarModule ℂ A] [StarModule ℂ B] [StarRing B] in
theorem tick_star (hs : ∀ x, φ (star x) = star (φ x)) (n : ℕ) (x : A) :
    (φ^[n]) (star x) = star ((φ^[n]) x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply', ih, hs, Function.iterate_succ_apply']

variable (sa : ∀ x, φ (star x) = star (φ x)) (sb : ∀ x, ψ (star x) = star (ψ x))
include sa sb

theorem star_preserved (stars : ∀ a, T (star (C a)) = star (D a)) (x : A) :
    T (star x) = star (T x) := by
  have hx : x ∈ Algebra.adjoin ℂ (translates φ C) := by rw [gen]; trivial
  induction hx using Algebra.adjoin_induction with
  | mem x hx =>
    obtain ⟨a,n,rfl⟩ := hx
    rw [← tick_star sa, ticks h, stars, tick_star sb, translated_control h]
  | algebraMap r =>
    rw [Algebra.algebraMap_eq_smul_one, star_smul, star_one, map_smul, map_smul, h.unit,
      star_smul, star_one]
  | add u v _ _ iu iv => rw [star_add, map_add, iu, iv, map_add, star_add]
  | mul u v _ _ iu iv =>
    rw [star_mul, multiplicative h gen, iv, iu, multiplicative h gen, star_mul]

theorem adjoint_labels (labels : ∀ a, ∃ b, C b = star (C a) ∧ D b = star (D a))
    (x : A) : T (star x) = star (T x) := by
  apply star_preserved h gen sa sb _ x
  intro a
  obtain ⟨b, hc, hd⟩ := labels a
  rw [← hc, control h, hd]

/-- For unitary controls the adjoint matching comes for free. Only the
indicated one-sided equations in the two algebras are needed. -/
theorem unitary_adjoint (ua : ∀ a, star (C a) * C a = 1)
    (ub : ∀ a, D a * star (D a) = 1) (x : A) : T (star x) = star (T x) := by
  apply star_preserved h gen sa sb _ x
  intro a
  have hl : T (star (C a)) * D a = 1 := by
    rw [← right_control h, ua, h.unit]
  exact left_inv_eq_right_inv hl (ub a)

omit h in
theorem star_equivalence (F : A ≃ₗ[ℂ] B) (hf : Intertwines F.toLinearMap φ ψ C D)
    (stars : ∀ a, F (star (C a)) = star (D a)) :
    ∃ G : A ≃⋆ₐ[ℂ] B, ∀ x, G x = F x :=
  ⟨StarAlgEquiv.ofAlgEquiv (AlgEquiv.ofLinearEquiv F (multiplicative hf gen))
    (star_preserved hf gen sa sb stars), fun _ => rfl⟩

omit h in
theorem unitary_equivalence (F : A ≃ₗ[ℂ] B) (hf : Intertwines F.toLinearMap φ ψ C D)
    (ua : ∀ a, star (C a) * C a = 1) (ub : ∀ a, D a * star (D a) = 1) :
    ∃ G : A ≃⋆ₐ[ℂ] B, ∀ x, G x = F x :=
  ⟨StarAlgEquiv.ofAlgEquiv (AlgEquiv.ofLinearEquiv F (multiplicative hf gen))
    (unitary_adjoint hf gen sa sb ua ub), fun _ => rfl⟩

end
end Algebra348

#print axioms Algebra348.tick
#print axioms Algebra348.ticks
#print axioms Algebra348.right_control
#print axioms Algebra348.control
#print axioms Algebra348.translated_control
#print axioms Algebra348.right_translate
#print axioms Algebra348.right_generated
#print axioms Algebra348.multiplicative
#print axioms Algebra348.algebra_equivalence
#print axioms Algebra348.unique
#print axioms Algebra348.onto_of_target
#print axioms Algebra348.target_generated
#print axioms Algebra348.tick_star
#print axioms Algebra348.star_preserved
#print axioms Algebra348.adjoint_labels
#print axioms Algebra348.unitary_adjoint
#print axioms Algebra348.star_equivalence
#print axioms Algebra348.unitary_equivalence
