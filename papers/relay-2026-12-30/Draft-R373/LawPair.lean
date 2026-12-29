import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef

/-!
R373. Testing two finite lists of paths with the founding return law.
No signal space or matrix dimension enters the observed discrepancy.
-/

namespace LawPair373
open Matrix Finset InsideKernel.Reconstruction
open scoped ComplexOrder

noncomputable section

variable {M ι : Type*} [Monoid M] [StarMul M] [Fintype ι]
    {W : M → ℂ} {n : ℕ} {Q : QuantumWeb M n}

/-- Only the four paired return tables enter this quantity. -/
def discrepancy (W : M → ℂ) (L R : ι → M) (c : ι → ℂ) : ℂ :=
  ∑ i, ∑ j, star (c i)*c j *
    (W (star (L i)*L j) - W (star (L i)*R j)
      - W (star (R i)*L j) + W (star (R i)*R j))

def combine (Q : QuantumWeb M n) (L : ι → M) (c : ι → ℂ) :=
  ∑ i, c i • Q.act (L i)

theorem pairing (h : ∀ g, (Q.act g).trace = W g) (L R : ι → M) (c d : ι → ℂ) :
    ((combine Q L c)ᴴ * combine Q R d).trace =
      ∑ i, ∑ j, star (c i)*d j * W (star (L i)*R j) := by
  unfold combine
  rw [conjTranspose_sum,Matrix.sum_mul]
  simp only [conjTranspose_smul,Matrix.mul_sum,Matrix.trace_sum,Matrix.smul_mul,
    Matrix.mul_smul,Matrix.trace_smul,smul_eq_mul]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [← h,map_mul,Q.echo]
  ring

theorem exact_square (h : ∀ g, (Q.act g).trace = W g) (L R : ι → M) (c : ι → ℂ) :
    discrepancy W L R c =
      ((combine Q L c - combine Q R c)ᴴ * (combine Q L c - combine Q R c)).trace := by
  rw [conjTranspose_sub,sub_mul,mul_sub,mul_sub,trace_sub,trace_sub,trace_sub,
    pairing h,pairing h,pairing h,pairing h]
  simp only [discrepancy,mul_add,mul_sub,sum_add_distrib,sum_sub_distrib]
  ring

theorem nonneg_in (h : ∀ g, (Q.act g).trace = W g) (L R : ι → M) (c : ι → ℂ) :
    0 ≤ discrepancy W L R c := by
  rw [exact_square h]
  exact (posSemidef_conjTranspose_mul_self _).trace_nonneg

theorem null_iff (h : ∀ g, (Q.act g).trace = W g) (L R : ι → M) (c : ι → ℂ) :
    (discrepancy W L R c).re = 0 ↔ combine Q L c = combine Q R c := by
  have hi := (Complex.nonneg_iff.mp (nonneg_in h L R c)).2
  have hz : (discrepancy W L R c).re = 0 ↔ discrepancy W L R c = 0 := by
    constructor
    · intro hr
      exact Complex.ext (by simpa using hr) (by simpa using hi.symm)
    · intro he
      rw [he,Complex.zero_re]
  rw [hz,exact_square h,trace_conjTranspose_mul_self_eq_zero_iff,sub_eq_zero]

/-- The original theorem supplies a finite representation, common to
all choices of path lists and complex coefficients. -/
theorem realization (law : Law W) :
    ∃ (d : ℕ) (A : QuantumWeb M d), (∀ g, (A.act g).trace = W g) ∧
      ∀ (L R : ι → M) (c : ι → ℂ),
        (discrepancy W L R c).re = 0 ↔ combine A L c = combine A R c := by
  obtain ⟨d,A,h⟩ := (one_law_iff_quantum W).mp law
  exact ⟨d,A,h,null_iff h⟩

theorem law_positive (law : Law W) (L R : ι → M) (c : ι → ℂ) :
    0 ≤ (discrepancy W L R c).re ∧ (discrepancy W L R c).im = 0 := by
  obtain ⟨d,A,h⟩ := (one_law_iff_quantum W).mp law
  obtain ⟨hr,hi⟩ := Complex.nonneg_iff.mp (nonneg_in h L R c)
  exact ⟨hr,hi.symm⟩

theorem every_realization (law : Law W) (L R : ι → M) (c : ι → ℂ) :
    (discrepancy W L R c).re = 0 ↔ ∀ (d : ℕ) (A : QuantumWeb M d),
      (∀ g, (A.act g).trace = W g) → combine A L c = combine A R c := by
  constructor
  · exact fun hz _ _ h => (null_iff h L R c).mp hz
  · intro hall
    obtain ⟨d,A,h⟩ := (one_law_iff_quantum W).mp law
    exact (null_iff h L R c).mpr (hall d A h)

/-- Finite comparison, with no need to identify the two matrix spaces. -/
theorem transport {M' : Type*} [Monoid M'] [StarMul M'] {W' : M' → ℂ}
    {n' : ℕ} {Q' : QuantumWeb M' n'}
    (h : ∀ g, (Q.act g).trace = W g) (h' : ∀ g, (Q'.act g).trace = W' g)
    {L R : ι → M} {L' R' : ι → M'} (c : ι → ℂ)
    (ll : ∀ i j, W (star (L i)*L j) = W' (star (L' i)*L' j))
    (lr : ∀ i j, W (star (L i)*R j) = W' (star (L' i)*R' j))
    (rl : ∀ i j, W (star (R i)*L j) = W' (star (R' i)*L' j))
    (rr : ∀ i j, W (star (R i)*R j) = W' (star (R' i)*R' j)) :
    combine Q L c = combine Q R c ↔ combine Q' L' c = combine Q' R' c := by
  rw [← null_iff h,← null_iff h']
  simp only [discrepancy,ll,lr,rl,rr]

def bracket (Q : QuantumWeb M n) (u : M) (a : ι → M) (c : ι → ℂ) :=
  Q.act u * combine Q a c - combine Q a c * Q.act u

theorem order_difference (Q : QuantumWeb M n) (u : M) (a : ι → M) (c : ι → ℂ) :
    combine Q (fun i => u*a i) c - combine Q (fun i => a i*u) c = bracket Q u a c := by
  simp only [bracket,combine,map_mul,Matrix.mul_sum,Matrix.sum_mul,
    Matrix.mul_smul,Matrix.smul_mul]

theorem order_iff (h : ∀ g, (Q.act g).trace = W g) (u : M) (a : ι → M) (c : ι → ℂ) :
    (discrepancy W (fun i => u*a i) (fun i => a i*u) c).re = 0 ↔
      Commute (Q.act u) (combine Q a c) := by
  rw [null_iff h,← sub_eq_zero,order_difference,bracket,sub_eq_zero]
  rfl

theorem right_factor (Q : QuantumWeb M n) (w : M) (L : ι → M) (c : ι → ℂ) :
    combine Q (fun i => L i*w) c = combine Q L c * Q.act w := by
  simp only [combine,map_mul,Matrix.sum_mul,Matrix.smul_mul]

theorem prepared_square (h : ∀ g, (Q.act g).trace = W g)
    (u w : M) (a : ι → M) (c : ι → ℂ) :
    discrepancy W (fun i => u*a i*w) (fun i => a i*u*w) c =
      ((bracket Q u a c * Q.act w)ᴴ * (bracket Q u a c * Q.act w)).trace := by
  rw [exact_square h,right_factor Q w (fun i => u*a i),
    right_factor Q w (fun i => a i*u),← sub_mul,order_difference]

theorem prepared_iff (h : ∀ g, (Q.act g).trace = W g)
    (u w : M) (a : ι → M) (c : ι → ℂ) :
    (discrepancy W (fun i => u*a i*w) (fun i => a i*u*w) c).re = 0 ↔
      bracket Q u a c * Q.act w = 0 := by
  rw [null_iff h,right_factor Q w (fun i => u*a i),
    right_factor Q w (fun i => a i*u),← sub_eq_zero,← sub_mul,order_difference]

theorem faithful_iff (h : ∀ g, (Q.act g).trace = W g)
    (u w : M) (a : ι → M) (c : ι → ℂ) (hw : IsUnit (Q.act w)) :
    (discrepancy W (fun i => u*a i*w) (fun i => a i*u*w) c).re = 0 ↔
      Commute (Q.act u) (combine Q a c) := by
  rw [prepared_iff h]
  have heq : bracket Q u a c * Q.act w = 0 ↔ bracket Q u a c = 0 := by
    constructor
    · intro he
      exact hw.mul_right_cancel (by rw [zero_mul,he])
    · intro he
      rw [he,zero_mul]
  rw [heq,bracket,sub_eq_zero]
  rfl

#print axioms pairing
#print axioms exact_square
#print axioms nonneg_in
#print axioms null_iff
#print axioms realization
#print axioms law_positive
#print axioms every_realization
#print axioms transport
#print axioms order_difference
#print axioms order_iff
#print axioms right_factor
#print axioms prepared_square
#print axioms prepared_iff
#print axioms faithful_iff

end
end LawPair373
