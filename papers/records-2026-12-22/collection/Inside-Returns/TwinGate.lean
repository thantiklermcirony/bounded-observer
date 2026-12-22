import WeightedRun
noncomputable section
open QuietLift Matrix
namespace TwinGate
variable {X : Type*} [Fintype X] [DecidableEq X]
def lift (L : Matrix X X ℝ) : Sq X := fun i j => L i j
def start (L : Matrix X X ℝ) : Matrix (X × X) X ℂ :=
  fun t x => if t.1 = x then (Real.sqrt (L t.2 x) : ℂ) else 0
def reverse (X : Type*) [DecidableEq X] : Sq (X × X) :=
  fun t s => if t.swap = s then 1 else 0
def sensor (i : X) : Sq (X × X) :=
  diagonal (fun t => if i=t.1 then 1 else 0)
def root (μ : X → ℝ) : Matrix Unit X ℂ := fun _ i => Real.sqrt (μ i)

theorem back : reverse X * reverse X = 1 := by
  ext i j
  rw [Matrix.mul_apply,Finset.sum_eq_single_of_mem i.swap (Finset.mem_univ _)]
  · simp [reverse,Matrix.one_apply]
  · intro k _ e; simp [reverse,Ne.symm e]

omit [Fintype X] in
theorem hermitian : (reverse X)ᴴ = reverse X := by
  ext i j
  have e : j.swap = i ↔ i.swap = j := by
    constructor <;> rintro rfl <;> simp
  simp [Matrix.conjTranspose_apply,reverse,e]

variable {L : Matrix X X ℝ} {μ : X → ℝ}
theorem flip (i j k : X) :
    (reverse X * start L) (i,j) k =
      if j=k then (Real.sqrt (L i k) : ℂ) else 0 := by
  rw [Matrix.mul_apply,Finset.sum_eq_single_of_mem (j,i) (Finset.mem_univ _)]
  · simp [reverse,start]
  · intro u _ e; simp [reverse,Ne.symm e]

theorem iso (nn : ∀ i j, 0 ≤ L i j) (h : ∀ j, ∑ i, L i j = 1) :
    (start L)ᴴ * start L = 1 := by
  ext i j
  by_cases e : i = j
  · subst j
    simp [Matrix.mul_apply,start,Fintype.sum_prod_type,← Complex.ofReal_mul,
      Real.mul_self_sqrt (nn _ _),← Complex.ofReal_sum,h]
  · simp [Matrix.mul_apply,start,Fintype.sum_prod_type,e,Ne.symm e]

theorem read (i : X) : (start L)ᴴ * sensor i = pick i * (start L)ᴴ := by
  ext j k
  by_cases e : k.1=j
  · simp [sensor,pick,Matrix.mul_diagonal,Matrix.diagonal_mul,start,e]
  · simp [sensor,pick,Matrix.mul_diagonal,Matrix.diagonal_mul,start,e]

theorem blind (nn : ∀ i j, 0 ≤ L i j) (i : X) :
    (reverse X * start L)ᴴ * sensor i * (reverse X * start L) =
      diagonal (lift L i) := by
  ext j k
  rw [Matrix.mul_apply,Fintype.sum_prod_type]
  simp only [sensor,Matrix.mul_diagonal,Matrix.conjTranspose_apply,flip]
  by_cases e : j=k
  · subst k
    simp [lift,
      ← Complex.ofReal_mul,Real.mul_self_sqrt (nn _ _)]
  · simp [e,Ne.symm e]

theorem quiet (nn : ∀ i j, 0 ≤ L i j) (bal : ∀ i j, μ i*L j i = μ j*L i j) :
    reverse X * start L * (root μ)ᴴ = start L * (root μ)ᴴ := by
  ext ⟨i,j⟩ k
  rw [Matrix.mul_apply,Matrix.mul_apply]
  simp only [flip,start,Matrix.conjTranspose_apply,root]
  simp [← Complex.ofReal_mul,← Real.sqrt_mul (nn _ _),mul_comm (L _ _) (μ _),bal i j]

theorem realize (nn : ∀ i j, 0 ≤ L i j) (h : ∀ j, ∑ i, L i j = 1)
    (bal : ∀ i j, μ i*L j i = μ j*L i j) :
    Calibrated (start L) (reverse X) sensor (root μ) (lift L) :=
  ⟨iso nn h,back,hermitian,read,blind nn,quiet nn bal⟩
end TwinGate

#print axioms TwinGate.back
#print axioms TwinGate.hermitian
#print axioms TwinGate.flip
#print axioms TwinGate.iso
#print axioms TwinGate.read
#print axioms TwinGate.blind
#print axioms TwinGate.quiet
#print axioms TwinGate.realize
