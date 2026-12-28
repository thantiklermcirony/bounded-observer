import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Analysis.Complex.Basic

/-!
R344. Identifiability of finite exponential sums at exact integer samples.

Each candidate may have a different set of nodes. When frequencies
alias at the sample spacing only the sum of coefficients at each node
is identifiable. The result concerns exact data and gives no condition
number or recovery guarantee for noisy data.
-/

namespace Moments344

open Finset

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- The first n moments on n distinct nodes determine every coefficient.
The matrix calculation is mathlib's Vandermonde determinant argument. -/
theorem zero_moments (u a : ι → ℂ) (hu : Function.Injective u)
    (h : ∀ j : ℕ, j < Fintype.card ι → ∑ i, a i * u i ^ j = 0) :
    ∀ i, a i = 0 := by
  let e := (Fintype.equivFin ι).symm
  have hz : (a ∘ e) = 0 := by
    apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero (hu.comp e.injective)
    intro j
    exact (e.sum_comp (fun i => a i * u i ^ (j : ℕ))).trans (h j j.isLt)
  intro i
  obtain ⟨k, rfl⟩ := e.surjective i
  exact congrFun hz k

/-- Compare two coefficient lists on the same distinct nodes. -/
theorem common_nodes (u a b : ι → ℂ) (hu : Function.Injective u)
    (h : ∀ j : ℕ, j < Fintype.card ι → ∑ i, a i * u i ^ j = ∑ i, b i * u i ^ j) :
    ∀ i, a i = b i := by
  have he : ∀ i, a i - b i = 0 := by
    apply zero_moments u (fun i => a i - b i) hu
    intro j hj
    simp only [sub_mul, sum_sub_distrib, h j hj, sub_self]
  exact fun i => sub_eq_zero.mp (he i)

/-- Total coefficient of a sampled node, including collisions. -/
noncomputable def weight (u a : ι → ℂ) (z : ℂ) : ℂ :=
  ∑ i ∈ univ.filter (fun i => u i = z), a i

/-- Regroup a moment on any containing finite set of nodes. -/
theorem regroup (u a : ι → ℂ) (S : Finset ℂ) (hs : ∀ i, u i ∈ S) (j : ℕ) :
    ∑ z : S, weight u a z * (z : ℂ) ^ j = ∑ i, a i * u i ^ j := by
  rw [← sum_subtype S (fun _ => Iff.rfl) (fun z => weight u a z * z ^ j)]
  refine Eq.trans ?_ (sum_fiberwise_of_maps_to (s := univ) (g := u)
    (fun i _ => hs i) (fun i => a i * u i ^ j))
  refine sum_congr rfl ?_
  intro z _
  rw [weight, sum_mul]
  refine sum_congr rfl ?_
  intro i hi
  rw [(mem_filter.mp hi).2]

/-- The two lists may be unrelated. Samples through one less than
the number of distinct nodes in their union determine all grouped
coefficients on that union. -/
theorem union_nodes (u a : ι → ℂ) (v b : κ → ℂ)
    (h : ∀ j : ℕ, j < (univ.image u ∪ univ.image v).card →
      ∑ i, a i * u i ^ j = ∑ k, b k * v k ^ j) :
    ∀ z ∈ univ.image u ∪ univ.image v, weight u a z = weight v b z := by
  let S := univ.image u ∪ univ.image v
  have hu : ∀ i, u i ∈ S := fun i => mem_union.mpr (Or.inl (mem_image_of_mem u (mem_univ i)))
  have hv : ∀ k, v k ∈ S := fun k => mem_union.mpr (Or.inr (mem_image_of_mem v (mem_univ k)))
  have he : ∀ z : S, weight u a z = weight v b z := by
    apply common_nodes (fun z : S => (z : ℂ)) (fun z => weight u a z)
      (fun z => weight v b z) Subtype.val_injective
    intro j hj
    rw [Fintype.card_coe] at hj
    rw [regroup u a S hu j, regroup v b S hv j]
    exact h j hj
  exact fun z hz => he ⟨z, hz⟩

/-- With at most 2N+1 sampled nodes in each candidate, the first
4N+2 samples suffice, even without knowing the overlap in advance. -/
theorem harmonic_budget (N : ℕ) (u a : ι → ℂ) (v b : κ → ℂ)
    (hu : (univ.image u).card ≤ 2 * N + 1) (hv : (univ.image v).card ≤ 2 * N + 1)
    (h : ∀ j : ℕ, j < 4 * N + 2 → ∑ i, a i * u i ^ j = ∑ k, b k * v k ^ j) :
    ∀ z ∈ univ.image u ∪ univ.image v, weight u a z = weight v b z := by
  apply union_nodes u a v b
  intro j hj
  have := card_union_le (univ.image u) (univ.image v)
  exact h j (by omega)

/-- A shared constant node saves one sample. It may be explicitly
listed with coefficient zero. The cardinality limits include that node. -/
theorem shared_constant_budget (N : ℕ) (u a : ι → ℂ) (v b : κ → ℂ)
    (hu : (univ.image u).card ≤ 2 * N + 1) (hv : (univ.image v).card ≤ 2 * N + 1)
    (hu1 : 1 ∈ univ.image u) (hv1 : 1 ∈ univ.image v)
    (h : ∀ j : ℕ, j < 4 * N + 1 → ∑ i, a i * u i ^ j = ∑ k, b k * v k ^ j) :
    ∀ z ∈ univ.image u ∪ univ.image v, weight u a z = weight v b z := by
  apply union_nodes u a v b
  intro j hj
  have he := card_union_add_card_inter (univ.image u) (univ.image v)
  have hp : 0 < (univ.image u ∩ univ.image v).card :=
    card_pos.mpr ⟨1, mem_inter.mpr ⟨hu1, hv1⟩⟩
  exact h j (by omega)

/-- Equality on the initial union-sized sample also fixes the entire
nonnegative integer sequence at the same sample spacing. -/
theorem all_samples (u a : ι → ℂ) (v b : κ → ℂ)
    (h : ∀ j : ℕ, j < (univ.image u ∪ univ.image v).card →
      ∑ i, a i * u i ^ j = ∑ k, b k * v k ^ j) :
    ∀ j : ℕ, ∑ i, a i * u i ^ j = ∑ k, b k * v k ^ j := by
  let S := univ.image u ∪ univ.image v
  have hu : ∀ i, u i ∈ S := fun i => mem_union.mpr (Or.inl (mem_image_of_mem u (mem_univ i)))
  have hv : ∀ k, v k ∈ S := fun k => mem_union.mpr (Or.inr (mem_image_of_mem v (mem_univ k)))
  intro j
  rw [← regroup u a S hu j, ← regroup v b S hv j]
  refine sum_congr rfl ?_
  intro z _
  rw [union_nodes u a v b h z z.property]

#print axioms zero_moments
#print axioms common_nodes
#print axioms regroup
#print axioms union_nodes
#print axioms harmonic_budget
#print axioms shared_constant_budget
#print axioms all_samples


/- An actual measurement record has signed sample numbers -2N,...,2N.
We store its finite exponential list after shifting the sample origin to
-2N. Each shifted weight is its true weight times the node to power -2N.
A listed zero weight is allowed, including at the constant node. -/
noncomputable section
variable {N : ℕ}

structure Series (N : ℕ) where
  root : Fin (2*N+1) → ℂ
  coeff : Fin (2*N+1) → ℂ
  fixed : 1 ∈ univ.image root

def Series.sample (x : Series N) (j : ℕ) : ℂ := ∑ i, x.coeff i * x.root i ^ j

def Series.line (x : Series N) (z : ℂ) : ℂ :=
  weight x.root x.coeff z * z^(2*N)

theorem lines_equal {x y : Series N}
    (agreement : ∀ j : ℕ, j < 4*N+1 → x.sample j = y.sample j) :
    x.line = y.line := by
  funext z
  have hx : (univ.image x.root).card ≤ 2*N+1 :=
    card_image_le.trans (by simp)
  have hy : (univ.image y.root).card ≤ 2*N+1 :=
    card_image_le.trans (by simp)
  unfold Series.line
  by_cases hz : z ∈ univ.image x.root ∪ univ.image y.root
  · rw [shared_constant_budget N _ _ _ _ hx hy x.fixed y.fixed agreement z hz]
  · have xz : ∀ i, x.root i ≠ z := fun i eq =>
      hz (mem_union.mpr (Or.inl (mem_image.mpr ⟨i,mem_univ i,eq⟩)))
    have yz : ∀ i, y.root i ≠ z := fun i eq =>
      hz (mem_union.mpr (Or.inr (mem_image.mpr ⟨i,mem_univ i,eq⟩)))
    simp [weight,xz,yz]

inductive Channel
  | scan | total | diff | joint

abbrev Data (N : ℕ) := Channel → Series N

def marker (x : Data N) (w : ℂ) : Prop :=
  w ≠ 1 ∧ 0.060 < ((x .scan).line w).re ∧ ((x .scan).line w).im < -0.005

/-- After the marker is identified, read six lines using only the
marker, its inverse, its square and the constant node. -/
def score (x : Data N) (w : ℂ) : ℂ :=
  (x .total).line 1 * (x .total).line (w^2) *
  (x .joint).line w * (x .joint).line w⁻¹ /
    ((x .diff).line w * (x .diff).line w⁻¹)

/-- Node calibration and score identifiability. No common step angle is
required between the two candidates. Non-aliasing and spectral orientation
supply the marker and its uniqueness. -/
theorem locate {x y : Data N} {w v : ℂ}
    (agree : ∀ ch j, j < 4*N+1 → (x ch).sample j = (y ch).sample j)
    (pick : marker x w) (unique : ∀ z, marker y z → z = v) :
    w = v ∧ score x w = score y v := by
  have eq (ch) := lines_equal (x := x ch) (y := y ch) (agree ch)
  have copy : marker y w := by
    unfold marker at *
    rw [← eq]
    exact pick
  have hw := unique w copy
  refine ⟨hw, ?_⟩
  unfold score
  rw [hw,eq .total,eq .joint,eq .diff]

/-- Given the endpoint calculation, neither division requires a guess
about the unobserved populations. -/
theorem score_value {x : Data N} {w rO rF rA rB eA eB : ℂ}
    (ho : (x .total).line 1 = rO)
    (hf : (x .total).line (w^2) = rF)
    (ha : (x .diff).line w = rA)
    (hb : (x .diff).line w⁻¹ = rB)
    (hu : (x .joint).line w = rA*eA)
    (hv : (x .joint).line w⁻¹ = rB*eB)
    (na : rA ≠ 0) (nb : rB ≠ 0) :
    score x w = rO*rF*eA*eB := by
  unfold score
  rw [ho,hf,hu,hv,ha,hb,div_eq_iff (mul_ne_zero na nb)]
  ac_rfl

end

#print axioms lines_equal
#print axioms locate
#print axioms score_value
end Moments344
