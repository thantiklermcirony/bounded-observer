import Mathlib.LinearAlgebra.Prod
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Inside518.Memory

section Defect

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- A nonnegative affine function on the real line has zero slope. -/
theorem zeroSlope (c b : ℝ) (h : ∀ r : ℝ, 0 ≤ c + r * b) : b = 0 := by
  by_contra hb
  have ht := h ((-c - 1) / b)
  rw [div_mul_cancel₀ _ hb] at ht
  linarith

/-- A single test detects no mixed defect against a direction whose square
defect vanishes under that test. Only tests on the affine line are used. -/
theorem tested (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (K : W →ₗ[ℝ] W →ₗ[ℝ] W)
    (sJ : ∀ x y, J x y = J y x) (sK : ∀ x y, K x y = K y x)
    (Φ : V →ₗ[ℝ] W) (f : W →ₗ[ℝ] ℝ) (a v : V)
    (ha : f (Φ (J a a)) = f (K (Φ a) (Φ a)))
    (pos : ∀ r : ℝ, 0 ≤ f (Φ (J (v + r • a) (v + r • a)) -
      K (Φ (v + r • a)) (Φ (v + r • a)))) :
    f (Φ (J a v)) = f (K (Φ a) (Φ v)) := by
  have h : 2 * (f (Φ (J a v)) - f (K (Φ a) (Φ v))) = 0 := by
    apply zeroSlope (f (Φ (J v v)) - f (K (Φ v) (Φ v)))
    intro r
    have hp := pos r
    simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.smul_apply,
      smul_eq_mul, sJ v a, sK (Φ v) (Φ a), ha] at hp
    linarith only [hp]
  linarith

/-- Separating tests lift the scalar calculation to a product identity,
even between different input and output spaces. -/
theorem intertwine (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (K : W →ₗ[ℝ] W →ₗ[ℝ] W)
    (sJ : ∀ x y, J x y = J y x) (sK : ∀ x y, K x y = K y x)
    (Φ : V →ₗ[ℝ] W) (tests : Set (W →ₗ[ℝ] ℝ))
    (separate : ∀ x y, (∀ f ∈ tests, f x = f y) → x = y)
    (kadison : ∀ f ∈ tests, ∀ u, 0 ≤ f (Φ (J u u) - K (Φ u) (Φ u)))
    (a : V) (ha : Φ (J a a) = K (Φ a) (Φ a)) (v : V) :
    Φ (J a v) = K (Φ a) (Φ v) := by
  apply separate
  intro f hf
  exact tested J K sJ sK Φ f a v (congrArg f ha) (fun _ => kadison f hf _)

/-- Fixing an observable and its square forces commutation with Jordan
multiplication by the observable. -/
theorem protectedReference (J : V →ₗ[ℝ] V →ₗ[ℝ] V)
    (symm : ∀ x y, J x y = J y x) (Φ : V →ₗ[ℝ] V) (tests : Set (V →ₗ[ℝ] ℝ))
    (separate : ∀ x y, (∀ f ∈ tests, f x = f y) → x = y)
    (kadison : ∀ f ∈ tests, ∀ u, 0 ≤ f (Φ (J u u) - J (Φ u) (Φ u)))
    (a : V) (fixed : Φ a = a) (square : Φ (J a a) = J a a) (v : V) :
    Φ (J a v) = J a (Φ v) := by
  have h := intertwine J J symm symm Φ tests separate kadison a (by rw [square, fixed]) v
  rw [fixed] at h
  exact h

end Defect

section Reference

/-- The four coefficients are ordered I, X, Y, Z. The decomposition and
these reference multiplication rules are inputs to the following results. -/
abbrev Quad (V : Type*) := V × V × V × V

def px {V : Type*} [Zero V] (q : Quad V) : Quad V := (q.2.1, q.1, 0, 0)
def py {V : Type*} [Zero V] (q : Quad V) : Quad V := (q.2.2.1, 0, q.1, 0)
def pz {V : Type*} [Zero V] (q : Quad V) : Quad V := (q.2.2.2, 0, 0, q.1)

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- Protecting X and Z leaves a separate linear map on the Y coefficient. -/
theorem twoAxes (Φ : Quad V →ₗ[ℝ] Quad W)
    (hx : ∀ q, Φ (px q) = px (Φ q)) (hz : ∀ q, Φ (pz q) = pz (Φ q)) :
    ∃ f g : V →ₗ[ℝ] W, ∀ i x y z, Φ (i, x, y, z) = (f i, f x, g y, f z) := by
  let f := (LinearMap.fst ℝ W (W × W × W)).comp
    (Φ.comp (LinearMap.inl ℝ V (V × V × V)))
  let inY : V →ₗ[ℝ] Quad V := (LinearMap.inr ℝ V (V × V × V)).comp
    ((LinearMap.inr ℝ V (V × V)).comp (LinearMap.inl ℝ V V))
  let outY : Quad W →ₗ[ℝ] W := (LinearMap.fst ℝ W W).comp
    ((LinearMap.snd ℝ W (W × W)).comp (LinearMap.snd ℝ W (W × W × W)))
  let g := outY.comp (Φ.comp inY)
  have hi (v : V) : Φ (v, 0, 0, 0) = (f v, 0, 0, 0) := by
    change Φ (px (px (pz (pz (v, 0, 0, 0))))) = _
    rw [hx, hx, hz, hz]
    rfl
  have hX (v : V) : Φ (0, v, 0, 0) = (0, f v, 0, 0) := by
    change Φ (px (v, 0, 0, 0)) = _
    rw [hx, hi]
    rfl
  have hZ (v : V) : Φ (0, 0, 0, v) = (0, 0, 0, f v) := by
    change Φ (pz (v, 0, 0, 0)) = _
    rw [hz, hi]
    rfl
  have hY (v : V) : Φ (0, 0, v, 0) = (0, 0, g v, 0) := by
    have ax : px (Φ (0, 0, v, 0)) = 0 := by rw [← hx]; exact map_zero Φ
    have az : pz (Φ (0, 0, v, 0)) = 0 := by rw [← hz]; exact map_zero Φ
    have xi := congrArg Prod.fst ax
    have zi := congrArg Prod.fst az
    exact Prod.ext (congrArg (fun q => q.2.1) ax)
      (Prod.ext xi (Prod.ext rfl zi))
  refine ⟨f, g, ?_⟩
  intro i x y z
  have split : (i, x, y, z) = (i, 0, 0, 0) + (0, x, 0, 0) +
      (0, 0, y, 0) + (0, 0, 0, z) := by simp
  rw [split, map_add, map_add, map_add, hi, hX, hY, hZ]
  simp

/-- Commutation alone puts no equality requirement on g. Other device
conditions, such as the square inequality, must be checked separately. -/
theorem twoAxesConverse (Φ : Quad V →ₗ[ℝ] Quad W) (f g : V →ₗ[ℝ] W)
    (form : ∀ i x y z, Φ (i, x, y, z) = (f i, f x, g y, f z)) :
    (∀ q, Φ (px q) = px (Φ q)) ∧ (∀ q, Φ (pz q) = pz (Φ q)) := by
  constructor <;> rintro ⟨i, x, y, z⟩ <;> simp [form, px, pz]

/-- The third protected multiplication identifies the remaining coefficient. -/
theorem threeAxes (Φ : Quad V →ₗ[ℝ] Quad W)
    (hx : ∀ q, Φ (px q) = px (Φ q)) (hz : ∀ q, Φ (pz q) = pz (Φ q))
    (hy : ∀ q, Φ (py q) = py (Φ q)) :
    ∃ f : V →ₗ[ℝ] W, ∀ i x y z, Φ (i, x, y, z) = (f i, f x, f y, f z) := by
  obtain ⟨f, g, h⟩ := twoAxes Φ hx hz
  have eq : g = f := by
    apply LinearMap.ext
    intro v
    have a := hy (v, 0, 0, 0)
    change Φ (0, 0, v, 0) = _ at a
    rw [h, h] at a
    exact congrArg (fun q => q.2.2.1) a
  rw [eq] at h
  exact ⟨f, h⟩

end Reference

end Inside518.Memory

#print axioms Inside518.Memory.zeroSlope
#print axioms Inside518.Memory.tested
#print axioms Inside518.Memory.intertwine
#print axioms Inside518.Memory.protectedReference
#print axioms Inside518.Memory.twoAxes
#print axioms Inside518.Memory.twoAxesConverse
#print axioms Inside518.Memory.threeAxes
