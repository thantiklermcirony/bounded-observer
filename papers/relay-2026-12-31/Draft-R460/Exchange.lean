import InsideKernel.Law
import InsideKernel.OneLoop

/-! R460 algebra from the conditioned port to the kernel. See Main.md for
the experiment, the derivation of Port and the fresh auxiliary limit. -/
open InsideKernel.Reconstruction
open scoped ComplexOrder
noncomputable section
namespace Exchange460

theorem exclusion (n : ℕ) (q p : ℝ) (hp : 0 < p)
    (remainder : 0 ≤ p - ∑ _ : Fin n, p*q) :
    n*q ≤ 1 := by
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at remainder
  apply le_of_mul_le_mul_left _ hp
  linarith

theorem ceiling (n : ℕ) (q p b : ℝ) (hp : 0 < p) (floor : b ≤ q)
    (remainder : 0 ≤ p - ∑ _ : Fin n, p*q) : n*b ≤ 1 :=
  le_trans (mul_le_mul_of_nonneg_left floor (Nat.cast_nonneg n)) (exclusion n q p hp remainder)

theorem attained (n : ℕ) (q p : ℝ) (hn : 0 < n) (hp : 0 < p)
    (full : p - ∑ _ : Fin n, p*q = 0) : q = 1 / n := by
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at full
  have hn' : (n:ℝ) ≠ 0 := by positivity
  apply (eq_div_iff hn').mpr
  apply mul_left_cancel₀ hp.ne'
  linarith

theorem sandwich {A : Type} [Ring A] (P S T V : A) (a : ℤ)
    (e : a*a = 1) (h : V*S*V=T) (l : P*V=a • P) (r : V*P=a • P) :
    P*T*P=P*S*P := by
  rw [← h, ← mul_assoc, ← mul_assoc, l, mul_assoc _ V P, r]
  rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc, smul_smul, e, one_smul]

theorem compress {A : Type} [AddCommMonoid A] {d : ℕ} (X P : A)
    (T : Fin d → A) (eq : ∀ i, T i=X) (zero : P = ∑ i, T i) :
    P = d • X := by
  rw [zero]
  simp [eq]

variable {M : Type*} [Monoid M] [StarMul M]

abbrev Table (M : Type*) := (k : ℕ) → Equiv.Perm (Fin k) → (Fin k → M) → ℂ

structure Port (d : ℕ) (w : M → ℂ) (p : Table M) : Prop where
  start : ∀ e a, p 0 e a = 1
  alone : ∀ {k : ℕ} (e : Equiv.Perm (Fin k)) (a : Fin (k+1) → M),
    p (k+1) (Equiv.Perm.decomposeFin.symm (0,e)) a =
      w (a 0) * p k e (Fin.tail a)
  link : ∀ {k : ℕ} (e : Equiv.Perm (Fin k)) (j : Fin k) (a : Fin (k+1) → M),
    (d:ℂ) * p (k+1) (Equiv.Perm.decomposeFin.symm ((e j).succ,e)) a =
      p k e (Function.update (Fin.tail a) j (Fin.tail a j * a 0))

def weight (d : ℕ) (w : M → ℂ) (x : M) : ℂ := d * w x

variable {d : ℕ} {w : M → ℂ} {p : Table M}

omit [StarMul M] in
theorem cycles (H : Port d w p) (k : ℕ) (e : Equiv.Perm (Fin k)) (a : Fin k → M) :
    side (weight d w) e a = (d:ℂ)^k * p k e a := by
  induction k with
  | zero => simp [side, H.start]
  | succ k ih =>
    obtain ⟨⟨j, σ⟩, rfl⟩ := Equiv.Perm.decomposeFin.symm.surjective e
    refine Fin.cases ?_ (fun t => ?_) j
    · rw [side_stay, H.alone, ih, pow_succ]
      unfold weight
      ring
    · obtain ⟨i,rfl⟩ := σ.surjective t
      rw [side_join, ih, pow_succ, mul_assoc, H.link]

def Positive (p : Table M) : Prop :=
  ∀ (k m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → M) (c : Fin m → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j *
      p k (σ j * (σ i)⁻¹) (fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t))

theorem recoverLaw (H : Port d w p) (pos : Positive p) : Law (weight d w) := by
  intro k m σ a c
  have b : 0 ≤ (d:ℂ)^k := pow_nonneg (Nat.cast_nonneg _) _
  have h := mul_nonneg b (pos k m σ a c)
  simp_rw [cycles H]
  simpa only [Finset.mul_sum, mul_left_comm ((d:ℂ)^k)] using h

theorem realize (H : Port d w p) (norm : w 1=1) (pos : Positive p) :
    ∃ Q : QuantumWeb M d, ∀ x, (Q.act x).trace = weight d w x := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum _).mp (recoverLaw H pos)
  have dim := h 1
  simp [weight, norm] at dim
  subst n
  exact ⟨Q,h⟩

theorem same (Q R : QuantumWeb M d)
    (hQ : ∀ x, (Q.act x).trace = weight d w x)
    (hR : ∀ x, (R.act x).trace = weight d w x) :
    ∃ U, U.conjTranspose * U = 1 ∧ U * U.conjTranspose = 1 ∧
      ∀ x, R.act x = U.conjTranspose * Q.act x * U := by
  apply Q.unique R _ hQ hR
  rw [show weight d w = fun x => (Q.act x).trace from (funext hQ).symm]
  exact Q.rules

open Matrix Polynomial

theorem evaluate (A : Matrix (Fin d) (Fin d) ℂ) (z : ℂ) :
    eval z (loopPoly A) = (1 + z • A).det := by
  unfold loopPoly
  change (evalRingHom z) _ = _
  rw [RingHom.map_det, map_add, map_one]
  congr 2
  ext i j
  simp [RingHom.mapMatrix_apply, smul_eq_mul]
  exact mul_comm _ _

theorem strictDet (A : Matrix (Fin d) (Fin d) ℂ)
    (h : ∀ k, 0 ≤ (loopPoly A).coeff k) (t : ℝ) (ht : 0 ≤ t) :
    (1 + (t:ℂ) • A).det ≠ 0 := by
  have hz : 0 ≤ (t:ℂ) := Complex.nonneg_iff.mpr (by simp [ht])
  have unit : (loopPoly A).coeff 0 = 1 := by
    rw [coeff_zero_eq_eval_zero, evaluate]
    simp
  rw [← evaluate, eval_eq_sum_range]
  have lb : (1:ℂ) ≤ ∑ i ∈ Finset.range ((loopPoly A).natDegree+1),
      (loopPoly A).coeff i * (t:ℂ)^i := by
    have g := Finset.single_le_sum (f:=fun i => (loopPoly A).coeff i * (t:ℂ)^i)
      (s:=Finset.range ((loopPoly A).natDegree+1))
      (fun i _ => mul_nonneg (h i) (pow_nonneg hz _)) (Finset.mem_range.mpr (Nat.zero_lt_succ _))
    simpa only [unit, pow_zero, mul_one] using g
  exact (lt_of_lt_of_le zero_lt_one lb).ne'

theorem noNegativeRoot (A : Matrix (Fin d) (Fin d) ℂ)
    (ha : A.IsHermitian) (h : ∀ k, 0 ≤ (loopPoly A).coeff k) :
    A.PosSemidef := by
  rw [ha.posSemidef_iff_eigenvalues_nonneg]
  intro i
  change 0 ≤ ha.eigenvalues i
  by_contra! neg
  let t := -(ha.eigenvalues i)⁻¹
  have ht : 0 ≤ t := by
    unfold t
    rw [← inv_neg]
    exact inv_nonneg.mpr (neg_pos.mpr neg).le
  have he : (1 + (t:ℂ) • A).mulVec (ha.eigenvectorBasis i).ofLp = 0 := by
    rw [Matrix.add_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec,
        ha.mulVec_eigenvectorBasis, Complex.coe_smul]
    have hte : t * ha.eigenvalues i = -1 := by
      unfold t
      rw [neg_mul, inv_mul_cancel₀ neg.ne]
    rw [smul_smul, hte, neg_smul, one_smul, add_neg_cancel]
  have z := Matrix.eq_zero_of_mulVec_eq_zero (strictDet A h t ht) he
  exact ha.eigenvectorBasis.orthonormal.ne_zero i (by simpa using z)

theorem density (A : Matrix (Fin d) (Fin d) ℂ)
    (ha : A.IsHermitian) (hs : ∀ k, 0 ≤ signedSum trace k (fun _ => A)) :
    A.PosSemidef := by
  apply noNegativeRoot A ha
  intro k
  have g := hs k
  rw [signedSum_eq_coeff] at g
  have hk : 0 < (k.factorial:ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos k)
  simp [Complex.nonneg_iff] at g ⊢
  exact ⟨nonneg_of_mul_nonneg_right g.1 hk, (g.2.resolve_left (Nat.factorial_ne_zero _)).symm⟩


/-- The raw table on ordinary words can be read by appending one source
mark to each input on the saturated ports. -/
def readSource (d : ℕ) (p : Table M) (r : M) : Table M :=
  fun k σ a => (d:ℂ)^k * p k σ (fun i => a i * r)

def signedInput (F : Table M) (k : ℕ) : ℂ :=
  ∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) * F k σ (fun _ => 1)

theorem carrier (H : Port d w p) (r : M) (Q : QuantumWeb M d)
    (hQ : ∀ x, (Q.act x).trace = weight d w x)
    (k : ℕ) (σ : Equiv.Perm (Fin k)) (a : Fin k → M) :
    readSource d p r k σ a = side trace σ (fun i => Q.act (a i) * Q.act r) := by
  unfold readSource
  rw [← cycles H, ← show (fun g => trace (Q.act g)) = weight d w from funext hQ,
    side_map]
  simp only [map_mul]

theorem rawSign (H : Port d w p) (r : M) (Q : QuantumWeb M d)
    (hQ : ∀ x, (Q.act x).trace = weight d w x) (k : ℕ) :
    signedInput (readSource d p r) k = signedSum trace k (fun _ => Q.act r) := by
  rw [signedInput, signedSum_side]
  simp only [carrier H r Q hQ, map_one, one_mul]

theorem sourceLaw (H : Port d w p) (norm : w 1=1) (pos : Positive p)
    (r : M) (sym : star r=r) (mass : weight d w r=1)
    (signs : ∀ k, 0 ≤ signedInput (readSource d p r) k) :
    ∃ Q : QuantumWeb M d, (Q.act r).PosSemidef ∧ (Q.act r).trace=1 ∧
      (∀ x, (Q.act x).trace=weight d w x) ∧
      ∀ k σ a, readSource d p r k σ a = side trace σ (fun i => Q.act (a i) * Q.act r) := by
  obtain ⟨Q,hQ⟩ := realize H norm pos
  refine ⟨Q, density _ ?_ ?_, (hQ r).trans mass, hQ, carrier H r Q hQ⟩
  · exact (Q.echo r).symm.trans (congrArg Q.act sym)
  · intro k
    rw [← rawSign H r Q hQ]
    exact signs k


/-- Raw top alternating count extracts the ordinary trace despite arbitrary
bias in the input matrices. -/
theorem reference (A : Fin d → Matrix (Fin d) (Fin d) ℂ)
    (h : joined trace d A ≠ 0) (X : Matrix (Fin d) (Fin d) ℂ) :
    (∑ i : Fin d, joined trace d (Function.update A i (A i * X))) /
      joined trace d A = trace X := by
  rw [joined_spread (fun a => joined_trace_zero a) X A]
  exact mul_div_cancel_right₀ _ h

theorem floorPurity (u : Fin d → ℝ) (norm : ∑ i, u i=1) :
    1 ≤ d * ∑ i, (u i)^2 := by
  have c := Finset.sum_mul_sq_le_sq_mul_sq (s := Finset.univ)
      (f := fun _ : Fin d => (1 : ℝ)) (g := u)
  simpa [norm] using c

theorem quiet (n : ℕ) (q p ε : ℝ) (hp : 0 < p)
    (lo : 0 ≤ p - ∑ _ : Fin n, p*q)
    (hi : p - ∑ _ : Fin n, p*q ≤ ε*p) :
    1-ε ≤ n*q ∧ n*q ≤ 1 := by
  refine ⟨?_, exclusion n q p hp lo⟩
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hi
  apply le_of_mul_le_mul_left _ hp
  linarith

/-- Moment access for one output coordinate of an affine pointer.
B denotes the linear part, t the content. -/
def entryPoly (A B : Matrix (Fin d) (Fin d) ℂ) (i j : Fin d) : ℂ[X] :=
  C (A i j) + C (B i j) * X

def moment (A B : Matrix (Fin d) (Fin d) ℂ) (k : ℕ) (i j : Fin d) : ℂ[X] :=
  ((Matrix.of (entryPoly A B)) ^ k) i j

theorem momentDegree (A B : Matrix (Fin d) (Fin d) ℂ) (k : ℕ) (i j : Fin d) :
    (moment A B k i j).natDegree ≤ k := by
  induction k generalizing j with
  | zero =>
    unfold moment
    simp only [pow_zero, Matrix.one_apply]
    split <;> simp
  | succ k ih =>
    unfold moment
    rw [pow_succ, Matrix.mul_apply]
    apply natDegree_sum_le_of_forall_le
    intro m _
    apply natDegree_mul_le.trans
    apply Nat.add_le_add (ih m)
    simp only [Matrix.of_apply, entryPoly]
    apply (natDegree_add_le _ _).trans
    exact max_le (by simp) ((natDegree_C_mul_le _ _).trans (by simp))

theorem momentEval (A B : Matrix (Fin d) (Fin d) ℂ) (k : ℕ) (i j : Fin d) (z : ℂ) :
    (moment A B k i j).eval z = ((A + z • B)^k) i j := by
  induction k generalizing j with
  | zero => simp [moment, Matrix.one_apply, apply_ite (eval z)]
  | succ k ih =>
    unfold moment at *
    rw [pow_succ, Matrix.mul_apply, eval_finsetSum, pow_succ, Matrix.mul_apply]
    apply Finset.sum_congr rfl
    intro m _
    rw [eval_mul, ih]
    simp only [Matrix.of_apply, entryPoly, eval_add, eval_C, eval_mul, eval_X,
      Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    rw [mul_comm (B m j)]

theorem enoughZeros (A B : Matrix (Fin d) (Fin d) ℂ) (i j : Fin d)
    (s : Finset ℂ) (dark : ∀ z ∈ s, ∀ k < d, ((A + z • B)^k) i j = 0)
    (capacity : d ≤ s.card) (z : ℂ) (k : ℕ) (hk : k < d) :
    ((A + z • B)^k) i j = 0 := by
  have h := eq_zero_of_natDegree_lt_card_of_eval_eq_zero' (moment A B k i j) s
    (fun t ht => by rw [momentEval, dark t ht k hk])
    ((momentDegree A B k i j).trans_lt (hk.trans_le capacity))
  rw [← momentEval, h, eval_zero]

theorem propagate (T : Matrix (Fin d) (Fin d) ℂ) (i j : Fin d)
    (dark : ∀ k < d, (T^k) i j = 0) (n : ℕ) : (T^n) i j = 0 := by
  have hd : T.charpoly.natDegree = d := by simp [Matrix.charpoly_natDegree_eq_dim]
  have hn : T.charpoly ≠ 1 := by
    intro he
    rw [he, natDegree_one] at hd
    exact (Nat.ne_of_gt (Fin.pos i)) hd.symm
  have hh := natDegree_modByMonic_lt ((X:ℂ[X])^n) T.charpoly_monic hn
  rw [hd] at hh
  have e := aeval_modByMonic_eq_self_of_root (p:=(X:ℂ[X])^n) T.aeval_self_charpoly
  rw [aeval_eq_sum_range' hh, map_pow, aeval_X] at e
  rw [← e, Matrix.sum_apply]
  apply Finset.sum_eq_zero
  intro k hk
  rw [Matrix.smul_apply, dark k (Finset.mem_range.mp hk), smul_zero]

theorem pointerLowerBound (A B : Matrix (Fin d) (Fin d) ℂ) (i j : Fin d)
    (s : Finset ℂ) (dark : ∀ z ∈ s, ∀ k < d, ((A + z • B)^k) i j = 0)
    (target : ℂ) (n : ℕ) (hit : ((A + target • B)^n) i j ≠ 0) :
    s.card < d := by
  by_contra! h
  exact hit (propagate _ i j (enoughZeros A B i j s dark h target) n)

theorem pilot (miss fire δ : ℝ) (hm : miss ≤ 1) (hf : fire ≤ 1)
    (hm0 : 0 ≤ miss) (hf0 : 0 ≤ fire)
    (split : miss ≤ δ ∨ fire ≤ δ) : miss * fire ≤ δ := by
  rcases split with h|h
  · exact (mul_le_of_le_one_right hm0 hf).trans h
  · exact (mul_le_of_le_one_left hf0 hm).trans h

end Exchange460

#print axioms Exchange460.exclusion
#print axioms Exchange460.ceiling
#print axioms Exchange460.attained
#print axioms Exchange460.sandwich
#print axioms Exchange460.compress
#print axioms Exchange460.cycles
#print axioms Exchange460.recoverLaw
#print axioms Exchange460.realize
#print axioms Exchange460.same
#print axioms Exchange460.evaluate
#print axioms Exchange460.strictDet
#print axioms Exchange460.noNegativeRoot
#print axioms Exchange460.density
#print axioms Exchange460.carrier
#print axioms Exchange460.rawSign
#print axioms Exchange460.sourceLaw
#print axioms Exchange460.reference
#print axioms Exchange460.floorPurity
#print axioms Exchange460.quiet
#print axioms Exchange460.momentDegree
#print axioms Exchange460.momentEval
#print axioms Exchange460.enoughZeros
#print axioms Exchange460.propagate
#print axioms Exchange460.pointerLowerBound
#print axioms Exchange460.pilot
