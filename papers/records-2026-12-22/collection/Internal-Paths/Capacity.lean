import Realize

noncomputable section
open Matrix ComplexOrder Finset

namespace HistorySpace

variable {U Z : Type*} [Fintype U] [DecidableEq U] [Fintype Z]
    (F : ℕ → Matrix Z U ℂ) (K : ℕ → Matrix U U ℂ)

def past (t : ℕ) := (range (t+1)).sup (fun i => LinearMap.range (F i).mulVecLin)
def extra (t : ℕ) := F (t+1) - F t * (K t)ᴴ

omit [DecidableEq U] [Fintype Z] in
theorem range_sum (t : ℕ) :
    past F (t+1) = LinearMap.range (extra F K t).mulVecLin ⊔ past F t := by
  have prior : LinearMap.range (F t).mulVecLin ≤ past F t :=
    Finset.le_sup (f := fun i => LinearMap.range (F i).mulVecLin)
      (mem_range.mpr (Nat.lt_succ_self t))
  have in_old (x : U → ℂ) : (F t * (K t)ᴴ) *ᵥ x ∈ past F t := by
    rw [← mulVec_mulVec]
    exact prior ⟨_,rfl⟩
  rw [show past F (t+1) = LinearMap.range (F (t+1)).mulVecLin ⊔ past F t by
    unfold past
    rw [range_add_one, Finset.sup_insert]]
  apply le_antisymm
  · refine sup_le ?_ le_sup_right
    rintro _ ⟨x,rfl⟩
    rw [Submodule.mem_sup]
    exact ⟨_,⟨x,rfl⟩,_,in_old x,by
      rw [mulVecLin_apply,extra,Matrix.sub_mulVec,sub_add_cancel,mulVecLin_apply]⟩
  · refine sup_le ?_ le_sup_right
    rintro _ ⟨x,rfl⟩
    rw [Submodule.mem_sup]
    exact ⟨_,⟨x,rfl⟩,_,(past F t).neg_mem (in_old x),by
      rw [mulVecLin_apply,mulVecLin_apply,extra,Matrix.sub_mulVec,sub_eq_add_neg]⟩

theorem increment (t : ℕ) (h : ∀ i ≤ t, (F i)ᴴ * F (t+1) = (F i)ᴴ * F t * (K t)ᴴ)
    (iso : ∀ i ≤ t+1, (F i)ᴴ * F i = 1) :
    Module.finrank ℂ (past F (t+1)) =
    (1 - K t * (K t)ᴴ).rank + Module.finrank ℂ (past F t) := by
  have orth (i : ℕ) (hi : i ≤ t) : (F i)ᴴ * extra F K t = 0 := by
    rw [extra,Matrix.mul_sub,← Matrix.mul_assoc,h i hi,sub_self]
  have orth' (i : ℕ) (hi : i ≤ t) : (extra F K t)ᴴ * F i = 0 := by
    simpa only [conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_zero] using
      congrArg Matrix.conjTranspose (orth i hi)
  have e : (extra F K t)ᴴ * extra F K t = 1 - K t * (K t)ᴴ := by
    conv => lhs; lhs; unfold extra
    rw [conjTranspose_sub,Matrix.sub_mul,conjTranspose_mul,Matrix.mul_assoc,
      orth t le_rfl,Matrix.mul_zero,sub_zero,extra,Matrix.mul_sub,
      iso _ le_rfl,← Matrix.mul_assoc]
    have z := h t le_rfl
    rw [iso t (Nat.le_succ t),Matrix.one_mul] at z
    have w := congrArg Matrix.conjTranspose z
    rw [conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_conjTranspose] at w
    rw [w]
  have ker : past F t ≤ LinearMap.ker (extra F K t)ᴴ.mulVecLin := by
    refine Finset.sup_le fun i hi => LinearMap.range_le_ker_iff.mpr ?_
    rw [← mulVecLin_mul,orth' i (Nat.le_of_lt_succ (mem_range.mp hi)),mulVecLin_zero]
  have dis : Disjoint (LinearMap.range (extra F K t).mulVecLin) (past F t) := by
    refine Submodule.disjoint_def.mpr ?_
    rintro _ ⟨x,rfl⟩ hx
    have k := ker hx
    rw [LinearMap.mem_ker,mulVecLin_apply,mulVecLin_apply,mulVec_mulVec,
        conjTranspose_mul_self_mulVec_eq_zero] at k
    exact k
  have b := Submodule.finrank_sup_add_finrank_inf_eq
    (LinearMap.range (extra F K t).mulVecLin) (past F t)
  rw [dis.eq_bot,finrank_range_mulVecLin,← rank_conjTranspose_mul_self,e] at b
  rw [range_sum F K t]
  simpa only [finrank_bot,add_zero] using b

/-- The exact dimension spanned when *every* consecutive subword must
have the right amplitude. The factorization is the adjacent recursion for
the matrix of all segment products. -/
theorem dimension (L : ℕ) (iso : ∀ i ≤ L, (F i)ᴴ * F i = 1)
    (segments : ∀ t < L, ∀ i ≤ t, (F i)ᴴ * F (t+1) = (F i)ᴴ * F t * (K t)ᴴ) :
    Module.finrank ℂ (past F L) =
      Fintype.card U + ∑ j ∈ range L, (1 - K j * (K j)ᴴ).rank := by
  induction L with
  | zero =>
    have z : past F 0 = (F 0).mulVecLin.range := by simp [past]
    rw [z,finrank_range_mulVecLin,range_zero,sum_empty,add_zero]
    rw [← rank_conjTranspose_mul_self,iso 0 le_rfl,rank_one]
  | succ L ih =>
    rw [increment F K L (segments L (by omega)) iso,ih (fun i hi => iso i (by omega))
      (fun i hi => segments i (by omega)),sum_range_succ]
    omega

theorem capacity (L : ℕ) (iso : ∀ i ≤ L, (F i)ᴴ * F i = 1)
    (segments : ∀ t < L, ∀ i ≤ t, (F i)ᴴ * F (t+1) = (F i)ᴴ * F t * (K t)ᴴ) :
    Fintype.card U + ∑ j ∈ range L, (1 - K j * (K j)ᴴ).rank ≤ Fintype.card Z := by
  rw [← dimension F K L iso segments,← Module.finrank_pi ℂ]
  exact Submodule.finrank_le _

/-- Even a different design for each horizon cannot bound the workspace
and faithfully retain all segments of repetitions of a lossy amplitude. -/
theorem unbounded_or_unitary (A : Matrix U U ℂ) (B : ℕ)
    (supply : ∀ L : ℕ, ∃ F : ℕ → Matrix (Fin B) U ℂ,
      (∀ i ≤ L, (F i)ᴴ * F i = 1) ∧
      (∀ t < L, ∀ i ≤ t, (F i)ᴴ * F (t+1) = (F i)ᴴ * F t * Aᴴ)) :
    A * Aᴴ = 1 ∧ Aᴴ * A = 1 := by
  obtain ⟨f,b,e⟩ := supply (B+1)
  have k := capacity f (fun _ => A) (B+1) b e
  simp only [sum_const,card_range,smul_eq_mul,Fintype.card_fin] at k
  have z : (1 - A * Aᴴ).rank = 0 := by
    by_contra! nz
    have u := Nat.mul_le_mul_left (B+1) (show 1 ≤ (1 - A * Aᴴ).rank by omega)
    omega
  rw [← finrank_range_mulVecLin,Submodule.finrank_eq_zero,LinearMap.range_eq_bot] at z
  have w := Matrix.mulVecLin_injective (z.trans Matrix.mulVecLin_zero.symm)
  have h := (sub_eq_zero.mp w).symm
  exact ⟨h, mul_eq_one_comm.mp h⟩

open InsideKernel.Reconstruction ObserverClosure ThermalPath
variable {M I O : Type*} [Monoid M] [StarMul M] {n : ℕ} {Q : QuantumWeb M n}

def fits (A : Matrix (Fin n) (Fin n) ℂ) (B : ℕ) : Prop :=
  ∀ L : ℕ, ∃ F : ℕ → Matrix (Fin B) (Fin n) ℂ,
    (∀ i ≤ L, (F i)ᴴ * F i = 1) ∧
    (∀ t < L, ∀ i ≤ t, (F i)ᴴ * F (t+1) = (F i)ᴴ * F t * Aᴴ)

theorem fits_unitary (A : Matrix (Fin n) (Fin n) ℂ) (h : Aᴴ * A = 1) :
    fits A n := by
  intro L
  refine ⟨fun i => Aᴴ ^ i,?_,?_⟩
  · intro i hi
    clear hi
    dsimp only
    induction i with
    | zero => simp
    | succ i ih =>
      rw [pow_succ,conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (Aᴴ ^ i)ᴴ,
        ih,Matrix.one_mul,conjTranspose_conjTranspose,mul_eq_one_comm.mp h]
  · intro t _ i _
    dsimp only
    rw [pow_succ,Matrix.mul_assoc]

variable [Fintype O]

/-- Count every supplied outcome, even impossible ones. With faithful,
reusable segment amplitudes the only indefinitely bounded complete menu
has one outcome per action. -/
theorem finite_iff_single (hn : 0 < n) (a : I × O → M) (i : I)
    (ok : complete Q a) :
    (∃ B, ∀ y : O, fits (Q.act (a (i,y))) B) ↔ Fintype.card O = 1 := by
  constructor
  · rintro ⟨B,h⟩
    have eq (y : O) := (unbounded_or_unitary _ B (h y)).2
    have e := ok i
    simp only [eq,Finset.sum_const,Finset.card_univ] at e
    have k := congrArg (fun A : Matrix (Fin n) (Fin n) ℂ => A ⟨0,hn⟩ ⟨0,hn⟩) e
    simp only [Matrix.smul_apply,Matrix.one_apply_eq,nsmul_eq_mul,mul_one] at k
    exact_mod_cast k
  · intro card
    obtain ⟨y,hy⟩ := Fintype.card_eq_one_iff.mp card
    refine ⟨n,fun z => fits_unitary _ ?_⟩
    have u : (Finset.univ : Finset O) = {z} := by
      ext j
      simp [(hy j).trans (hy z).symm]
    simpa only [u,Finset.sum_singleton] using ok i

open InternalReader Realization
variable {X Y : Type*} [Fintype X] [DecidableEq X] [Fintype Y] [DecidableEq Y]
    {W V : M → ℂ}

def bounded_replay (Q : QuantumWeb M n) (a : I × O → M) (i : I) : Prop :=
  ∃ B, ∀ y : O, fits (Q.act (a (i,y))) B

/-- The reconstruction and the obstruction in one theorem. The finite
test does not require unlimited exact replay. -/
theorem bounded_observer_with_reader (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) (a : I × O → M)
    (gen : ∀ g, ∃ w, trip a w = g) (D : Reader X) (F : Reader Y) :
    ∃ (n m : ℕ) (Q : QuantumWeb M n) (P : QuantumWeb M m),
      W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      (∀ g, (Q.act g).trace = W g) ∧ (∀ g, (P.act g).trace = V g) ∧
      ((∃ R S, reports D Q R (requested a (n^2 + m^2)) ∧
        reports F P S (requested a (n^2 + m^2)) ∧
        0 < R 1 1 ∧ 0 < S 1 1 ∧ agrees a (n^2 + m^2) R S) ↔
       (Book (record W a) ∧ Book (record V a) ∧ record W a = record V a ∧
        stable W V n m ∧ complete Q a ∧ complete P a ∧
        ∀ i, (bounded_replay Q a i ↔ Fintype.card O = 1) ∧
             (bounded_replay P a i ↔ Fintype.card O = 1))) := by
  obtain ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,t⟩ := observer hw hv w0 v0 a gen D F
  refine ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,?_⟩
  rw [t]
  constructor
  · rintro ⟨bw,bv,r,s⟩
    have c := all_states Q hQ w0 a gen bw
    have f := all_states P hP v0 a gen bv
    exact ⟨bw,bv,r,s,c,f,fun i => ⟨finite_iff_single hn a i c,finite_iff_single hm a i f⟩⟩
  · rintro ⟨bw,bv,r,s,_⟩
    exact ⟨bw,bv,r,s⟩

end HistorySpace

#print axioms HistorySpace.range_sum
#print axioms HistorySpace.increment
#print axioms HistorySpace.dimension
#print axioms HistorySpace.capacity
#print axioms HistorySpace.unbounded_or_unitary
#print axioms HistorySpace.fits_unitary
#print axioms HistorySpace.finite_iff_single
#print axioms HistorySpace.bounded_observer_with_reader
