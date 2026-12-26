import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.LinearAlgebra.BilinearMap
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Balance211
noncomputable section

variable {ι : Type*} {r : ι → ι → ℝ} {o : ι} {h k : ι → ℝ}

def Cycles (r : ι → ι → ℝ) (o : ι) : Prop :=
  ∀ i j, r o i * r i j * r j o = r i o * r j i * r o j

def Balances (r : ι → ι → ℝ) (h : ι → ℝ) : Prop :=
  (∀ i, 0 < h i) ∧ ∀ i j, h i * r i j = h j * r j i

def weights (r : ι → ι → ℝ) (o i : ι) := r o i / r i o

def rescale (r : ι → ι → ℝ) (a b : ι → ℝ) (i j : ι) := a i * r i j * b j

theorem anchored_balance (hr : ∀ i j, 0 < r i j) (hc : Cycles r o) :
    Balances r (weights r o) ∧ weights r o o = 1 := by
  refine ⟨⟨fun i => div_pos (hr o i) (hr i o), ?_⟩, div_self (hr o o).ne'⟩
  intro i j
  unfold weights
  have hi := (hr i o).ne'
  have hj := (hr j o).ne'
  field_simp
  linear_combination hc i j

theorem cycles_of_balance (hb : Balances r h) (o : ι) : Cycles r o := by
  intro i j
  apply mul_left_cancel₀ (mul_ne_zero (mul_ne_zero (hb.1 o).ne' (hb.1 i).ne') (hb.1 j).ne')
  calc
    _ = (h o * r o i) * (h i * r i j) * (h j * r j o) := by ring
    _ = (h i * r i o) * (h j * r j i) * (h o * r o j) := by
      rw [hb.2 o i, hb.2 i j, hb.2 j o]
    _ = _ := by ring

theorem cycles_iff (hr : ∀ i j, 0 < r i j) (o : ι) :
    Cycles r o ↔ ∃ h, Balances r h := by
  constructor
  · exact fun hc => ⟨weights r o, (anchored_balance hr hc).1⟩
  · rintro ⟨h, hb⟩
    exact cycles_of_balance hb o

theorem at_anchor (hr : ∀ i j, 0 < r i j) (hb : Balances r h) (o i : ι) :
    h i = h o * weights r o i := by
  rw [weights, ← mul_div_assoc, eq_div_iff (hr i o).ne']
  exact hb.2 i o

theorem unique_scale (hr : ∀ i j, 0 < r i j) (hh : Balances r h) (hk : Balances r k)
    (o : ι) : ∃ s : ℝ, 0 < s ∧ ∀ i, k i = s * h i := by
  refine ⟨k o / h o, div_pos (hk.1 o) (hh.1 o), ?_⟩
  intro i
  rw [at_anchor hr hk o i, at_anchor hr hh o i, ← mul_assoc, div_mul_cancel₀ _ (hh.1 o).ne']

variable {a b : ι → ℝ}

theorem rescaled_balance (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i)
    (hh : Balances r h) :
    Balances (rescale r a b) (fun i => h i * b i / a i) := by
  refine ⟨fun i => div_pos (mul_pos (hh.1 i) (hb i)) (ha i), ?_⟩
  intro i j
  unfold rescale
  have hi := (ha i).ne'
  have hj := (ha j).ne'
  field_simp
  linear_combination b i * b j * hh.2 i j

theorem cycles_invariant (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i) :
    Cycles (rescale r a b) o ↔ Cycles r o := by
  have factor (i j : ι) :
      rescale r a b o i * rescale r a b i j * rescale r a b j o -
      rescale r a b i o * rescale r a b j i * rescale r a b o j =
      (a o * a i * a j * b o * b i * b j) *
        (r o i * r i j * r j o - r i o * r j i * r o j) := by
    unfold rescale
    ring
  constructor
  · intro hc i j
    have nz : a o * a i * a j * b o * b i * b j ≠ 0 :=
      (mul_pos (mul_pos (mul_pos (mul_pos (mul_pos (ha o) (ha i)) (ha j))
        (hb o)) (hb i)) (hb j)).ne'
    have h0 := sub_eq_zero.mpr (hc i j)
    rw [factor] at h0
    exact sub_eq_zero.mp ((mul_eq_zero.mp h0).resolve_left nz)
  · intro hc i j
    apply sub_eq_zero.mp
    rw [factor, hc i j, sub_self, mul_zero]

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
variable {x : ι → V} {L : ι → V →ₗ[ℝ] ℝ}

-- Symmetry on the generators makes every assignment j ↦ L j v
-- the restriction of a covector. The generators may be linearly dependent.
theorem covector_exists (span : Submodule.span ℝ (Set.range x) = ⊤)
    (sym : ∀ i j, L i (x j) = L j (x i)) (v : V) :
    ∃ l : V →ₗ[ℝ] ℝ, ∀ j, l (x j) = L j v := by
  have hv : v ∈ Submodule.span ℝ (Set.range x) := by rw [span]; exact Submodule.mem_top
  induction hv using Submodule.span_induction with
  | mem v hv =>
      obtain ⟨i, rfl⟩ := hv
      exact ⟨L i, sym i⟩
  | zero => exact ⟨0, by simp⟩
  | add u v _ _ hu hv =>
      obtain ⟨l, hl⟩ := hu
      obtain ⟨m, hm⟩ := hv
      exact ⟨l + m, fun j => by simp only [LinearMap.add_apply, hl, hm, map_add]⟩
  | smul a v _ hv =>
      obtain ⟨l, hl⟩ := hv
      exact ⟨a • l, fun j => by simp only [LinearMap.smul_apply, hl, map_smul]⟩

theorem symmetric_extension (span : Submodule.span ℝ (Set.range x) = ⊤)
    (sym : ∀ i j, L i (x j) = L j (x i)) :
    ∃! B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ, (∀ i, B (x i) = L i) ∧ ∀ u v, B u v = B v u := by
  choose l hl using covector_exists span sym
  let B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ := {
    toFun := l
    map_add' := by
      intro u v
      apply LinearMap.ext_on_range span
      intro j
      rw [hl, map_add, LinearMap.add_apply, hl, hl]
    map_smul' := by
      intro a v
      apply LinearMap.ext_on_range span
      intro j
      simp only [hl, map_smul, RingHom.id_apply, LinearMap.smul_apply] }
  have eval (v : V) (i : ι) : B v (x i) = L i v := hl v i
  have matchL (i : ι) : B (x i) = L i := by
    apply LinearMap.ext_on_range span
    intro j
    exact (eval (x i) j).trans (sym j i)
  have flip : B = B.flip := by
    apply LinearMap.ext_on_range span
    intro i
    rw [matchL]
    exact LinearMap.ext fun v => (eval v i).symm
  refine ⟨B, ⟨matchL, fun u v => ?_⟩, ?_⟩
  · exact congrArg (fun C : V →ₗ[ℝ] V →ₗ[ℝ] ℝ => C u v) flip
  · intro C hC
    exact LinearMap.ext_on_range span (fun i => (hC.1 i).trans (matchL i).symm)

-- The normalized weights convert the experimental readings into a unique
-- symmetric bilinear form on the whole span, with no metric assumption.
theorem anchored_form (span : Submodule.span ℝ (Set.range x) = ⊤)
    (obs : ∀ i j, L i (x j) = r i j) (hr : ∀ i j, 0 < r i j) (hc : Cycles r o) :
    ∃! B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ,
      (∀ i, B (x i) = weights r o i • L i) ∧ ∀ u v, B u v = B v u := by
  apply symmetric_extension (L := fun i => weights r o i • L i) span
  intro i j
  rw [LinearMap.smul_apply, LinearMap.smul_apply, obs, obs]
  exact (anchored_balance hr hc).1.2 i j

-- Changing representatives x i ↦ b i • x i and L i ↦ a i • L i
-- changes the anchor-normalized form by just one positive scalar.
theorem form_rescale (span : Submodule.span ℝ (Set.range x) = ⊤)
    (hr : ∀ i j, 0 < r i j) (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i)
    {B C : V →ₗ[ℝ] V →ₗ[ℝ] ℝ}
    (hB : ∀ i, B (x i) = weights r o i • L i)
    (hC : ∀ i, C (b i • x i) = weights (rescale r a b) o i • (a i • L i)) :
    0 < a o / b o ∧ C = (a o / b o) • B := by
  refine ⟨div_pos (ha o) (hb o), LinearMap.ext_on_range span ?_⟩
  intro i
  have scalar :
      weights (rescale r a b) o i * a i = b i * (a o / b o * weights r o i) := by
    unfold weights rescale
    have hi := (ha i).ne'
    have ho := (hb o).ne'
    have hx := (hr i o).ne'
    field_simp
  have h := hC i
  rw [map_smul, smul_smul, scalar, mul_smul] at h
  rw [LinearMap.smul_apply, hB, smul_smul]
  exact smul_right_injective (V →ₗ[ℝ] ℝ) (hb i).ne' h

end
end Balance211

#print axioms Balance211.anchored_balance
#print axioms Balance211.cycles_of_balance
#print axioms Balance211.cycles_iff
#print axioms Balance211.at_anchor
#print axioms Balance211.unique_scale
#print axioms Balance211.rescaled_balance
#print axioms Balance211.cycles_invariant
#print axioms Balance211.covector_exists
#print axioms Balance211.symmetric_extension
#print axioms Balance211.anchored_form
#print axioms Balance211.form_rescale
