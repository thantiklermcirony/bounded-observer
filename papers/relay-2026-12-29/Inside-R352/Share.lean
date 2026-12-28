import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Data.Matrix.ColumnRowPartitioned
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.DotProduct

/-! R352. When two exact gate realizations must be the same ray.
All matrices are complex. Orthogonal target matrices are a special case.
The scalar-commutant and trace hypotheses refer to the target gates. -/

namespace Share352
noncomputable section
open Matrix
open scoped ComplexConjugate ComplexOrder

abbrev Mat (m n : ℕ) := Matrix (Fin m) (Fin n) ℂ
variable {d n : ℕ}

section Dimension
variable {T U : Mat d n}

/-- Orthogonal blocks of full column rank consume at least 2n dimensions.
    The second Gram need only be a nonzero multiple of the identity. -/
theorem room (ht : Tᴴ * T = 1) (orth : Tᴴ * U = 0) {h : ℂ}
    (hu : Uᴴ * U = h • (1 : Mat n n)) (hn : h ≠ 0) :
    n * 2 ≤ d := by
  have back : Uᴴ * T = 0 := by
    simpa only [conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_zero]
      using congrArg Matrix.conjTranspose orth
  let L := fromRows Tᴴ (h⁻¹ • Uᴴ)
  let A := fromCols T U
  have left : L * A = 1 := by
    rw [show L = fromRows Tᴴ (h⁻¹ • Uᴴ) from rfl,show A = fromCols T U from rfl,
      fromRows_mul_fromCols,ht,orth,Matrix.smul_mul,Matrix.smul_mul,back,smul_zero,hu,
      inv_smul_smul₀ hn,fromBlocks_one]
  have r := (rank_mul_le_left L A).trans L.rank_le_card_width
  rw [left,rank_one,Fintype.card_sum,Fintype.card_fin,Fintype.card_fin] at r
  omega

theorem overlap (thin : d < n * 2) (ht : Tᴴ * T = 1) (hu : Uᴴ * U = 1) :
    Tᴴ * U ≠ 0 := by
  intro orth
  exact (not_le.mpr thin) (room ht orth (h:=1) (by rw [one_smul,hu]) one_ne_zero)

/-- If C = T*U and C*C is scalar, either the embeddings already span
    the same subspace, or the two orthogonalized blocks need full room. -/
theorem full_overlap (thin : d < n * 2) (ht : Tᴴ * T = 1) (hu : Uᴴ * U = 1)
    {h : ℂ} (gram : (Tᴴ * U)ᴴ * (Tᴴ * U) = h • (1 : Mat n n)) :
    h = 1 ∧ U = T * (Tᴴ * U) := by
  let X := U - T * (Tᴴ * U)
  have orth : Tᴴ * X = 0 := by
    unfold X
    rw [Matrix.mul_sub,← Matrix.mul_assoc,ht,Matrix.one_mul,sub_self]
  have ss : Xᴴ * X = (1-h) • (1 : Mat n n) := by
    calc
      _ = Uᴴ * X := by
        change (U - T * (Tᴴ * U))ᴴ * X = _
        rw [conjTranspose_sub,Matrix.sub_mul,conjTranspose_mul,Matrix.mul_assoc,orth,
          Matrix.mul_zero,sub_zero]
      _ = _ := by
        unfold X
        rw [Matrix.mul_sub,hu,← Matrix.mul_assoc,sub_smul,one_smul,← gram,
          conjTranspose_mul,conjTranspose_conjTranspose]
  have e : h = 1 := by
    by_contra ne
    exact (not_le.mpr thin) (room ht orth ss (sub_ne_zero.mpr (Ne.symm ne)))
  rw [e,sub_self,zero_smul] at ss
  exact ⟨e,sub_eq_zero.mp (Matrix.conjTranspose_mul_self_eq_zero.mp ss)⟩

end Dimension

def phase (z : ℂ) : Prop := conj z * z = 1

theorem unit_iff (z : ℂ) : phase z ↔ ‖z‖ = 1 := by
  rw [phase,mul_comm,Complex.mul_conj,Complex.normSq_eq_norm_sq,← Complex.ofReal_one,
    Complex.ofReal_inj,sq_eq_one_iff,or_iff_left (by linarith [norm_nonneg z])]

theorem relative {c b : ℂ} (hc : phase c) (hb : phase b) :
    phase (c * conj b) := by
  rw [phase,map_mul,starRingEnd_self_apply,show conj c*b*(c*conj b) =
    (conj c*c)*(conj b*b) by ring,show conj c*c=1 from hc,show conj b*b=1 from hb,one_mul]

theorem intertwine {T U : Mat d n} {W : Mat d d} {R : Mat n n}
    {c b : ℂ} (hw : Wᴴ * W = 1) (hc : phase c) (hb : phase b)
    (ht : W * T = c • (T * R)) (hu : W * U = b • (U * R)) :
    Rᴴ * (Tᴴ * U) * R = (c * conj b) • (Tᴴ * U) := by
  have prod : (W*T)ᴴ * (W*U) = Tᴴ * U := by
    rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ,hw,Matrix.one_mul]
  have coeff : (c*conj b)*(conj c*b)=1 := by
    rw [show (c*conj b)*(conj c*b)=(conj c*c)*(conj b*b) by ring,
      show conj c*c=1 from hc,show conj b*b=1 from hb,one_mul]
  have form : Tᴴ * U = (conj c*b) • (Rᴴ * (Tᴴ * U) * R) := by
    conv => lhs; rw [← prod]
    rw [ht,hu,conjTranspose_smul,conjTranspose_mul,Matrix.smul_mul,Matrix.mul_smul,
      smul_smul]
    simp only [Matrix.mul_assoc]
    rfl
  conv => rhs; rw [form,smul_smul,coeff,one_smul]

theorem untwist {C R : Mat n n} (hr : Rᴴ * R = 1) {q : ℂ}
    (twist : Rᴴ * C * R = q • C) :
    C * R = q • (R * C) := by
  have h := congrArg (fun X : Mat n n => R*X) twist
  change R*(Rᴴ*C*R) = R*(q • C) at h
  rw [← Matrix.mul_assoc,← Matrix.mul_assoc,(mul_eq_one_comm.mp hr),
    Matrix.one_mul,Matrix.mul_smul] at h
  exact h

theorem gram_commutes {C R : Mat n n} (hr : Rᴴ * R = 1) {q : ℂ}
    (hq : phase q) (twist : Rᴴ * C * R = q • C) :
    Cᴴ * C * R = R * (Cᴴ * C) := by
  have keep : Rᴴ * (Cᴴ*C) * R = (1:ℂ) • (Cᴴ * C) := by
    calc
      _ = (C*R)ᴴ * (C*R) := by simp only [conjTranspose_mul,Matrix.mul_assoc]
      _ = _ := by
        rw [untwist hr twist,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,smul_smul,
          show star q*q=1 from hq,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Rᴴ,hr,
          Matrix.one_mul]
  simpa only [one_smul] using untwist hr keep

theorem invertible {C : Mat n n} {h : ℂ} (hg : Cᴴ * C = h • (1:Mat n n))
    (nz : C ≠ 0) : ∃ D : Mat n n, D*C=1 ∧ C*D=1 := by
  have hn : h ≠ 0 := by
    intro e
    rw [e,zero_smul] at hg
    exact nz (Matrix.conjTranspose_mul_self_eq_zero.mp hg)
  have left : (h⁻¹ • Cᴴ) * C = 1 := by
    rw [Matrix.smul_mul,hg,inv_smul_smul₀ hn]
  exact ⟨_,left,mul_eq_one_comm.mp left⟩

theorem trace_fix {C D R : Mat n n} (dc : D*C = 1) (cd : C*D = 1)
    (hr : Rᴴ * R = 1) (tr : R.trace ≠ 0) {q : ℂ} (twist : Rᴴ * C * R = q • C) :
    q = 1 := by
  have eq : R.trace = q*R.trace := by
    calc
      _ = (C*R*D).trace := by rw [trace_mul_cycle,dc,Matrix.one_mul]
      _ = _ := by
        rw [untwist hr twist,Matrix.smul_mul,Matrix.mul_assoc,cd,Matrix.mul_one,trace_smul]
        rfl
  exact mul_right_cancel₀ tr (eq.symm.trans (one_mul _).symm)


section Family
variable {S : Type*} {R : S → Mat n n} {W : S → Mat d d}
    {T U : Mat d n} {c b : S → ℂ}

def scalar_only (R : S → Mat n n) : Prop :=
  ∀ M : Mat n n, (∀ s, M * R s = R s * M) → ∃ h : ℂ, M = h • (1:Mat n n)

theorem common_gram (hr : ∀ s, (R s)ᴴ * R s = 1)
    (rigid : scalar_only R) {C : Mat n n} {q : S → ℂ}
    (hq : ∀ s, phase (q s)) (rel : ∀ s, (R s)ᴴ * C * R s = q s • C) :
    ∃ h : ℂ, Cᴴ * C = h • (1:Mat n n) :=
  rigid _ (fun s => gram_commutes (hr s) (hq s) (rel s))

theorem scalar_overlap (hr : ∀ s, (R s)ᴴ * R s = 1)
    (rigid : scalar_only R) (tr : ∀ s, (R s).trace ≠ 0)
    {C : Mat n n} {q : S → ℂ} (nz : C ≠ 0)
    (hq : ∀ s, phase (q s)) (rel : ∀ s, (R s)ᴴ * C * R s = q s • C) :
    (∀ s, q s = 1) ∧ ∃ z : ℂ, C = z • (1:Mat n n) := by
  obtain ⟨_,gram⟩ := common_gram hr rigid hq rel
  obtain ⟨_,dc,cd⟩ := invertible gram nz
  have fixed (s : S) : q s = 1 := trace_fix dc cd (hr s) (tr s) (rel s)
  exact ⟨fixed,rigid _ (fun s => by
    simpa only [fixed,one_smul] using untwist (hr s) (rel s))⟩

/-- The trace hypothesis is needed here for scalar uniqueness. Without it
    the common Gram still forces the subspaces to agree below 2n. -/
theorem one_ray (thin : d < n * 2) (ht : Tᴴ * T = 1) (hu : Uᴴ * U = 1)
    (hr : ∀ s, (R s)ᴴ * R s = 1) (hw : ∀ s, (W s)ᴴ * W s = 1)
    (rigid : scalar_only R) (tr : ∀ s, (R s).trace ≠ 0)
    (hc : ∀ s, phase (c s)) (hb : ∀ s, phase (b s))
    (left : ∀ s, W s * T = c s • (T * R s)) (right : ∀ s, W s * U = b s • (U * R s)) :
    c = b ∧ ∃ z : ℂ, ‖z‖ = 1 ∧ U = z • T := by
  have rel (s : S) := intertwine (hw s) (hc s) (hb s) (left s) (right s)
  have hq (s : S) := relative (hc s) (hb s)
  obtain ⟨fixed,z,scalar⟩ := scalar_overlap hr rigid tr (overlap thin ht hu)
      (q:=fun s => c s * conj (b s)) hq rel
  constructor
  · funext s
    calc
      _ = c s * (conj (b s)*b s) := by rw [show conj (b s)*b s=1 from hb s,mul_one]
      _ = b s := by rw [← mul_assoc,fixed s,one_mul]
  · have gram : (Tᴴ*U)ᴴ*(Tᴴ*U) = (conj z*z) • (1:Mat n n) := by
      rw [scalar,conjTranspose_smul,conjTranspose_one,Matrix.smul_mul,
        Matrix.one_mul,smul_smul]
      rfl
    obtain ⟨unit,same⟩ := full_overlap thin ht hu gram
    refine ⟨z,(unit_iff z).mp unit,?_⟩
    rw [scalar,Matrix.mul_smul,Matrix.mul_one] at same
    exact same

end Family


section Four

/-- The three adjacent 45-degree rotations from the four-axis experiment. -/
def t : ℂ := ((1/√2 : ℝ):ℂ)
def rot : Fin 3 → Mat 4 4 := ![
  !![t,-t,0,0; t,t,0,0; 0,0,1,0; 0,0,0,1],
  !![1,0,0,0; 0,t,-t,0; 0,t,t,0; 0,0,0,1],
  !![1,0,0,0; 0,1,0,0; 0,0,t,-t; 0,0,t,t]]

def mark (s : Fin 3) (i : Fin 4) : Prop :=
  i.val = s.val ∨ i.val = s.val+1

def diagSum (s : Fin 3) (i : Fin 4) : ℂ := by
  classical exact if mark s i then t+t else 1+1

theorem half : t*t = 1/2 := by
  unfold t
  rw [← Complex.ofReal_mul,← sq,div_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  norm_num

theorem t_ne : t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -1 := by
  refine ⟨?_,?_,?_⟩ <;> intro e <;> have h := half <;> rw [e] at h <;> norm_num at h

theorem real_t : conj t = t := Complex.conj_ofReal _

set_option maxHeartbeats 3000000 in
theorem unitary_rot (s : Fin 3) : (rot s)ᴴ * rot s = 1 := by
  ext i j
  fin_cases s <;> fin_cases i <;> fin_cases j <;>
    norm_num [rot,Matrix.mul_apply,Fin.sum_univ_succ,Matrix.one_apply,real_t,half]

set_option maxHeartbeats 3000000 in
theorem symmetric_part (s : Fin 3) : rot s + (rot s)ᴴ = diagonal (diagSum s) := by
  ext i j
  fin_cases s <;> fin_cases i <;> fin_cases j <;>
    norm_num [rot,diagSum,mark,diagonal_apply,real_t]

theorem trace_rot (s : Fin 3) : (rot s).trace ≠ 0 := by
  have eq : (rot s).trace = 2*(t+1) := by
    fin_cases s <;> norm_num [rot,trace,Fin.sum_univ_succ] <;> ring
  rw [eq]
  exact mul_ne_zero (by norm_num) (fun h => t_ne.2.2 (eq_neg_of_add_eq_zero_left h))




theorem separates (i j : Fin 4) (h : i ≠ j) : ∃ s, diagSum s i ≠ diagSum s j := by
  have cuts : ∀ i j : Fin 4, i ≠ j → ∃ s : Fin 3,
      (i.val = s.val ∨ i.val = s.val+1) ≠ (j.val = s.val ∨ j.val = s.val+1) := by
    intro x y ne
    have h' : ∀ i j : Fin 4, i ≠ j → ∃ s : Fin 3,
        ¬ ((i.val = s.val ∨ i.val = s.val+1) ↔ (j.val = s.val ∨ j.val = s.val+1)) := by
      decide
    obtain ⟨s,q⟩ := h' x y ne
    exact ⟨s,fun eq => q (Iff.of_eq eq)⟩
  have diff : t+t ≠ (1+1:ℂ) := by
    rw [← two_mul,← two_mul]
    exact fun e => t_ne.2.1 (mul_left_cancel₀ (by norm_num : (2:ℂ) ≠ 0) e)
  obtain ⟨s,q⟩ := cuts i j h
  change mark s i ≠ mark s j at q
  refine ⟨s,?_⟩
  unfold diagSum
  split <;> split
  · exact False.elim (q (propext (by tauto)))
  · exact diff
  · exact diff.symm
  · exact False.elim (q (propext (by tauto)))

theorem rot_scalar : scalar_only rot := by
  intro M h
  have diag (s : Fin 3) : M * diagonal (diagSum s) = diagonal (diagSum s) * M := by
    have unit := unitary_rot s
    have adj : M * (rot s)ᴴ = (rot s)ᴴ * M := by
      calc
        _ = ((rot s)ᴴ * rot s) * M * (rot s)ᴴ := by rw [unit,Matrix.one_mul]
        _ = _ := by
          rw [Matrix.mul_assoc (rot s)ᴴ,← h s, Matrix.mul_assoc, Matrix.mul_assoc,
            mul_eq_one_comm.mp unit,Matrix.mul_one]
    rw [← symmetric_part,Matrix.mul_add,Matrix.add_mul,h,adj]
  have off (i j : Fin 4) (ne : i ≠ j) : M i j = 0 := by
    obtain ⟨s,z⟩ := separates i j ne
    have e := congrArg (fun A : Mat 4 4 => A i j) (diag s)
    simp only [Matrix.mul_diagonal,Matrix.diagonal_mul] at e
    rw [mul_comm (diagSum s i)] at e
    by_contra nz
    exact z (mul_left_cancel₀ nz e.symm)
  have form : M = diagonal (fun i => M i i) := by
    ext i j
    by_cases ne : i = j
    · subst j; rw [diagonal_apply_eq]
    · rw [off i j ne,diagonal_apply_ne _ ne]
  have swap (i j : Fin 4) (s : Fin 3) (nz : rot s i j ≠ 0) : M i i = M j j := by
    have eq := h s
    rw [form] at eq
    have e := congrArg (fun A : Mat 4 4 => A i j) eq
    simp only [Matrix.mul_diagonal,Matrix.diagonal_mul] at e
    rw [mul_comm (rot s i j)] at e
    exact mul_right_cancel₀ nz e
  have a : M 1 1 = M 0 0 := swap 1 0 0 t_ne.1
  have b : M 2 2 = M 0 0 := (swap 2 1 1 t_ne.1).trans a
  have c : M 3 3 = M 0 0 := (swap 3 2 2 t_ne.1).trans b
  refine ⟨M 0 0,?_⟩
  ext i j
  rw [Matrix.smul_apply,Matrix.one_apply]
  by_cases ne : i = j
  · subst j
    simp only [ite_true,smul_eq_mul,mul_one]
    fin_cases i
    · rfl
    · exact a
    · exact b
    · exact c
  · rw [off i j ne,ite_eq_right ne,smul_zero]

theorem four_axes {W : Fin 3 → Mat d d} {T U : Mat d 4} {c b : Fin 3 → ℂ}
    (thin : d < 8) (ht : Tᴴ * T = 1) (hu : Uᴴ * U = 1)
    (hw : ∀ s, (W s)ᴴ * W s = 1) (hc : ∀ s, phase (c s)) (hb : ∀ s, phase (b s))
    (left : ∀ s, W s * T = c s • (T * rot s)) (right : ∀ s, W s * U = b s • (U * rot s)) :
    c = b ∧ ∃ z : ℂ, ‖z‖ = 1 ∧ U = z • T :=
  one_ray thin ht hu unitary_rot hw rot_scalar trace_rot hc hb left right

end Four

end
end Share352
#print axioms Share352.room
#print axioms Share352.overlap
#print axioms Share352.full_overlap
#print axioms Share352.unit_iff
#print axioms Share352.relative
#print axioms Share352.intertwine
#print axioms Share352.untwist
#print axioms Share352.gram_commutes
#print axioms Share352.invertible
#print axioms Share352.trace_fix
#print axioms Share352.common_gram
#print axioms Share352.scalar_overlap
#print axioms Share352.one_ray
#print axioms Share352.half
#print axioms Share352.t_ne
#print axioms Share352.real_t
#print axioms Share352.unitary_rot
#print axioms Share352.symmetric_part
#print axioms Share352.trace_rot
#print axioms Share352.separates
#print axioms Share352.rot_scalar
#print axioms Share352.four_axes
