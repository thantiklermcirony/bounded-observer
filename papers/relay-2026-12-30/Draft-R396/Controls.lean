import Mathlib.Analysis.InnerProductSpace.Symmetric

/-! R396. Extract a two-dimensional control factor from anticommuting signs.
The algebraic equivalence does not require finite dimension. -/
open scoped InnerProductSpace
noncomputable section
namespace Controls396

variable {E : Type*} [AddCommGroup E] [Module ℂ E] {X Z T : Module.End ℂ E}

/-- The positive sector of Z. -/
def sector (Z : Module.End ℂ E) : Submodule ℂ E := LinearMap.ker (Z - 1)

theorem memSector (v : E) : v ∈ sector Z ↔ Z v = v := by
  simp [sector, LinearMap.mem_ker, sub_eq_zero]

theorem fixedSector (a : sector Z) : Z (a : E) = a := (memSector (Z := Z) (a : E)).mp a.property

theorem twice {A : Module.End ℂ E} (h : A * A = 1) (v : E) : A (A v) = v := by
  rw [← mul_apply_eq_comp, h, one_apply_eq_self]

theorem anticommute (hzx : Z * X = -(X * Z)) (v : E) : Z (X v) = - X (Z v) := by
  rw [← mul_apply_eq_comp, hzx, LinearMap.neg_apply, mul_apply_eq_comp]

theorem negativeSector (hzx : Z * X = -(X * Z)) (a : sector Z) :
    Z (X (a : E)) = - X (a : E) := by
  rw [anticommute hzx, fixedSector]

/-- The projection with codomain restricted to the positive sector. -/
def proj (hZ : Z * Z = 1) : E →ₗ[ℂ] sector Z where
  toFun v := ⟨(2 : ℂ)⁻¹ • (v + Z v), (memSector _).mpr (by
    rw [map_smul, map_add, twice hZ, add_comm (Z v) v])⟩
  map_add' v w := by
    apply Subtype.ext
    change (2 : ℂ)⁻¹ • (v+w+Z (v+w)) =
      (2 : ℂ)⁻¹ • (v + Z v) + (2 : ℂ)⁻¹ • (w + Z w)
    rw [map_add, ← smul_add, add_add_add_comm v w]
  map_smul' c v := by
    apply Subtype.ext
    change (2 : ℂ)⁻¹ • (c • v + Z (c • v)) = c • ((2 : ℂ)⁻¹ • (v + Z v))
    rw [map_smul, ← smul_add, smul_comm]

theorem projValue (hZ : Z * Z = 1) (v : E) :
    (proj hZ v : E) = (2 : ℂ)⁻¹ • (v + Z v) := rfl

theorem projFixed (hZ : Z * Z = 1) (a : sector Z) : proj hZ (a : E) = a := by
  apply Subtype.ext
  rw [projValue, fixedSector, ← two_smul ℂ, inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0)]

theorem projKillsFlip (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z)) (a : sector Z) :
    proj hZ (X a) = 0 := by
  apply Subtype.ext
  rw [projValue, negativeSector hzx, add_neg_cancel, smul_zero]
  rfl

theorem decompose (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (v : E) : (proj hZ v : E) + X (proj hZ (X v) : E) = v := by
  rw [projValue, projValue, anticommute hzx, map_smul, map_add X, map_neg X,
    twice hX, twice hX, ← smul_add, add_add_add_comm, add_neg_cancel, add_zero,
    ← two_smul ℂ, inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0)]

/-- Forward coordinates are P₊v and P₊Xv. The inverse adds a to Xb. -/
def splitControl (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z)) :
    E ≃ₗ[ℂ] (sector Z × sector Z) where
  toFun v := (proj hZ v, proj hZ (X v))
  invFun ab := (ab.1 : E) + X (ab.2 : E)
  left_inv v := decompose hX hZ hzx v
  right_inv ab := by
    rcases ab with ⟨a, b⟩
    change (proj hZ ((a : E) + X b), proj hZ (X ((a : E) + X b))) = (a,b)
    rw [map_add, map_add X, twice hX, map_add, projFixed, projFixed,
      projKillsFlip hZ hzx, projKillsFlip hZ hzx, add_zero, zero_add]
  map_add' v w := by simp [Prod.mk_add_mk]
  map_smul' c v := by simp

theorem splitForward (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (v : E) : splitControl hX hZ hzx v = (proj hZ v, proj hZ (X v)) := rfl

theorem splitInverse (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (a b : sector Z) : (splitControl hX hZ hzx).symm (a,b) = (a : E) + X b := rfl

theorem swapAction (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (v : E) : splitControl hX hZ hzx (X v) = (splitControl hX hZ hzx v).swap := by
  rw [splitForward, twice hX, splitForward]
  rfl

theorem projAfterSign (hZ : Z * Z = 1) (v : E) : proj hZ (Z v) = proj hZ v := by
  apply Subtype.ext
  rw [projValue, projValue, twice hZ, add_comm]

theorem signAction (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (v : E) : splitControl hX hZ hzx (Z v) =
    ((splitControl hX hZ hzx v).1, -(splitControl hX hZ hzx v).2) := by
  have flip : X (Z v) = -Z (X v) := by rw [anticommute hzx, neg_neg]
  rw [splitForward, splitForward, projAfterSign, flip, map_neg, projAfterSign]

theorem commuteAt {A : Module.End ℂ E} (h : T * A = A * T) (v : E) :
    T (A v) = A (T v) := by
  rw [← mul_apply_eq_comp, h, mul_apply_eq_comp]

/-- Any operator commuting with Z restricts to its positive sector. -/
def onSector (h : T * Z = Z * T) : Module.End ℂ (sector Z) :=
  T.restrict (p := sector Z) (by
    intro v hv
    rw [memSector] at hv ⊢
    rw [← commuteAt h, hv])

theorem projCommutes (hZ : Z * Z = 1) (h : T * Z = Z * T) (v : E) :
    proj hZ (T v) = onSector h (proj hZ v) := by
  apply Subtype.ext
  change (proj hZ (T v) : E) = T (proj hZ v)
  rw [projValue, projValue, map_smul, map_add T, commuteAt h]

theorem repeatedAction (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (htx : T * X = X * T) (htz : T * Z = Z * T) (v : E) :
    splitControl hX hZ hzx (T v) =
      (onSector htz (splitControl hX hZ hzx v).1,
       onSector htz (splitControl hX hZ hzx v).2) := by
  rw [splitForward, splitForward, ← commuteAt htx, projCommutes hZ htz,
    projCommutes hZ htz]

theorem commutant (hX : X * X = 1) (hZ : Z * Z = 1) (hzx : Z * X = -(X * Z))
    (T : Module.End ℂ E) :
    (T * X = X * T ∧ T * Z = Z * T) ↔
    ∃! S : Module.End ℂ (sector Z), ∀ v : E,
      splitControl hX hZ hzx (T v) =
        (S (splitControl hX hZ hzx v).1, S (splitControl hX hZ hzx v).2) := by
  let L := splitControl hX hZ hzx
  constructor
  · rintro ⟨hx,hz⟩
    refine ⟨onSector hz, repeatedAction hX hZ hzx hx hz, ?_⟩
    intro S hs
    apply LinearMap.ext
    intro a
    obtain ⟨v,hv⟩ := L.surjective (a,0)
    change splitControl hX hZ hzx v = (a,0) at hv
    have h := hs v
    rw [repeatedAction hX hZ hzx hx hz, hv] at h
    exact congrArg Prod.fst h.symm
  · rintro ⟨S, hs, _⟩
    constructor
    · apply LinearMap.ext
      intro v
      apply L.injective
      simp only [L, mul_apply_eq_comp]
      rw [hs, swapAction, swapAction, hs]
      rfl
    · apply LinearMap.ext
      intro v
      apply L.injective
      simp only [L, mul_apply_eq_comp]
      rw [hs, signAction, signAction, hs]
      simp

theorem splitDimension [Module.Finite ℂ E] (hX : X * X = 1) (hZ : Z * Z = 1)
    (hzx : Z * X = -(X * Z)) :
    Module.finrank ℂ E = 2 * Module.finrank ℂ (sector Z) := by
  rw [(splitControl hX hZ hzx).finrank_eq, Module.finrank_prod, two_mul]

theorem restrictSign (h : T * Z = Z * T) (ht : T * T = 1) :
    onSector h * onSector h = 1 := by
  apply LinearMap.ext
  intro v
  apply Subtype.ext
  exact twice ht (v : E)

theorem restrictCommute (h : T * Z = Z * T) (g : X * Z = Z * X) (ht : T * X = X * T) :
    onSector h * onSector g = onSector g * onSector h := by
  apply LinearMap.ext
  intro v
  apply Subtype.ext
  exact commuteAt ht (v : E)

theorem restrictAnti (h : T * Z = Z * T) (g : X * Z = Z * X) (ht : T * X = -(X * T)) :
    onSector h * onSector g = -(onSector g * onSector h) := by
  apply LinearMap.ext
  intro v
  apply Subtype.ext
  exact anticommute ht (v : E)

/-- Iterated separation. No tensor product or dimension multiple is assumed. -/
theorem dimensionMultiple (n : ℕ) {M : Type*} [AddCommGroup M] [Module ℂ M] [Module.Finite ℂ M]
    (A B : Fin n → Module.End ℂ M)
    (ha : ∀ i, A i * A i = 1) (hb : ∀ i, B i * B i = 1)
    (hab : ∀ i, B i * A i = -(A i * B i))
    (hac : ∀ i j, i ≠ j → A i * B j = B j * A i)
    (hbc : ∀ i j, i ≠ j → B i * B j = B j * B i) :
    2 ^ n ∣ Module.finrank ℂ M := by
  induction n generalizing M with
  | zero => simp
  | succ n ih =>
    have g (i : Fin n) := hac i.succ 0 (Fin.succ_ne_zero i)
    have h (i : Fin n) := hbc i.succ 0 (Fin.succ_ne_zero i)
    have dim := ih (fun i => onSector (g i)) (fun i => onSector (h i))
      (fun i => restrictSign (g i) (ha i.succ))
      (fun i => restrictSign (h i) (hb i.succ))
      (fun i => restrictAnti (h i) (g i) (hab i.succ))
      (fun i j hij => restrictCommute (g i) (h j) (hac i.succ j.succ
        (fun eq => hij (Fin.succ_injective n eq))))
      (fun i j hij => restrictCommute (h i) (h j) (hbc i.succ j.succ
        (fun eq => hij (Fin.succ_injective n eq))))
    rw [splitDimension (ha 0) (hb 0) (hab 0), pow_succ']
    exact Nat.mul_dvd_mul_left 2 dim

theorem scalarOnLine (T : Module.End ℂ E) (hd : Module.finrank ℂ E = 1) :
    ∃ c : ℂ, ∀ v : E, T v = c • v := by
  by_cases empty : ∀ v : E, v = 0
  · exact ⟨0, fun v => by rw [empty v, map_zero, smul_zero]⟩
  obtain ⟨v,hv⟩ := not_forall.mp empty
  have span := (finrank_eq_one_iff_of_ne_zero v hv).mp hd
  have gen (w : E) : ∃ c : ℂ, c • v = w := by
    rw [← Submodule.mem_span_singleton, span]
    exact Submodule.mem_top
  obtain ⟨c,hc⟩ := gen (T v)
  refine ⟨c, fun w => ?_⟩
  obtain ⟨r,hr⟩ := gen w
  rw [← hr, map_smul, ← hc, smul_comm]

/-- At the minimum nonzero dimension a common commuting operator is scalar. -/
theorem minimalCommutant (n : ℕ) {M : Type*} [AddCommGroup M] [Module ℂ M]
    [Module.Finite ℂ M] (A B : Fin n → Module.End ℂ M)
    (ha : ∀ i, A i * A i = 1) (hb : ∀ i, B i * B i = 1)
    (hab : ∀ i, B i * A i = -(A i * B i))
    (hac : ∀ i j, i ≠ j → A i * B j = B j * A i)
    (hbc : ∀ i j, i ≠ j → B i * B j = B j * B i)
    (hd : Module.finrank ℂ M = 2 ^ n) (T : Module.End ℂ M)
    (hta : ∀ i, T * A i = A i * T) (htb : ∀ i, T * B i = B i * T) :
    ∃ c : ℂ, ∀ v : M, T v = c • v := by
  induction n generalizing M with
  | zero => exact scalarOnLine T (by simpa only [pow_zero] using hd)
  | succ n ih =>
    have g (i : Fin n) := hac i.succ 0 (Fin.succ_ne_zero i)
    have h (i : Fin n) := hbc i.succ 0 (Fin.succ_ne_zero i)
    rw [splitDimension (ha 0) (hb 0) (hab 0), pow_succ'] at hd
    obtain ⟨c,hc⟩ := ih (fun i => onSector (g i)) (fun i => onSector (h i))
      (fun i => restrictSign (g i) (ha i.succ))
      (fun i => restrictSign (h i) (hb i.succ))
      (fun i => restrictAnti (h i) (g i) (hab i.succ))
      (fun i j hij => restrictCommute (g i) (h j) (hac i.succ j.succ
        (fun eq => hij (Fin.succ_injective n eq))))
      (fun i j hij => restrictCommute (h i) (h j) (hbc i.succ j.succ
        (fun eq => hij (Fin.succ_injective n eq))))
      (Nat.eq_of_mul_eq_mul_left (by decide : 0 < 2) hd)
      (onSector (htb 0))
      (fun i => restrictCommute (htb 0) (g i) (hta i.succ))
      (fun i => restrictCommute (htb 0) (h i) (htb i.succ))
    refine ⟨c, fun v => ?_⟩
    apply (splitControl (ha 0) (hb 0) (hab 0)).injective
    rw [repeatedAction _ _ _ (hta 0) (htb 0), hc, hc, map_smul]
    rfl

section Hilbert
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {P Q : Module.End ℂ H}

theorem orthogonalSectors (hqp : Q * P = -(P * Q)) (hs : Q.IsSymmetric)
    (a b : sector Q) : ⟪(a : H), P (b : H)⟫_ℂ = 0 := by
  have h := hs (a : H) (P (b : H))
  rw [fixedSector, negativeSector hqp, inner_neg_right] at h
  have hz : (2 : ℂ) * ⟪(a : H), P (b : H)⟫_ℂ = 0 := by
    rw [two_mul, add_eq_zero_iff_eq_neg]
    exact h
  exact (mul_eq_zero.mp hz).resolve_left (by norm_num)

theorem joinInner (hP : P * P = 1) (hqp : Q * P = -(P * Q))
    (hp : P.IsSymmetric) (hq : Q.IsSymmetric) (a b c d : sector Q) :
    ⟪(a : H) + P b, (c : H) + P d⟫_ℂ =
      ⟪(a : H), (c : H)⟫_ℂ + ⟪(b : H), (d : H)⟫_ℂ := by
  have h : ⟪P (b : H), (c : H)⟫_ℂ = 0 := by
    rw [← inner_conj_symm, orthogonalSectors hqp hq, map_zero]
  rw [inner_add_left, inner_add_right, inner_add_right, orthogonalSectors hqp hq, h,
    hp (b : H) (P (d : H)), twice hP, add_zero, zero_add]

/-- The linear coordinates preserve the sum inner product on two sectors. -/
theorem splitInner (hP : P * P = 1) (hQ : Q * Q = 1) (hqp : Q * P = -(P * Q))
    (hp : P.IsSymmetric) (hq : Q.IsSymmetric) (v w : H) :
    ⟪v,w⟫_ℂ =
      ⟪(proj hQ v : H), (proj hQ w : H)⟫_ℂ +
      ⟪(proj hQ (P v) : H), (proj hQ (P w) : H)⟫_ℂ := by
  rw [← joinInner hP hqp hp hq, decompose hP hQ hqp, decompose hP hQ hqp]

end Hilbert

end Controls396
#print axioms Controls396.memSector
#print axioms Controls396.fixedSector
#print axioms Controls396.twice
#print axioms Controls396.anticommute
#print axioms Controls396.negativeSector
#print axioms Controls396.projValue
#print axioms Controls396.projFixed
#print axioms Controls396.projKillsFlip
#print axioms Controls396.decompose
#print axioms Controls396.splitForward
#print axioms Controls396.splitInverse
#print axioms Controls396.swapAction
#print axioms Controls396.projAfterSign
#print axioms Controls396.signAction
#print axioms Controls396.commuteAt
#print axioms Controls396.projCommutes
#print axioms Controls396.repeatedAction
#print axioms Controls396.commutant
#print axioms Controls396.splitDimension
#print axioms Controls396.restrictSign
#print axioms Controls396.restrictCommute
#print axioms Controls396.restrictAnti
#print axioms Controls396.dimensionMultiple
#print axioms Controls396.scalarOnLine
#print axioms Controls396.minimalCommutant
#print axioms Controls396.orthogonalSectors
#print axioms Controls396.joinInner
#print axioms Controls396.splitInner
