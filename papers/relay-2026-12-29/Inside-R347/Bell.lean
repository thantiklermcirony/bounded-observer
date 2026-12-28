import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.RCLike.Basic
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Finsupp.LinearCombination
import Mathlib.Tactic.Ring

/-!
A conditional Bell witness between two consecutive blocks of histories.
Each block must span the specified matrix units. These are unnormalized
linear filters. Physical implementation, common scaling, and event rates
are separate questions. The clock summand has arbitrary multiplicity σ
and may be a proper part of Ω. Columns of S carry an untouched spectator.
-/

namespace Bell347
noncomputable section
open Matrix
open scoped ComplexOrder

abbrev Mat (Ω : Type*) := Matrix Ω Ω ℂ
abbrev Labels := Bool × Bool

variable {ι σ Ω κ α β : Type*}

section Units

variable [DecidableEq Ω] [Fintype σ]

/-- One matrix unit on the selected summand, zero elsewhere. -/
def block (e : ι × σ ↪ Ω) (a b : ι) : Mat Ω :=
  ∑ t : σ, Matrix.single (e (a,t)) (e (b,t)) 1

variable [Fintype Ω]

theorem same (e : ι × σ ↪ Ω) (a b c : ι) :
    block e a b * block e b c = block e a c := by
  classical
  unfold block
  rw [Matrix.sum_mul]
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [Matrix.mul_sum, Finset.sum_eq_single t]
  · simp
  · intro s _ hst
    have h : e (b,t) ≠ e (b,s) := fun h => hst (congrArg Prod.snd (e.injective h)).symm
    exact Matrix.single_mul_single_of_ne _ _ _ _ h _
  · simp

theorem different (e : ι × σ ↪ Ω) (a b c d : ι) (hbc : b ≠ c) :
    block e a b * block e c d = 0 := by
  unfold block
  rw [Matrix.sum_mul]
  refine Finset.sum_eq_zero fun t _ => ?_
  rw [Matrix.mul_sum]
  refine Finset.sum_eq_zero fun s _ => ?_
  have h : e (b,t) ≠ e (c,s) := fun h => hbc (congrArg Prod.fst (e.injective h))
  exact Matrix.single_mul_single_of_ne _ _ _ _ h _

theorem product (e : ι × σ ↪ Ω) (r : Bool ↪ ι) (i j : ι) (a b : Bool) :
    block e j (r b) * block e (r a) i = if a = b then block e j i else 0 := by
  split
  · next h => rw [h, same]
  · next h => exact different _ _ _ _ _ (fun t => h (r.injective t.symm))

theorem selected (e : ι × σ ↪ Ω) (i j : ι) (S : Matrix Ω κ ℂ) (t : σ) (l : κ) :
    (block e j i * S) (e (j,t)) l = S (e (i,t)) l := by
  classical
  rw [block, Matrix.sum_mul, Matrix.sum_apply, Finset.sum_eq_single t]
  · simp
  · intro s _ hst
    have h : e (j,t) ≠ e (j,s) := fun h => hst (congrArg Prod.snd (e.injective h)).symm
    exact Matrix.single_mul_apply_of_ne _ _ _ _ _ h _
  · simp

theorem survives (e : ι × σ ↪ Ω) (i j : ι) (S : Matrix Ω κ ℂ)
    (t : σ) (l : κ) (h : S (e (i,t)) l ≠ 0) : block e j i * S ≠ 0 := by
  intro z
  apply h
  rw [← selected e i j S t l, z]
  rfl

end Units

variable [Fintype Ω]

def localRows [Fintype α] (F : α → Mat Ω) (c : Bool → α → ℂ) (a : Bool) : Mat Ω :=
  ∑ t : α, c a t • F t

def branch (X Y : Bool → Mat Ω) (S : Matrix Ω κ ℂ) (p : Labels) : Matrix Ω κ ℂ :=
  Y p.2 * X p.1 * S

def bell (D : Matrix Ω κ ℂ) (p : Labels) : Matrix Ω κ ℂ :=
  if p.1 = p.2 then D else 0

theorem two_filters [Fintype α] [Fintype β]
    (F : α → Mat Ω) (G : β → Mat Ω) (c : Bool → α → ℂ) (d : Bool → β → ℂ)
    (S : Matrix Ω κ ℂ) (p : Labels) :
    branch (localRows F c) (localRows G d) S p =
      ∑ y : β, ∑ x : α, (d p.2 y * c p.1 x) • (G y * F x * S) := by
  simp only [branch, localRows, Matrix.sum_mul, Matrix.mul_sum, Matrix.smul_mul,
    Matrix.mul_smul, Finset.smul_sum, smul_smul]
  rw [Finset.sum_comm]
  simp only [mul_comm]

theorem amplify [DecidableEq Ω] [Fintype σ] [Fintype α] [Fintype β]
    (e : ι × σ ↪ Ω) (r : Bool ↪ ι) (i j : ι) (F : α → Mat Ω) (G : β → Mat Ω)
    (hf : ∀ a, block e (r a) i ∈ Submodule.span ℂ (Set.range F))
    (hg : ∀ b, block e j (r b) ∈ Submodule.span ℂ (Set.range G)) :
    ∃ (c : Bool → α → ℂ) (d : Bool → β → ℂ), ∀ S : Matrix Ω κ ℂ,
      branch (localRows F c) (localRows G d) S = bell (block e j i * S) := by
  choose c hc using fun a => (Submodule.mem_span_range_iff_exists_fun ℂ).mp (hf a)
  choose d hd using fun b => (Submodule.mem_span_range_iff_exists_fun ℂ).mp (hg b)
  refine ⟨c,d,?_⟩
  intro S
  funext p
  unfold branch localRows bell
  rw [hd, hc, product e r]
  split <;> simp

variable [Fintype κ]

/-- Tracing out the final clock and the spectator gives a two-label matrix. -/
def density (v : Labels → Matrix Ω κ ℂ) : Mat Labels :=
  Matrix.of fun p q => (v p * (v q)ᴴ).trace

def mass (D : Matrix Ω κ ℂ) : ℂ := (D * Dᴴ).trace

theorem mass_pos {D : Matrix Ω κ ℂ} (hD : D ≠ 0) : 0 < mass D := by
  apply lt_of_le_of_ne (Matrix.posSemidef_self_mul_conjTranspose D).trace_nonneg
  exact fun h => hD (Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp h.symm)

theorem outer (D : Matrix Ω κ ℂ) (a b c d : Bool) :
    density (bell D) (a,b) (c,d) =
      if a = b ∧ c = d then mass D else 0 := by
  by_cases hab : a = b <;> by_cases hcd : c = d <;>
    simp [density, bell, mass, hab, hcd]

def marginal (R : Mat Labels) : Mat Bool :=
  Matrix.of fun a c => ∑ b : Bool, R (a,b) (c,b)

theorem reduced (D : Matrix Ω κ ℂ) :
    marginal (density (bell D)) = mass D • (1 : Mat Bool) := by
  ext a c
  cases a <;> cases c <;> simp [marginal, outer]

theorem total (D : Matrix Ω κ ℂ) :
    (density (bell D)).trace = 2 * mass D := by
  simp [Matrix.trace, Matrix.diag_apply, Fintype.sum_prod_type, outer,
    two_mul]

def partialTranspose (R : Mat Labels) : Mat Labels :=
  Matrix.of fun p q => R (p.1,q.2) (q.1,p.2)

def anti (p : Labels) : ℂ :=
  if p = (false,true) then 1 else if p = (true,false) then -1 else 0

theorem antisymmetric (D : Matrix Ω κ ℂ) :
    partialTranspose (density (bell D)) *ᵥ anti = (-mass D) • anti := by
  funext p
  obtain ⟨a,b⟩ := p
  cases a <;> cases b <;>
    simp [Matrix.mulVec, dotProduct, Fintype.sum_prod_type, anti,
      partialTranspose, outer]

theorem negative (D : Matrix Ω κ ℂ) :
    star anti ⬝ᵥ (partialTranspose (density (bell D)) *ᵥ anti) = -(2 * mass D) := by
  rw [antisymmetric]
  simp [dotProduct, Fintype.sum_prod_type, anti]
  ring

theorem npt {D : Matrix Ω κ ℂ} (hD : D ≠ 0) :
    ¬ (partialTranspose (density (bell D))).PosSemidef := by
  intro h
  have hp := h.dotProduct_mulVec_nonneg anti
  rw [negative, two_mul, neg_nonneg] at hp
  exact (add_pos (mass_pos hD) (mass_pos hD)).not_ge hp

/-- Before filtering, retain the individual path names in both blocks. -/
def histories (F : α → Mat Ω) (G : β → Mat Ω) (S : Matrix Ω κ ℂ) : Mat (α × β) :=
  Matrix.of fun p q => ((G p.2 * F p.1 * S) * (G q.2 * F q.1 * S)ᴴ).trace

def pt (R : Mat (α × β)) : Mat (α × β) :=
  Matrix.of fun p q => R (p.1,q.2) (q.1,p.2)

def rows (c : Bool → α → ℂ) (d : Bool → β → ℂ) : Matrix Labels (α × β) ℂ :=
  Matrix.of fun p q => c p.1 q.1 * star (d p.2 q.2)

variable [Fintype α] [Fintype β]

theorem transfer (F : α → Mat Ω) (G : β → Mat Ω)
    (c : Bool → α → ℂ) (d : Bool → β → ℂ) (S : Matrix Ω κ ℂ) :
    partialTranspose (density (branch (localRows F c) (localRows G d) S)) =
      rows c d * pt (histories F G S) * (rows c d)ᴴ := by
  ext p q
  simp only [partialTranspose, density, Matrix.of_apply, two_filters, Matrix.conjTranspose_sum,
    Matrix.conjTranspose_smul, Matrix.mul_sum, Matrix.sum_mul, Matrix.trace_sum,
    Matrix.mul_smul, Matrix.smul_mul, Finset.smul_sum, Matrix.trace_smul, smul_eq_mul,
    Matrix.mul_apply, Fintype.sum_prod_type, pt, histories, rows, Matrix.conjTranspose_apply,
    Finset.sum_mul, star_mul, star_star]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun u _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun x _ => ?_
  refine Finset.sum_congr rfl fun v _ => ?_
  ring

/-- A populated input row and the two span conditions preclude a
positive partial transpose already in the original two blocks. -/
theorem history_npt [DecidableEq Ω] [Fintype σ]
    (e : ι × σ ↪ Ω) (r : Bool ↪ ι) (i j : ι) (F : α → Mat Ω) (G : β → Mat Ω)
    (hf : ∀ a, block e (r a) i ∈ Submodule.span ℂ (Set.range F))
    (hg : ∀ b, block e j (r b) ∈ Submodule.span ℂ (Set.range G))
    (S : Matrix Ω κ ℂ) (t : σ) (l : κ) (h : S (e (i,t)) l ≠ 0) :
    ¬ (pt (histories F G S)).PosSemidef := by
  obtain ⟨c,d,hcd⟩ := amplify (κ := κ) e r i j F G hf hg
  intro hp
  have q := hp.mul_mul_conjTranspose_same (rows c d)
  rw [← transfer, hcd] at q
  exact npt (survives e i j S t l h) q

end
end Bell347

#print axioms Bell347.same
#print axioms Bell347.different
#print axioms Bell347.product
#print axioms Bell347.selected
#print axioms Bell347.survives
#print axioms Bell347.two_filters
#print axioms Bell347.amplify
#print axioms Bell347.mass_pos
#print axioms Bell347.outer
#print axioms Bell347.reduced
#print axioms Bell347.total
#print axioms Bell347.antisymmetric
#print axioms Bell347.negative
#print axioms Bell347.npt
#print axioms Bell347.transfer
#print axioms Bell347.history_npt
