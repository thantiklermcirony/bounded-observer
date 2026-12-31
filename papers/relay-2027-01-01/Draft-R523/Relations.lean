import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.Ring.Equiv
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace Inside523.Relations

variable {H I L B : Type*} [Group H] [Field L]

theorem same (x y : Option I → H) :
    (∀ i, (x none)⁻¹ * x (some i) = (y none)⁻¹ * y (some i)) ↔
      ∃ g : H, ∀ i, y i = g * x i := by
  constructor
  · intro h
    refine ⟨y none * (x none)⁻¹, ?_⟩
    intro i
    cases i with
    | none => simp [mul_assoc]
    | some i =>
      rw [mul_assoc, h, mul_inv_cancel_left]
  · rintro ⟨g,h⟩ i
    rw [h none, h (some i)]
    simp [mul_assoc]

/-- Transport of probabilities preserves their exact support. -/
theorem support (p : (Option I → H) → B → L) (σ : H → L ≃+* L)
    (law : ∀ g x b, p (fun i => g * x i) b = σ g (p x b))
    (x y : Option I → H)
    (eq : ∀ i, (x none)⁻¹ * x (some i) = (y none)⁻¹ * y (some i)) (b : B) :
    p x b = 0 ↔ p y b = 0 := by
  obtain ⟨g,h⟩ := (same x y).mp eq
  rw [funext h,law,map_eq_zero_iff _ (σ g).injective]

theorem coordinates :
    ∃ e : (Option I → H) ≃ H × (I → H),
      ∀ x, e x = (x none, fun i => (x none)⁻¹ * x (some i)) := by
  refine ⟨⟨fun x => (x none,fun i => (x none)⁻¹ * x (some i)),
    fun p i => Option.elim i p.1 (fun j => p.1 * p.2 j), ?_, ?_⟩, fun _ => rfl⟩
  · intro x
    funext i
    cases i <;> simp
  · intro p
    simp

theorem allFacts (p : (Option I → H) → B → L) (σ : H → L ≃+* L)
    (law : ∀ g x b, p (fun i => g * x i) b = σ g (p x b))
    (label : (Option I → H) → B)
    (exactly : ∀ x b, p x b ≠ 0 ↔ b = label x) :
    ∃ f : (I → H) → B, ∀ x, label x = f (fun i => (x none)⁻¹ * x (some i)) := by
  obtain ⟨e,he⟩ := coordinates (H := H) (I := I)
  refine ⟨fun r => label (e.symm (1,r)), ?_⟩
  intro x
  let y := e.symm (1,fun i => (x none)⁻¹ * x (some i))
  have eq := he y
  rw [show e y = (1,fun i => (x none)⁻¹ * x (some i)) from e.apply_symm_apply _] at eq
  have rel := congrArg Prod.snd eq
  apply (exactly y (label x)).mp
  exact (not_congr (support p σ law x y (congrFun rel) (label x))).mp
    ((exactly x (label x)).mpr rfl)

theorem compatible (x y z : H) : (x⁻¹ * y) * (y⁻¹ * z) = x⁻¹ * z := by
  simp [mul_assoc]

end Inside523.Relations

#print axioms Inside523.Relations.same
#print axioms Inside523.Relations.support
#print axioms Inside523.Relations.coordinates
#print axioms Inside523.Relations.allFacts
#print axioms Inside523.Relations.compatible
