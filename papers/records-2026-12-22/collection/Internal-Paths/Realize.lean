import Sectors

noncomputable section
open Matrix Kronecker ComplexOrder MatrixOrder
open InsideKernel.Reconstruction ObserverClosure InternalReader ThermalPath

namespace Realization

variable {M I O : Type*} [Monoid M] [StarMul M] {n : ℕ} {W V : M → ℂ}
    {Q : QuantumWeb M n} {a : I × O → M}

section Valid
variable [Fintype O]

theorem branch (h : complete Q a) (z : I × O) :
    (1 - (Q.act (a z))ᴴ * Q.act (a z)).PosSemidef := by
  classical
  obtain ⟨i,y⟩ := z
  have e := Finset.sum_erase_add _ (fun w => (Q.act (a (i,w)))ᴴ * Q.act (a (i,w)))
    (Finset.mem_univ y)
  rw [h i] at e
  rw [← eq_sub_iff_add_eq.mpr e]
  exact Matrix.posSemidef_sum _ fun _ _ => Matrix.posSemidef_conjTranspose_mul_self _

theorem word (h : complete Q a) (w : List (I × O)) :
    (1 - (Q.act (trip a w))ᴴ * Q.act (trip a w)).PosSemidef := by
  induction w with
  | nil => simpa [trip] using (Matrix.PosSemidef.zero : (0 : Mat n).PosSemidef)
  | cons z w ih =>
    have t := ih.add ((branch h z).conjTranspose_mul_mul_same (Q.act (trip a w)))
    rw [show trip a (z :: w) = a z * trip a w from rfl,
      map_mul, Matrix.conjTranspose_mul]
    convert t using 1
    simp only [mul_sub,sub_mul,mul_one,Matrix.mul_assoc]
    abel

/-- An accessible adjoint gives the other contraction inequality. -/
theorem defect (h : complete Q a) (gen : ∀ g, ∃ w, trip a w = g) (g : M) :
    ∃ B : Mat n, Q.act g * (Q.act g)ᴴ + B * Bᴴ = 1 := by
  obtain ⟨w,e⟩ := gen (star g)
  have t := word h w
  rw [e,Q.echo,Matrix.conjTranspose_conjTranspose] at t
  obtain ⟨B,j⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp t.nonneg
  refine ⟨Bᴴ,?_⟩
  rw [Matrix.conjTranspose_conjTranspose,← Matrix.star_eq_conjTranspose B,← j,
    add_sub_cancel]

end Valid

abbrev DMat (n : ℕ) := Matrix (Data n) (Data n) ℂ
abbrev Rail (n : ℕ) := Data n ⊕ Data n
abbrev Space (n : ℕ) := Rail n ⊕ Rail n

def start (n : ℕ) : Matrix (Rail n) (Data n) ℂ := fromRows 1 0
def row (A B : DMat n) : Matrix (Data n) (Rail n) ℂ := fromCols A B

theorem row_iso (A B : DMat n) (h : A * Aᴴ + B * Bᴴ = 1) :
    row A B * (row A B)ᴴ = 1 := by
  rw [row,conjTranspose_fromCols_eq_fromRows_conjTranspose,fromCols_mul_fromRows,h]

theorem left_gate (A B : Mat n) (h : A * Aᴴ + B * Bᴴ = 1) :
    (A ⊗ₖ (1 : Mat n)) * (A ⊗ₖ (1 : Mat n))ᴴ +
    (B ⊗ₖ (1 : Mat n)) * (B ⊗ₖ (1 : Mat n))ᴴ = 1 := by
  simp only [conjTranspose_kronecker,conjTranspose_one,← mul_kronecker_mul,mul_one,
    ← add_kronecker,h,one_kronecker_one]

theorem right_gate (A B : Mat n) (h : A * Aᴴ + B * Bᴴ = 1) :
    ((1 : Mat n) ⊗ₖ A) * ((1 : Mat n) ⊗ₖ A)ᴴ +
    ((1 : Mat n) ⊗ₖ B) * ((1 : Mat n) ⊗ₖ B)ᴴ = 1 := by
  simp only [conjTranspose_kronecker,conjTranspose_one,← mul_kronecker_mul,mul_one,
    ← kronecker_add,h,one_kronecker_one]

def launch (n : ℕ) (r : ℝ) : Matrix (Space n) (Data n) ℂ :=
  (r : ℂ) • fromRows (start n) (start n)

theorem launch_iso (n : ℕ) {r : ℝ} (h : r * r = 1/2) :
    (launch n r)ᴴ * launch n r = 1 := by
  have t : (r : ℂ) * r + (r : ℂ) * r = 1 := by
    rw [← Complex.ofReal_mul, ← Complex.ofReal_add,show r*r+r*r = 1 by linarith,
      Complex.ofReal_one]
  rw [launch,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,smul_smul,
    Complex.star_def,Complex.conj_ofReal,conjTranspose_fromRows_eq_fromCols_conjTranspose,
    fromCols_mul_fromRows]
  simp only [start,conjTranspose_fromRows_eq_fromCols_conjTranspose,fromCols_mul_fromRows,
    conjTranspose_one,conjTranspose_zero,Matrix.zero_mul,add_zero,Matrix.one_mul,
    smul_add,← add_smul,t,one_smul]

variable [Fintype O]

theorem build_ports (h : complete Q a) (gen : ∀ g, ∃ w, trip a w = g) (x y : M) :
    Nonempty (Ports Q (Space n) x y) := by
  obtain ⟨B,b⟩ := defect h gen x
  obtain ⟨C,c⟩ := defect h gen y
  have s : Real.sqrt (1/2) * Real.sqrt (1/2) = 1/2 :=
    Real.mul_self_sqrt (by norm_num)
  refine ⟨⟨launch n (Real.sqrt (1/2)),fromCols (row (Q.act x ⊗ₖ (1 : Mat n)) (B ⊗ₖ (1 : Mat n))) 0,
    fromCols 0 (row ((1 : Mat n) ⊗ₖ Q.act y) ((1 : Mat n) ⊗ₖ C)),Real.sqrt (1/2),
    launch_iso n s,?_,?_,?_,s,?_,?_⟩⟩
  · rw [conjTranspose_fromCols_eq_fromRows_conjTranspose,fromCols_mul_fromRows,
      Matrix.zero_mul,add_zero]
    exact row_iso _ _ (left_gate _ _ b)
  · rw [conjTranspose_fromCols_eq_fromRows_conjTranspose,fromCols_mul_fromRows,
      Matrix.zero_mul,zero_add]
    exact row_iso _ _ (right_gate _ _ c)
  · rw [conjTranspose_fromCols_eq_fromRows_conjTranspose,fromCols_mul_fromRows,
      Matrix.zero_mul,conjTranspose_zero,Matrix.mul_zero,add_zero]
  all_goals
    simp only [launch,Matrix.mul_smul,fromCols_mul_fromRows,Matrix.zero_mul,
      add_zero,zero_add,row,start,Matrix.mul_one,Matrix.mul_zero]

variable {X Y : Type*} [Fintype X] [DecidableEq X] [Fintype Y] [DecidableEq Y]

theorem available (h : complete Q a) (gen : ∀ g, ∃ w, trip a w = g)
    (D : Reader X) (ask : M → M → Prop) :
    reports D Q (signal Q (gain D)) ask := by
  intro x y _
  obtain ⟨p⟩ := build_ports h gen x y
  refine ⟨Space n,inferInstance,inferInstance,p,?_⟩
  rw [live_block,signal]

/-- This test refers only to actually requested values of the two readers. -/
def agrees (a : I × O → M) (d : ℕ) (R S : M → M → ℝ) : Prop :=
  (∀ i, check (fun g => ratio R g 1) a i = 0) ∧ paired (ratio R) (ratio S) a d

/-- Both directions include the meter. In particular the right side implies
existence of the ports. There is no assumption of a supply of reports. -/
theorem observer (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) (a : I × O → M)
    (gen : ∀ g, ∃ w, trip a w = g) (D : Reader X) (F : Reader Y) :
    ∃ (n m : ℕ) (Q : QuantumWeb M n) (P : QuantumWeb M m),
      W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      (∀ g, (Q.act g).trace = W g) ∧ (∀ g, (P.act g).trace = V g) ∧
      ((∃ R S, reports D Q R (requested a (n^2 + m^2)) ∧
        reports F P S (requested a (n^2 + m^2)) ∧
        0 < R 1 1 ∧ 0 < S 1 1 ∧ agrees a (n^2 + m^2) R S) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        stable W V n m)) := by
  obtain ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,t⟩ := in_the_world hw hv w0 v0 a gen D F
  refine ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,?_⟩
  constructor
  · rintro ⟨R,S,h,j,_,_,pass⟩
    obtain ⟨bw,bv,r,s,_,_⟩ := (t R S h j).2.2.mp pass
    exact ⟨bw,bv,r,s⟩
  · rintro ⟨bw,bv,r,s⟩
    have c := all_states Q hQ w0 a gen bw
    have f := all_states P hP v0 a gen bv
    have h := available c gen D (requested a (n^2 + m^2))
    have j := available f gen F (requested a (n^2 + m^2))
    obtain ⟨pr,ps,e⟩ := t _ _ h j
    exact ⟨_,_,h,j,pr,ps,e.mpr ⟨bw,bv,r,s,c,f⟩⟩

end Realization

#print axioms Realization.branch
#print axioms Realization.word
#print axioms Realization.defect
#print axioms Realization.row_iso
#print axioms Realization.left_gate
#print axioms Realization.right_gate
#print axioms Realization.launch_iso
#print axioms Realization.build_ports
#print axioms Realization.available
#print axioms Realization.observer
