import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R352. Reorder the masses so that the occupied integer bins
    never fall behind and need at most M+1 different offset labels.
    The list may contain zero masses and repeated values. -/

namespace Pack352
noncomputable section

def valid (M : ℝ) (L : List ℝ) : Prop := ∀ x ∈ L, 0 ≤ x ∧ x ≤ M
def ordered (M e : ℝ) (L : List ℝ) : Prop :=
  ∀ i : ℕ, i ≤ L.length →
    (i:ℝ) ≤ e + (L.take i).sum ∧ e + (L.take i).sum < (i:ℝ) + M

theorem below (L : List ℝ) (h : ∀ x ∈ L, x ≤ 1) :
    L.sum ≤ (L.length:ℝ) := by
  induction L with
  | nil => simp
  | cons x l ih =>
    have a := h x List.mem_cons_self
    have b := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    rw [List.sum_cons,List.length_cons,Nat.cast_succ]
    linarith

theorem above (L : List ℝ) (h : ∀ x ∈ L, 1 ≤ x) :
    (L.length:ℝ) ≤ L.sum := by
  induction L with
  | nil => simp
  | cons x l ih =>
    have a := h x List.mem_cons_self
    have b := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    rw [List.sum_cons,List.length_cons,Nat.cast_succ]
    linarith

theorem choose_mass {M e : ℝ} {L : List ℝ} (ne : L ≠ []) (bounds : valid M L)
    (lo : 0 ≤ e) (hi : e < M) (mass : e + L.sum = (L.length:ℝ)) :
    ∃ x ∈ L, 0 ≤ e + x - 1 ∧ e + x - 1 < M := by
  by_cases small : e < 1
  · by_cases big : ∃ x ∈ L, 1 ≤ x
    · obtain ⟨x,m,h⟩ := big
      exact ⟨x,m,by linarith,by linarith [(bounds x m).2]⟩
    · push Not at big
      cases L with
      | nil => contradiction
      | cons x l =>
        have rest := below l (fun y hy => (big y (List.mem_cons_of_mem _ hy)).le)
        rw [List.sum_cons,List.length_cons,Nat.cast_succ] at mass
        exact ⟨x,List.mem_cons_self,by linarith,
          by linarith [big x List.mem_cons_self]⟩
  · have any : ∃ x ∈ L, x ≤ 1 := by
      by_contra! none
      have q := above L (fun y hy => (none y hy).le)
      linarith
    obtain ⟨x,m,h⟩ := any
    exact ⟨x,m,by linarith [(bounds x m).1],by linarith⟩

theorem arrange (n : ℕ) {M e : ℝ} {L : List ℝ} (len : L.length = n)
    (bounds : valid M L) (lo : 0 ≤ e) (hi : e < M) (mass : e + L.sum = (L.length:ℝ)) :
    ∃ P : List ℝ, L.Perm P ∧ ordered M e P := by
  classical
  induction n generalizing e L with
  | zero =>
    have nil := List.length_eq_zero_iff.mp len
    subst L
    exact ⟨[],List.Perm.refl _,by simpa [ordered] using And.intro lo hi⟩
  | succ n ih =>
    have ne : L ≠ [] := by intro z; simp [z] at len
    obtain ⟨x,m,u,v⟩ := choose_mass ne bounds lo hi mass
    let R := L.erase x
    have p : L.Perm (x::R) := List.perm_cons_erase m
    have l := p.length_eq
    rw [List.length_cons] at l
    have b : valid M R := fun y hy =>
      bounds y (p.mem_iff.mpr (List.mem_cons_of_mem _ hy))
    have r : e+x-1+R.sum = (R.length:ℝ) := by
      rw [p.sum_eq,List.sum_cons,l,Nat.cast_succ] at mass
      linarith
    obtain ⟨P,q,ord⟩ := ih (show R.length = n by omega) b u v r
    refine ⟨x::P,p.trans (q.cons x),?_⟩
    intro i il
    cases i with
    | zero => simpa using And.intro lo hi
    | succ i =>
      rw [List.length_cons] at il
      obtain ⟨a,b'⟩ := ord i (Nat.le_of_succ_le_succ il)
      rw [List.take_succ_cons,List.sum_cons,Nat.cast_succ]
      constructor <;> linarith

theorem pack {M : ℝ} (hm : 1 ≤ M) {L : List ℝ} (bounds : valid M L)
    (mass : L.sum = (L.length:ℝ)) :
    ∃ P : List ℝ, L.Perm P ∧ ∀ i ≤ P.length,
      (i:ℝ) ≤ (P.take i).sum ∧ (P.take i).sum < (i:ℝ) + M := by
  simpa only [ordered,zero_add] using
    arrange L.length rfl bounds (e:=0) le_rfl (by linarith) (by rw [zero_add,mass])

/-- Length of the common part of [a,b] and [c,d]. -/
def overlap (a b c d : ℝ) := max 0 (min b d - max a c)

/-- With one-based row and bin numbering, a positive intersection
    implies i ≤ j ≤ i+M. -/
theorem offset {a b : ℝ} {i j M : ℕ}
    (lo : (i:ℝ)-1 ≤ a) (hi : b < (i:ℝ)+M)
    (hit : 0 < overlap a b ((j:ℝ)-1) (j:ℝ)) :
    i ≤ j ∧ j ≤ i + M := by
  have q : max a ((j:ℝ)-1) < min b (j:ℝ) := by
    rw [overlap,lt_max_iff] at hit
    exact sub_pos.mp (hit.resolve_left (lt_irrefl 0))
  have u := lt_of_le_of_lt (le_max_left _ _) (lt_of_lt_of_le q (min_le_right _ _))
  have v := lt_of_le_of_lt (le_max_right _ _) (lt_of_lt_of_le q (min_le_left _ _))
  have first : i < j+1 := by exact_mod_cast (show (i:ℝ) < j+1 by linarith)
  have last : j < i+M+1 := by exact_mod_cast (show (j:ℝ) < (i:ℝ)+M+1 by linarith)
  omega

theorem rectangle {a b c d : ℝ} (ab : a ≤ b) (cd : c ≤ d) :
    overlap a b c d = (min b d - min b c) - (min a d - min a c) := by
  unfold overlap
  simp only [max_def,min_def]
  split_ifs <;> linarith

theorem row {a b : ℝ} {D : ℕ} (lo : 0 ≤ a) (ab : a ≤ b) (hi : b ≤ (D:ℝ)) :
    ∑ j ∈ Finset.range D, overlap a b j ((j:ℝ)+1) = b-a := by
  have cells (j : ℕ) : overlap a b j ((j:ℝ)+1) =
      (min b ((j+1:ℕ):ℝ) - min b j) - (min a ((j+1:ℕ):ℝ) - min a j) := by
    rw [Nat.cast_succ,rectangle ab (by linarith)]
  simp only [cells,Finset.sum_sub_distrib]
  have sum (x : ℝ) :
      (∑ j ∈ Finset.range D, min x ((j+1:ℕ):ℝ)) - (∑ j ∈ Finset.range D, min x j) =
      min x (D:ℝ) - min x 0 := by
    simpa only [Finset.sum_sub_distrib,Nat.cast_zero] using
      Finset.sum_range_sub (fun j : ℕ => min x (j:ℝ)) D
  rw [sum,sum,min_eq_left hi,min_eq_left (ab.trans hi),min_eq_right lo,
    min_eq_right (lo.trans ab),sub_zero,sub_zero]

theorem column (P : ℕ → ℝ) (D : ℕ) (start : P 0 = 0) (finish : P D = (D:ℝ))
    (inc : ∀ i < D, P i ≤ P (i+1)) (j : ℕ) (hj : j < D) :
    ∑ i ∈ Finset.range D, overlap (P i) (P (i+1)) j ((j:ℝ)+1) = 1 := by
  let f := fun i => min (P i) ((j:ℝ)+1) - min (P i) (j:ℝ)
  calc
    _ = ∑ i ∈ Finset.range D, (f (i+1) - f i) :=
      Finset.sum_congr rfl fun i h =>
        rectangle (inc i (Finset.mem_range.mp h)) (by linarith)
    _ = f D - f 0 := Finset.sum_range_sub f D
    _ = _ := by
      have j1 : (j:ℝ)+1 ≤ D := by exact_mod_cast hj
      have j0 : (j:ℝ) ≤ D := by exact_mod_cast hj.le
      unfold f
      rw [start,finish,min_eq_right j1,min_eq_right j0,
        min_eq_left (by positivity : (0:ℝ) ≤ j+1),min_eq_left (Nat.cast_nonneg j)]
      ring

/-- Distinct occupied columns at one row cannot reuse a label. Distinct
    rows at one column cannot reuse a label either. -/
theorem unique_label {i j p q M : ℕ} (x : i ≤ j ∧ j ≤ i+M)
    (y : p ≤ q ∧ q ≤ p+M) (same : j-i = q-p) :
    j-i ≤ M ∧ (i = p ↔ j = q) := by omega


section Columns
open Matrix
variable {D M : ℕ} (A : Fin D → Fin D → ℝ)

/-- A blank register of M+1 levels. Positions and labels are zero-based. -/
def ψ (M : ℕ) : Matrix (Fin D × Fin (M+1)) (Fin D) ℂ :=
  Matrix.of fun il j => if il.1.val + il.2.val = j.val then (√(A il.1 j) : ℂ) else 0

def strip (M : ℕ) : Prop :=
  ∀ i j, 0 < A i j → i.val ≤ j.val ∧ j.val ≤ i.val+M

theorem label_sum (nn : ∀ i j, 0 ≤ A i j) (band : strip A M) (i j : Fin D) :
    ∑ l : Fin (M+1), star (ψ A M (i,l) j) * ψ A M (i,l) j = (A i j : ℂ) := by
  by_cases z : A i j = 0
  · simp [ψ,z]
  obtain ⟨lo,hi⟩ := band i j (lt_of_le_of_ne (nn i j) (Ne.symm z))
  let r : Fin (M+1) := ⟨j.val-i.val,by omega⟩
  have h : i.val + r.val = j.val := by unfold r; simp; omega
  rw [Finset.sum_eq_single r]
  · simp only [ψ,of_apply,h,ite_true,Complex.star_def,Complex.conj_ofReal,
      ← sq,← Complex.ofReal_pow,Real.sq_sqrt (nn i j)]
  · intro l _ ne
    have neq : i.val + l.val ≠ j.val := by omega
    simp [ψ,neq]
  · simp

theorem isometry (nn : ∀ i j, 0 ≤ A i j) (band : strip A M)
    (unit : ∀ j, ∑ i, A i j = 1) : (ψ A M)ᴴ * ψ A M = 1 := by
  ext j k
  rw [Matrix.mul_apply,Matrix.one_apply]
  by_cases eq : j = k
  · subst k
    rw [ite_eq_left rfl,Fintype.sum_prod_type]
    simp only [conjTranspose_apply,label_sum A nn band,← Complex.ofReal_sum,unit,
      Complex.ofReal_one]
  · rw [ite_eq_right eq]
    apply Finset.sum_eq_zero
    rintro ⟨i,l⟩ _
    by_cases hit : i.val + l.val = j.val
    · have miss : i.val + l.val ≠ k.val := by omega
      simp [ψ,miss]
    · simp [ψ,hit]

/-- Unnormalized partial trace over the blank register. Dividing the joint
    projection by D divides this diagonal by D too. -/
theorem reduced (nn : ∀ i j, 0 ≤ A i j) (band : strip A M) (i k : Fin D) :
    (∑ l : Fin (M+1), (ψ A M * (ψ A M)ᴴ) (i,l) (k,l)) =
      if i = k then ((∑ j, A i j : ℝ):ℂ) else 0 := by
  simp only [Matrix.mul_apply,conjTranspose_apply]
  rw [Finset.sum_comm]
  by_cases eq : i = k
  · subst k
    rw [ite_eq_left rfl,Complex.ofReal_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    simpa only [mul_comm] using label_sum A nn band i j
  · rw [ite_eq_right eq]
    refine Finset.sum_eq_zero fun j _ => Finset.sum_eq_zero fun l _ => ?_
    by_cases hit : i.val + l.val = j.val
    · have miss : k.val + l.val ≠ j.val := by omega
      simp [ψ,miss]
    · simp [ψ,hit]

end Columns


open Matrix

/-- Starting with the list of rescaled eigenvalues, construct the full set
    of orthonormal output columns and its reduced diagonal in the chosen
    permutation of system coordinates. Extending to a unitary is separate. -/
theorem construct {M : ℕ} (hm : 1 ≤ M) {L : List ℝ}
    (bounds : valid M L) (mass : L.sum = (L.length:ℝ)) :
    ∃ P : List ℝ, L.Perm P ∧
      ∃ V : Matrix (Fin P.length × Fin (M+1)) (Fin P.length) ℂ, Vᴴ * V = 1 ∧
        ∀ i k : Fin P.length, (∑ l : Fin (M+1), (V * Vᴴ) (i,l) (k,l)) =
          if i = k then (P[i.val] : ℂ) else 0 := by
  obtain ⟨P,perm,ord⟩ := pack (M:=(M:ℝ)) (by exact_mod_cast hm) bounds mass
  let S := fun i => (P.take i).sum
  have start : S 0 = 0 := by simp [S]
  have finish : S P.length = (P.length:ℝ) := by
    unfold S
    rw [List.take_length,← perm.sum_eq,mass,perm.length_eq]
  have step (i : ℕ) (h : i < P.length) : S i ≤ S (i+1) := by
    have non := (bounds P[i] (perm.mem_iff.mpr (List.getElem_mem h))).1
    unfold S
    rw [List.sum_take_succ P i h]
    linarith
  have mono : Monotone S := by
    refine monotone_nat_of_le_succ fun i => ?_
    by_cases h : i < P.length
    · exact step i h
    · unfold S
      rw [List.take_of_length_le (by omega : P.length ≤ i),
        List.take_of_length_le (by omega : P.length ≤ i+1)]
  let A : Fin P.length → Fin P.length → ℝ :=
    fun i j => overlap (S i) (S (i.val+1)) j ((j:ℝ)+1)
  have nn (i j : Fin P.length) : 0 ≤ A i j := le_max_left _ _
  have band : strip A M := by
    intro i j hit
    have lo := (ord i i.isLt.le).1
    have hi := (ord (i.val+1) i.isLt).2
    rw [Nat.cast_succ] at hi
    have q : i.val+1 ≤ j.val+1 ∧ j.val+1 ≤ i.val+1+M := by
      apply offset (a:=S i) (b:=S (i.val+1))
      · rw [Nat.cast_succ,add_sub_cancel_right];exact lo
      · rw [Nat.cast_succ];exact hi
      · rw [Nat.cast_succ,add_sub_cancel_right];exact hit
    omega
  have unit (j : Fin P.length) : ∑ i, A i j = 1 := by
    unfold A
    exact (Fin.sum_univ_eq_sum_range (fun i => overlap (S i) (S (i+1)) j ((j:ℝ)+1))
      P.length).trans (column S P.length start finish step j j.isLt)
  have total (i : Fin P.length) : ∑ j, A i j = P[i.val] := by
    have lo : 0 ≤ S i := start ▸ mono (Nat.zero_le i.val)
    have hi : S (i.val+1) ≤ (P.length:ℝ) := (mono i.isLt).trans_eq finish
    unfold A
    rw [Fin.sum_univ_eq_sum_range (fun j => overlap (S i) (S (i.val+1)) j ((j:ℝ)+1))
      P.length,row lo (step i i.isLt) hi]
    unfold S
    rw [List.sum_take_succ P i i.isLt,add_sub_cancel_left]
  refine ⟨P,perm,ψ A M,isometry A nn band unit,fun i k => ?_⟩
  rw [reduced A nn band,total]

end
end Pack352
#print axioms Pack352.below
#print axioms Pack352.above
#print axioms Pack352.choose_mass
#print axioms Pack352.arrange
#print axioms Pack352.pack
#print axioms Pack352.offset
#print axioms Pack352.rectangle
#print axioms Pack352.row
#print axioms Pack352.column
#print axioms Pack352.unique_label
#print axioms Pack352.label_sum
#print axioms Pack352.isometry
#print axioms Pack352.reduced
#print axioms Pack352.construct
