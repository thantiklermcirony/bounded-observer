import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CurrentLaw

noncomputable section

variable {ι V : Type*} [AddCommGroup V] [Module ℝ V]

abbrev Meter (V : Type*) [AddCommGroup V] [Module ℝ V] := V →ₗ[ℝ] ℝ
abbrev Form (V : Type*) [AddCommGroup V] [Module ℝ V] := V →ₗ[ℝ] Meter V

def Covers (p : ι → V) : Prop := ∀ x, x ∈ Submodule.span ℝ (Set.range p)

theorem meterUnique (p : ι → V) (cov : Covers p) (f g : Meter V)
    (eq : ∀ i, f (p i) = g (p i)) : f = g := by
  apply LinearMap.ext
  intro x
  have h := cov x
  induction h using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨i,rfl⟩ := hx
    exact eq i
  | zero => simp
  | add x y _ _ hx hy => rw [map_add,map_add,hx,hy]
  | smul a x _ hx => rw [map_smul,map_smul,hx]

theorem meterExists (p : ι → V) (cov : Covers p) (w : ι → Meter V)
    (recip : ∀ i j, w i (p j) = w j (p i)) (x : V) :
    ∃ f : Meter V, ∀ i, f (p i) = w i x := by
  have h := cov x
  induction h using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨i,rfl⟩ := hx
    exact ⟨w i,recip i⟩
  | zero => exact ⟨0, by simp⟩
  | add x y _ _ hx hy =>
    obtain ⟨u,hu⟩ := hx
    obtain ⟨v,hv⟩ := hy
    exact ⟨u+v, by intro i; simp only [LinearMap.add_apply,hu,hv,map_add]⟩
  | smul a x _ hx =>
    obtain ⟨u,hu⟩ := hx
    exact ⟨a • u, by intro i; simp only [LinearMap.smul_apply,hu,map_smul]⟩

theorem symmetricForm (p : ι → V) (cov : Covers p) (w : ι → Meter V)
    (recip : ∀ i j, w i (p j) = w j (p i)) :
    ∃ G : Form V, (∀ i, G (p i) = w i) ∧ (∀ x y, G x y = G y x) ∧
      (∀ F : Form V, (∀ i, F (p i) = w i) → F = G) := by
  choose f hf using meterExists p cov w recip
  let G : Form V :=
    { toFun := f
      map_add' := by
        intro x y
        apply meterUnique p cov
        intro i
        simp only [hf,map_add,LinearMap.add_apply]
      map_smul' := by
        intro a x
        apply meterUnique p cov
        intro i
        simp only [hf,map_smul,LinearMap.smul_apply,RingHom.id_apply] }
  have spec (x : V) (i : ι) : G x (p i) = w i x := hf x i
  have acts (i : ι) : G (p i) = w i := by
    apply meterUnique p cov
    intro j
    rw [spec,recip]
  refine ⟨G,acts,?_,?_⟩
  · intro x y
    have hy := cov y
    induction hy using Submodule.span_induction with
    | mem y h =>
      obtain ⟨i,rfl⟩ := h
      rw [spec,acts]
    | zero => simp
    | add a b _ _ ha hb => rw [map_add,map_add,LinearMap.add_apply,ha,hb]
    | smul a b _ hb => rw [map_smul,map_smul,LinearMap.smul_apply,hb]
  · intro F agree
    apply LinearMap.ext
    intro x
    have h := cov x
    induction h using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨i,rfl⟩ := hx
      rw [agree,acts]
    | zero => simp
    | add x y _ _ hx hy => simp only [map_add,hx,hy]
    | smul a x _ hx => simp only [map_smul,hx]


def Carries (p : ι → V) (e : ι → ℝ) (j : ι → ι → Meter V) : Prop :=
  ∀ i k, e i - e k = j i k (p i - p k)

def Dark (v : ι → Meter V) (j : ι → ι → Meter V) : Prop :=
  ∀ i k, v i + v k = (2:ℝ) • j i k

theorem transfer {p : ι → V} {e : ι → ℝ} {j : ι → ι → Meter V} {v : ι → Meter V}
    (c : Carries p e j) (d : Dark v j) (i k : ι) :
    2*(e i - e k) = v i (p i) - v i (p k) + (v k (p i) - v k (p k)) := by
  have h := congrArg (fun f : Meter V => f (p i - p k)) (d i k)
  simp only [LinearMap.add_apply,LinearMap.smul_apply,smul_eq_mul] at h
  rw [c i k,← h,map_sub,map_sub]

theorem currentsSelectForm (p : ι → V) (e : ι → ℝ) (v : ι → Meter V)
    (j : ι → ι → Meter V) (c : Carries p e j) (d : Dark v j) (o : ι)
    (cov : Covers (fun i => p i - p o)) :
    ∃ G : Form V, (∀ i, G (p i - p o) = v i - v o) ∧
      (∀ x y, G x y = G y x) ∧
      (∀ F : Form V, (∀ i, F (p i - p o) = v i - v o) → F = G) ∧
      ∀ i, 2*(e i - e o - v o (p i - p o)) = G (p i - p o) (p i - p o) := by
  have r (i k : ι) : (v i - v o) (p k - p o) = (v k - v o) (p i - p o) := by
    simp only [LinearMap.sub_apply,map_sub]
    linarith only [transfer c d i k, transfer c d i o, transfer c d k o]
  obtain ⟨G,act,sym,uniq⟩ := symmetricForm (fun i => p i - p o) cov (fun i => v i - v o) r
  refine ⟨G,act,sym,uniq,?_⟩
  intro i
  change ∀ i, G (p i - p o) = v i - v o at act
  rw [act,LinearMap.sub_apply,map_sub,map_sub]
  linarith only [transfer c d i o]

theorem converse (p : ι → V) (e : ι → ℝ) (v : ι → Meter V)
    (G : Form V) (o : ι) (act : ∀ i, G (p i - p o) = v i - v o)
    (sym : ∀ x y, G x y = G y x)
    (curve : ∀ i, 2*(e i - e o - v o (p i - p o)) = G (p i - p o) (p i - p o)) :
    ∃ j, Carries p e j ∧ Dark v j := by
  refine ⟨fun i k => (1/2:ℝ) • (v i + v k), ?_, ?_⟩
  · intro i k
    have h := sym (p i - p o) (p k - p o)
    have l := curve i
    have r := curve k
    simp only [act,LinearMap.sub_apply,map_sub] at h l r
    simp only [LinearMap.smul_apply,smul_eq_mul,LinearMap.add_apply,map_sub]
    linarith only [h,l,r]
  · intro i k
    rw [smul_smul]
    norm_num
open Matrix InsideKernel.Reconstruction
open scoped ComplexOrder
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

def port (W : M → ℂ) (a b : M) : ℝ :=
  (W (star a * a) - W (star a * b) - (W (star b * a) - W (star b * b))).re

theorem portNonnegative (law : Law W) (a b : M) : 0 ≤ port W a b := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum W).mp law
  have hp := (Complex.nonneg_iff.mp
    (posSemidef_conjTranspose_mul_self (Q.act a - Q.act b)).trace_nonneg).1
  rw [conjTranspose_sub,sub_mul,mul_sub,mul_sub,trace_sub,trace_sub,trace_sub,
      ← Q.echo,← Q.echo,← map_mul,← map_mul,← map_mul,← map_mul,h,h,h,h] at hp
  exact hp

theorem zeroSlope (law : Law W) (a b : ℝ → M)
    (dark : port W (a 0) (b 0) = 0) {r : ℝ}
    (deriv : HasDerivAt (fun t => port W (a t) (b t)) r 0) : r = 0 := by
  have m : IsLocalMin (fun t => port W (a t) (b t)) 0 := by
    apply IsMinOn.isLocalMin (s := Set.univ) _ (Filter.univ_mem)
    intro t _
    exact dark.le.trans (portNonnegative law _ _)
  exact m.hasDerivAt_eq_zero deriv

theorem lawToForm (law : Law W) (p : ι → V) (e : ι → ℝ)
    (v : ι → Meter V) (j : ι → ι → Meter V)
    (paths : ι → V → ℝ → M)
    (cal : ∀ i k x, port W (paths i x 0) (paths k x 0) = 0)
    (meter : ∀ i k x, HasDerivAt (fun t => port W (paths i x t) (paths k x t))
      (v i x + v k x - 2*j i k x) 0)
    (carry : Carries p e j) (o : ι) (cov : Covers (fun i => p i - p o)) :
    ∃ G : Form V, (∀ i, G (p i - p o) = v i - v o) ∧
      (∀ x y, G x y = G y x) ∧
      (∀ F : Form V, (∀ i, F (p i - p o) = v i - v o) → F = G) ∧
      ∀ i, 2*(e i - e o - v o (p i - p o)) = G (p i - p o) (p i - p o) := by
  apply currentsSelectForm p e v j carry _ o cov
  intro i k
  apply LinearMap.ext
  intro x
  rw [LinearMap.add_apply,LinearMap.smul_apply,smul_eq_mul]
  exact sub_eq_zero.mp (zeroSlope law (paths i x) (paths k x) (cal i k x) (meter i k x))

end

end CurrentLaw

#print axioms CurrentLaw.meterUnique
#print axioms CurrentLaw.meterExists
#print axioms CurrentLaw.symmetricForm
#print axioms CurrentLaw.transfer
#print axioms CurrentLaw.currentsSelectForm
#print axioms CurrentLaw.converse
#print axioms CurrentLaw.portNonnegative
#print axioms CurrentLaw.zeroSlope
#print axioms CurrentLaw.lawToForm
