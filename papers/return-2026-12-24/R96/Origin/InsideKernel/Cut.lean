import InsideKernel.OneLoop

/-!
# Cut the world anywhere

An observer is a cut: a place where the world is divided into two sides, with something small in between.
An eye cuts between lights and matches, an exam between pupils and marks, a test of a qubit between
preparing and reading, a moment between past and future. What crosses is a record, and all that matters here
is its size.

* `Through n T`: the table `T` of "who meets what" goes through a record of size `n`.

**One theorem with six faces.** `floating` says that these are the same, so any one may be taken as the start
and the others follow:

1. a record of size `n` explains everything seen;
2. a number that must be zero: every window of `n + 1` by `n + 1` has determinant zero;
3. an illusion on one side: any `n + 1` columns have a mixture that nobody on the other side can notice;
4. an illusion on the other side;
5. what was never measured follows from the rest;
6. however the cut is closed into a loop, the count stops at `n`.

**The lawful moves.** Turning the table round, looking at a part, chaining, mixing and joining two tables each
change the size in a fixed way: `Through.turn`, `Through.part`, `Through.chain`, `Through.mix`, `Through.join`.

**Nothing is lost.** `seen_and_illusions`: what is seen and what is an illusion add up to the whole.

**Why records are linear.** `finite_now`: cut a history at "now". If finitely many numbers cross, then the past
is a list of numbers and every happening acts on it as a matrix. Nothing else is assumed.
-/

namespace InsideKernel.Reconstruction

section Cut

open Matrix Polynomial

variable {K : Type*} [Field K] {P Q R P' Q' : Type*}

/-- The table `T` goes through a record of size `n`: `a` writes on the record, `b` reads it. -/
def Through (n : ℕ) (T : P → Q → K) : Prop :=
  ∃ (a : P → Fin n → K) (b : Fin n → Q → K), ∀ x y, T x y = ∑ i, a x i * b i y

/-! ## The lawful moves -/

theorem Through.of_fintype {ι : Type*} [Fintype ι] {T : P → Q → K} (a : P → ι → K) (b : ι → Q → K)
    (h : ∀ x y, T x y = ∑ i, a x i * b i y) : Through (Fintype.card ι) T := by
  let e := (Fintype.equivFin ι).symm
  exact ⟨fun x i => a x (e i), fun i y => b (e i) y, fun x y => by
    rw [h, ← e.sum_comp]⟩

/-- **No side is first.** Turn the table round and the same size crosses. -/
theorem Through.turn {n : ℕ} {T : P → Q → K} (h : Through n T) : Through n fun y x => T x y := by
  obtain ⟨a, b, h⟩ := h
  exact ⟨fun y i => b i y, fun i x => a x i, fun y x => by
    simp only [h]; exact Finset.sum_congr rfl fun i _ => mul_comm _ _⟩

/-- Looking at part of the world never shows more. -/
theorem Through.part {n : ℕ} {T : P → Q → K} (h : Through n T) (f : P' → P) (g : Q' → Q) :
    Through n fun x y => T (f x) (g y) := by
  obtain ⟨a, b, h⟩ := h
  exact ⟨fun x i => a (f x) i, fun i y => b i (g y), fun x y => h _ _⟩

/-- Passing things on never adds to the record. -/
theorem Through.chain [Fintype Q] {n : ℕ} {T : P → Q → K} (h : Through n T) (S : Q → R → K) :
    Through n fun x z => ∑ y, T x y * S y z := by
  obtain ⟨a, b, h⟩ := h
  refine ⟨a, fun i z => ∑ y, b i y * S y z, fun x z => ?_⟩
  simp only [h, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun y _ => mul_assoc _ _ _

/-- Two worlds mixed need at most both records. -/
theorem Through.mix {n m : ℕ} {T S : P → Q → K} (hT : Through n T) (hS : Through m S) :
    Through (n + m) fun x y => T x y + S x y := by
  obtain ⟨a, b, h⟩ := hT
  obtain ⟨c, d, h'⟩ := hS
  have := Through.of_fintype (ι := Fin n ⊕ Fin m) (T := fun x y => T x y + S x y)
    (fun x => Sum.elim (a x) (c x)) (fun i y => Sum.elim (fun i => b i y) (fun i => d i y) i)
    (fun x y => by simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, h, h'])
  simpa using this

/-- Two worlds side by side: the sizes multiply. -/
theorem Through.join {n m : ℕ} {T : P → Q → K} {S : P' → Q' → K} (hT : Through n T) (hS : Through m S) :
    Through (n * m) fun (p : P × P') (q : Q × Q') => T p.1 q.1 * S p.2 q.2 := by
  obtain ⟨a, b, h⟩ := hT
  obtain ⟨c, d, h'⟩ := hS
  have := Through.of_fintype (ι := Fin n × Fin m) (T := fun (p : P × P') (q : Q × Q') => T p.1 q.1 * S p.2 q.2)
    (fun p i => a p.1 i.1 * c p.2 i.2) (fun i q => b i.1 q.1 * d i.2 q.2)
    (fun p q => by
      rw [h, h', Finset.sum_mul_sum, Fintype.sum_prod_type]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring)
  simpa using this

/-- A larger record will do too. -/
theorem Through.more {n m : ℕ} (hnm : n ≤ m) {T : P → Q → K} (h : Through n T) : Through m T := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hnm
  have := h.mix (T := T) (S := fun _ _ => (0 : K)) (m := k) ⟨fun _ _ => 0, fun _ _ => 0, fun _ _ => by simp⟩
  simpa using this

/-! ## The six faces -/

/-- The part of a table seen through `k` chosen rows and `k` chosen columns. -/
def window (T : P → Q → K) {k : ℕ} (r : Fin k → P) (c : Fin k → Q) : Matrix (Fin k) (Fin k) K :=
  Matrix.of fun i j => T (r i) (c j)

/-- The count of a loop, over any field. Over the complex numbers it is `loopPoly`. -/
noncomputable def loopCount {ι : Type*} [Fintype ι] [DecidableEq ι] (A : Matrix ι ι K) : K[X] :=
  det (1 + (X : K[X]) • A.map C)

theorem loopCount_eq_loopPoly {ι : Type*} [Fintype ι] [DecidableEq ι] (A : Matrix ι ι ℂ) :
    loopCount A = loopPoly A := rfl

/-- **Too many columns always hold an illusion.** -/
theorem Through.illusion {n : ℕ} {T : P → Q → K} (h : Through n T) (c : Fin (n + 1) → Q) :
    ∃ v : Fin (n + 1) → K, v ≠ 0 ∧ ∀ x, ∑ j, T x (c j) * v j = 0 := by
  obtain ⟨a, b, h⟩ := h
  let B : Matrix (Fin n) (Fin (n + 1)) K := Matrix.of fun i j => b i (c j)
  obtain ⟨v, hv, h0⟩ : ∃ v, B *ᵥ v = 0 ∧ v ≠ 0 := by
    have hk : LinearMap.ker B.mulVecLin ≠ ⊥ := LinearMap.ker_ne_bot_of_finrank_lt (by simp)
    obtain ⟨x, hx, h0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hk
    exact ⟨x, by simpa using hx, h0⟩
  refine ⟨v, h0, fun x => ?_⟩
  have hB : ∀ i, ∑ j, b i (c j) * v j = 0 := fun i => by
    have := congrFun hv i
    simpa [B, Matrix.mulVec, dotProduct] using this
  calc ∑ j, T x (c j) * v j = ∑ j, ∑ i, a x i * (b i (c j) * v j) := by
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [h, Finset.sum_mul]
        exact Finset.sum_congr rfl fun i _ => mul_assoc _ _ _
    _ = ∑ i, a x i * ∑ j, b i (c j) * v j := by
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun i _ => by rw [Finset.mul_sum]
    _ = 0 := by simp [hB]

/-- An illusion makes the window's determinant vanish. -/
theorem window_zero_of_illusion {k : ℕ} {T : P → Q → K} {r : Fin k → P} {c : Fin k → Q} {v : Fin k → K}
    (hv : v ≠ 0) (h : ∀ x, ∑ j, T x (c j) * v j = 0) : (window T r c).det = 0 :=
  Matrix.exists_mulVec_eq_zero_iff.mp ⟨v, hv, by
    funext i; simpa [window, Matrix.mulVec, dotProduct] using h (r i)⟩

/-- **The missing entry.** If every window of size `n + 1` vanishes, then one good window of size `n` foretells
every other entry of the table. -/
theorem foretold {n : ℕ} {T : P → Q → K}
    (zero : ∀ (r : Fin (n + 1) → P) (c : Fin (n + 1) → Q), (window T r c).det = 0)
    (r : Fin n → P) (c : Fin n → Q) (good : (window T r c).det ≠ 0) (x : P) (y : Q) :
    T x y = ∑ j, T x (c j) * ((window T r c)⁻¹ *ᵥ fun i => T (r i) y) j := by
  set M := window T r c with hM
  obtain ⟨v, hv, h⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr (zero (Fin.cons x r) (Fin.cons y c))
  have h0 : T x y * v 0 + ∑ j, T x (c j) * v j.succ = 0 := by
    have := congrFun h 0
    simpa [window, Matrix.mulVec, dotProduct, Fin.sum_univ_succ] using this
  have h1 : ∀ i, T (r i) y * v 0 + ∑ j, T (r i) (c j) * v j.succ = 0 := fun i => by
    have := congrFun h i.succ
    simpa [window, Matrix.mulVec, dotProduct, Fin.sum_univ_succ] using this
  have hu : IsUnit M.det := isUnit_iff_ne_zero.mpr good
  have h2 : M *ᵥ (fun j => v j.succ) = -(v 0) • fun i => T (r i) y := by
    funext i
    have := h1 i
    simp only [M, window, Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination this
  have h3 : (fun j => v j.succ) = -(v 0) • (M⁻¹ *ᵥ fun i => T (r i) y) := by
    rw [← Matrix.mulVec_smul, ← h2, Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hu, Matrix.one_mulVec]
  have v0 : v 0 ≠ 0 := fun hz => hv (by
    funext i
    refine Fin.cases hz (fun j => ?_) i
    have := congrFun h3 j
    simpa [hz] using this)
  have h4 : ∀ j, v j.succ = -(v 0) * (M⁻¹ *ᵥ fun i => T (r i) y) j := fun j => by
    have := congrFun h3 j
    simpa using this
  simp only [h4] at h0
  have h5 : v 0 * (T x y - ∑ j, T x (c j) * (M⁻¹ *ᵥ fun i => T (r i) y) j) = 0 := by
    rw [mul_sub, Finset.mul_sum, sub_eq_add_neg, ← Finset.sum_neg_distrib, ← h0]
    congr 1
    · ring
    · exact Finset.sum_congr rfl fun j _ => by ring
  exact sub_eq_zero.mp ((mul_eq_zero.mp h5).resolve_left v0)

/-- If every window of size `n + 1` vanishes, a record of size `n` is enough. -/
theorem through_of_windows : ∀ {n : ℕ} {T : P → Q → K},
    (∀ (r : Fin (n + 1) → P) (c : Fin (n + 1) → Q), (window T r c).det = 0) → Through n T
  | n, T, zero => by
    by_cases good : ∃ (r : Fin n → P) (c : Fin n → Q), (window T r c).det ≠ 0
    · obtain ⟨r, c, good⟩ := good
      exact ⟨fun x j => T x (c j), fun j y => ((window T r c)⁻¹ *ᵥ fun i => T (r i) y) j,
        fun x y => foretold zero r c good x y⟩
    · push Not at good
      match n, zero, good with
      | 0, _, good => exact absurd (good Fin.elim0 Fin.elim0) (by simp)
      | m + 1, _, good => exact (through_of_windows good).more (Nat.le_succ m)

/-- **The floating theorem.** Six things that can be said about a cut. Each one is the start of all the
others, so none of them is the start. -/
theorem floating (n : ℕ) (T : P → Q → K) : List.TFAE [
    -- 1. a record of size `n` explains everything seen
    Through n T,
    -- 2. a number that must be zero
    ∀ (r : Fin (n + 1) → P) (c : Fin (n + 1) → Q), (window T r c).det = 0,
    -- 3. an illusion among any `n + 1` columns
    ∀ c : Fin (n + 1) → Q, ∃ v : Fin (n + 1) → K, v ≠ 0 ∧ ∀ x, ∑ j, T x (c j) * v j = 0,
    -- 4. an illusion among any `n + 1` rows
    ∀ r : Fin (n + 1) → P, ∃ v : Fin (n + 1) → K, v ≠ 0 ∧ ∀ y, ∑ i, T (r i) y * v i = 0,
    -- 5. what was never measured follows from the rest
    ∀ (r : Fin n → P) (c : Fin n → Q), (window T r c).det ≠ 0 → ∀ x y,
      T x y = ∑ j, T x (c j) * ((window T r c)⁻¹ *ᵥ fun i => T (r i) y) j,
    -- 6. however the cut is closed into a loop, the count stops at `n`
    ∀ (k : ℕ) (r : Fin k → P) (c : Fin k → Q), (loopCount (window T r c)).natDegree ≤ n] := by
  tfae_have 1 → 3 := fun h c => h.illusion c
  tfae_have 1 → 4 := fun h r => h.turn.illusion r
  tfae_have 3 → 2 := fun h r c => by
    obtain ⟨v, hv, h⟩ := h c
    exact window_zero_of_illusion hv h
  tfae_have 4 → 2 := fun h r c => by
    obtain ⟨v, hv, h⟩ := h r
    have : (window (fun y x => T x y) c r).det = 0 := window_zero_of_illusion hv h
    rw [← this, ← Matrix.det_transpose]
    rfl
  tfae_have 2 → 1 := through_of_windows
  tfae_have 2 → 5 := fun h r c good x y => foretold h r c good x y
  tfae_have 5 → 2 := fun h r c => by
    by_contra hd
    obtain ⟨j, hj⟩ : ∃ j : Fin (n + 1),
        (window T (fun i => r (Fin.succ i)) fun i => c (j.succAbove i)).det ≠ 0 := by
      by_contra hall
      push Not at hall
      refine hd ?_
      rw [Matrix.det_succ_row_zero]
      refine Finset.sum_eq_zero fun j _ => ?_
      have : (window T r c).submatrix Fin.succ j.succAbove
          = window T (fun i => r (Fin.succ i)) fun i => c (j.succAbove i) := rfl
      rw [this, hall j, mul_zero]
    set M := window T (fun i => r (Fin.succ i)) fun i => c (j.succAbove i) with hM
    have follow := h _ _ hj (r 0)
    let w : Fin n → K := (fun l => T (r 0) (c (j.succAbove l))) ᵥ* M⁻¹
    have hw : ∀ y, T (r 0) y = ∑ i, w i * T (r (Fin.succ i)) y := fun y => by
      rw [follow y]
      change (fun l => T (r 0) (c (j.succAbove l))) ⬝ᵥ (M⁻¹ *ᵥ fun i => T (r (Fin.succ i)) y) = _
      rw [Matrix.dotProduct_mulVec]
      rfl
    refine hd (Matrix.exists_vecMul_eq_zero_iff.mp ⟨Fin.cons 1 (fun i => -w i), ?_, ?_⟩)
    · exact fun hz => one_ne_zero (α := K) (by simpa using congrFun hz 0)
    · funext l
      have := hw (c l)
      simp only [Matrix.vecMul, dotProduct, window, Matrix.of_apply, Fin.sum_univ_succ, Fin.cons_zero,
        Fin.cons_succ, one_mul, Pi.zero_apply]
      rw [this, ← Finset.sum_add_distrib]
      exact Finset.sum_eq_zero fun i _ => by ring
  tfae_have 1 → 6 := fun ⟨a, b, h⟩ k r c => by
    let A : Matrix (Fin k) (Fin n) K := Matrix.of fun i l => a (r i) l
    let B : Matrix (Fin n) (Fin k) K := Matrix.of fun l j => b l (c j)
    have e : window T r c = A * B := by
      ext i j; simp [window, A, B, Matrix.mul_apply, h]
    have h1 : (X : K[X]) • (A * B).map C = ((X : K[X]) • A.map C) * B.map C := by
      rw [Matrix.map_mul, Matrix.smul_mul]
    have h2 : B.map C * ((X : K[X]) • A.map C) = (X : K[X]) • (B * A).map C := by
      rw [Matrix.map_mul, Matrix.mul_smul]
    rw [loopCount, e, h1, Matrix.det_one_add_mul_comm, h2, add_comm]
    have := Polynomial.natDegree_det_X_add_C_le (B * A) (1 : Matrix (Fin n) (Fin n) K)
    simpa using this
  tfae_have 6 → 2 := fun h r c => by
    have h1 := h (n + 1) r c
    have h2 := Polynomial.coeff_det_X_add_C_card (window T r c) (1 : Matrix (Fin (n + 1)) (Fin (n + 1)) K)
    rw [← h2, Fintype.card_fin]
    refine Polynomial.coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt ?_ (Nat.lt_succ_self n))
    have e : ((X : K[X]) • (window T r c).map C + (1 : Matrix (Fin (n + 1)) (Fin (n + 1)) K).map C).det
        = loopCount (window T r c) := by
      simp [loopCount, add_comm]
    rw [e]; exact h1
  tfae_finish

/-- The first two faces, ready for use. -/
theorem through_iff_windows {n : ℕ} {T : P → Q → K} :
    Through n T ↔ ∀ (r : Fin (n + 1) → P) (c : Fin (n + 1) → Q), (window T r c).det = 0 :=
  (floating n T).out 1 2

/-- For a finite table, the size is what is usually called its rank. -/
theorem through_iff_rank [Fintype P] [Fintype Q] [DecidableEq Q] {n : ℕ} (T : Matrix P Q K) :
    Through n (fun x y => T x y) ↔ T.rank ≤ n := by
  constructor
  · rintro ⟨a, b, h⟩
    have e : T = (Matrix.of a : Matrix P (Fin n) K) * (Matrix.of b : Matrix (Fin n) Q K) := by
      ext x y; simp [Matrix.mul_apply, h]
    rw [e]
    exact (Matrix.rank_mul_le_right _ _).trans (by simpa using Matrix.rank_le_card_height (Matrix.of b))
  · intro h
    obtain ⟨A, B, e⟩ := least_record T
    refine Through.more h ⟨A, B, fun x y => ?_⟩
    conv_lhs => rw [e]
    rfl

/-! ## Nothing is lost -/

/-- The mixtures of columns that nobody on the other side can notice. -/
def illusions [Fintype Q] (T : P → Q → K) : Submodule K (Q → K) where
  carrier := {v | ∀ x, ∑ y, T x y * v y = 0}
  add_mem' := fun {u v} hu hv x => by
    have hu' := hu x
    have hv' := hv x
    simp only [Pi.add_apply, mul_add, Finset.sum_add_distrib, hu', hv', add_zero]
  zero_mem' := fun x => by simp
  smul_mem' := fun c v hv x => by
    have hv' := hv x
    calc ∑ y, T x y * (c • v) y = c * ∑ y, T x y * v y := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun y _ => by simp only [Pi.smul_apply, smul_eq_mul]; ring
      _ = 0 := by rw [hv', mul_zero]

theorem mem_illusions [Fintype Q] {T : P → Q → K} {v : Q → K} :
    v ∈ illusions T ↔ ∀ x, ∑ y, T x y * v y = 0 := Iff.rfl

/-- **Nothing is lost.** What crosses the cut and what is an illusion on one side of it add up to everything
on that side. So the size of the record can be read from what cannot be seen. -/
theorem seen_and_illusions [Fintype Q] (n : ℕ) (T : P → Q → K) :
    Through n T ↔ Fintype.card Q ≤ n + Module.finrank K (illusions T) := by
  classical
  constructor
  · rintro ⟨a, b, h⟩
    let B : Matrix (Fin n) Q K := Matrix.of b
    have hk : LinearMap.ker B.mulVecLin ≤ illusions T := fun v hv x => by
      have hv' : ∀ i, ∑ y, b i y * v y = 0 := fun i => by
        have := congrFun (LinearMap.mem_ker.mp hv) i
        simpa [B, Matrix.mulVec, dotProduct] using this
      calc ∑ y, T x y * v y = ∑ y, ∑ i, a x i * (b i y * v y) := by
            refine Finset.sum_congr rfl fun y _ => ?_
            rw [h, Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => mul_assoc _ _ _
        _ = ∑ i, a x i * ∑ y, b i y * v y := by
            rw [Finset.sum_comm]; exact Finset.sum_congr rfl fun i _ => by rw [Finset.mul_sum]
        _ = 0 := by simp [hv']
    have h1 := LinearMap.finrank_range_add_finrank_ker B.mulVecLin
    have h2 : Module.finrank K (LinearMap.range B.mulVecLin) ≤ n := by
      simpa using Submodule.finrank_le (LinearMap.range B.mulVecLin)
    have h3 := Submodule.finrank_mono hk
    have h4 : Module.finrank K (Q → K) = Fintype.card Q := by simp
    omega
  · intro h
    let I := illusions T
    let φ : P → (Q → K) →ₗ[K] K := fun x =>
      { toFun := fun v => ∑ y, T x y * v y
        map_add' := fun u v => by simp [mul_add, Finset.sum_add_distrib]
        map_smul' := fun c v => by
          rw [RingHom.id_apply, smul_eq_mul, Finset.mul_sum]
          exact Finset.sum_congr rfl fun y _ => by simp only [Pi.smul_apply, smul_eq_mul]; ring }
    have hφ : ∀ x, I ≤ LinearMap.ker (φ x) := fun x v hv => LinearMap.mem_ker.mpr (hv x)
    let ψ : P → ((Q → K) ⧸ I) →ₗ[K] K := fun x => I.liftQ (φ x) (hφ x)
    let B := Module.finBasis K ((Q → K) ⧸ I)
    have hd : Module.finrank K ((Q → K) ⧸ I) ≤ n := by
      have h1 := Submodule.finrank_quotient_add_finrank I
      have h2 : Module.finrank K (Q → K) = Fintype.card Q := by simp
      have h3 : Fintype.card Q ≤ n + Module.finrank K I := h
      omega
    refine Through.more hd ⟨fun x i => ψ x (B i), fun i y => B.repr (I.mkQ (Pi.single y 1)) i, fun x y => ?_⟩
    have e1 : ψ x (I.mkQ (Pi.single y 1)) = T x y := by
      have : ψ x (I.mkQ (Pi.single y 1)) = φ x (Pi.single y 1) := Submodule.liftQ_apply _ _ _
      rw [this]
      change ∑ z, T x z * (Pi.single y 1 : Q → K) z = T x y
      rw [Finset.sum_eq_single y]
      · simp
      · intro z _ hz; simp [hz]
      · intro hy; exact absurd (Finset.mem_univ y) hy
    rw [← e1]
    conv_lhs => rw [← B.sum_repr (I.mkQ (Pi.single y 1)), map_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [map_smul, smul_eq_mul, mul_comm]

/-! ## Why records are linear -/

/-- **Now is finite, so nature is linear.** Let `W` give a number to every history, where histories can be put
one after another. Cut every history at "now", into what came before and what comes next. If only a record of
finite size crosses that cut, then there are a starting list of numbers, a reading, and one matrix for every
happening, and the number of a history is found by applying its matrices in order. And only then. Nobody has
to put in that happenings act as matrices: that comes out. -/
theorem finite_now {M : Type*} [Monoid M] (W : M → K) (n : ℕ) :
    Through n (fun first last : M => W (first * last)) ↔
      ∃ d ≤ n, ∃ (ρ : M →* Matrix (Fin d) (Fin d) K) (a b : Fin d → K), ∀ g, W g = a ⬝ᵥ (ρ g *ᵥ b) := by
  classical
  constructor
  · rintro ⟨a, b, h⟩
    let tr : M → (M → K) →ₗ[K] (M → K) := fun g => LinearMap.funLeft K K fun x => x * g
    have tr_apply : ∀ g f x, tr g f x = f (x * g) := fun _ _ _ => rfl
    let V : Submodule K (M → K) := Submodule.span K (Set.range fun g => tr g W)
    let S : Submodule K (M → K) := Submodule.span K (Set.range fun (i : Fin n) (x : M) => a x i)
    have hVS : V ≤ S := by
      refine Submodule.span_le.mpr ?_
      rintro _ ⟨g, rfl⟩
      have e : tr g W = ∑ i, b i g • fun x => a x i := by
        funext x
        simp only [tr_apply, h, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
        exact Finset.sum_congr rfl fun i _ => mul_comm _ _
      change tr g W ∈ S
      rw [e]
      exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
    have : FiniteDimensional K S := FiniteDimensional.span_of_finite K (Set.finite_range _)
    have : FiniteDimensional K V := Submodule.finiteDimensional_of_le hVS
    have hd : Module.finrank K V ≤ n := by
      refine (Submodule.finrank_mono hVS).trans ?_
      have := finrank_range_le_card (R := K) fun (i : Fin n) (x : M) => a x i
      simpa [Set.finrank] using this
    have keep : ∀ g, ∀ f ∈ V, tr g f ∈ V := fun g f hf => by
      refine Submodule.span_induction (p := fun f _ => tr g f ∈ V) ?_ ?_ ?_ ?_ hf
      · rintro _ ⟨k, rfl⟩
        refine Submodule.subset_span ⟨g * k, ?_⟩
        funext x
        simp only [tr_apply, mul_assoc]
      · rw [map_zero]; exact V.zero_mem
      · intro u v _ _ hu hv; rw [map_add]; exact V.add_mem hu hv
      · intro c u _ hu; rw [map_smul]; exact V.smul_mem c hu
    let r : M → Module.End K V := fun g => (tr g).restrict (keep g)
    have r_apply : ∀ g (f : V) x, (r g f : M → K) x = (f : M → K) (x * g) := fun _ _ _ => rfl
    let B := Module.finBasis K V
    let ρ : M →* Matrix (Fin (Module.finrank K V)) (Fin (Module.finrank K V)) K :=
      { toFun := fun g => LinearMap.toMatrix B B (r g)
        map_one' := by
          have : r 1 = 1 := by
            refine LinearMap.ext fun f => Subtype.ext (funext fun x => ?_)
            rw [r_apply, mul_one]; rfl
          rw [this, LinearMap.toMatrix_one]
        map_mul' := fun g k => by
          have : r (g * k) = r g * r k := by
            refine LinearMap.ext fun f => Subtype.ext (funext fun x => ?_)
            rw [r_apply, mul_apply_eq_comp, r_apply, r_apply, mul_assoc]
          rw [this, LinearMap.toMatrix_mul] }
    have hW : W ∈ V := Submodule.subset_span ⟨1, by funext x; simp only [tr_apply, mul_one]⟩
    refine ⟨Module.finrank K V, hd, ρ, fun i => (B i : M → K) 1, fun i => B.repr ⟨W, hW⟩ i, fun g => ?_⟩
    have e1 : ρ g *ᵥ (fun i => B.repr ⟨W, hW⟩ i) = fun i => B.repr (r g ⟨W, hW⟩) i :=
      LinearMap.toMatrix_mulVec_repr B B (r g) ⟨W, hW⟩
    rw [e1]
    have e2 := congrArg (fun f : V => (f : M → K) 1) (B.sum_repr (r g ⟨W, hW⟩))
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
      r_apply, one_mul] at e2
    rw [← e2]
    exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  · rintro ⟨d, hd, ρ, a, b, h⟩
    refine Through.more hd ⟨fun g i => (a ᵥ* ρ g) i, fun i k => (ρ k *ᵥ b) i, fun g k => ?_⟩
    change W (g * k) = _
    rw [h, map_mul, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
    rfl

/-- **What every shadow keeps.** A record moves by the same step `A` again and again, and we see only one
number of it, read in any way at all. Whatever the reading and whatever the start, the numbers obey one and the
same rule, and its coefficients are the count of the loops of `A`. -/
theorem every_shadow_keeps_the_loops {n : ℕ} (A : Matrix (Fin n) (Fin n) K) (a b : Fin n → K) (k : ℕ) :
    ∑ j ∈ Finset.range (n + 1), A.charpoly.coeff j * (a ⬝ᵥ (A ^ (k + j) *ᵥ b)) = 0 := by
  have hn : A.charpoly.natDegree = n := by simp [Matrix.charpoly_natDegree_eq_dim]
  have h := Matrix.aeval_self_charpoly A
  rw [Polynomial.aeval_eq_sum_range, hn] at h
  have h1 : a ⬝ᵥ ((A ^ k * ∑ j ∈ Finset.range (n + 1), A.charpoly.coeff j • A ^ j) *ᵥ b) = 0 := by
    rw [h]; simp
  rw [← h1, Finset.mul_sum, Matrix.sum_mulVec, dotProduct_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Matrix.mul_smul, ← pow_add, Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul]

/-- The rule's coefficients, read backwards, are the loop count. -/
theorem loops_backwards {n : ℕ} (A : Matrix (Fin n) (Fin n) K) : loopCount (-A) = A.charpoly.reverse := by
  rw [Matrix.reverse_charpoly, Matrix.charpolyRev, loopCount]
  congr 1
  ext i j
  simp [sub_eq_add_neg]

end Cut

end InsideKernel.Reconstruction
