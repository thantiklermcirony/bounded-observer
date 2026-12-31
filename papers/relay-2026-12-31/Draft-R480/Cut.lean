import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.Tactic.Ring

noncomputable section
open Matrix Module
open scoped Matrix

/-! Exact scalar inverses on a finite set of possible ages.
All maps are algebraic over a field. Row coordinates absorb any
complex conjugation used to represent a physical bra. -/
namespace Cut480

variable {𝕜 I T : Type*} [Field 𝕜] [Fintype I] [Fintype T]

def launch (a b : Matrix I T 𝕜) := fromCols a b

def constraints (a b : Matrix I T 𝕜) : Matrix (I ⊕ I) (T ⊕ T ⊕ T) 𝕜 :=
  fromRows (fromCols b (fromCols 0 a)) (fromCols 0 (fromCols a (-b)))

def Corrects (a b : Matrix I T 𝕜) (u v : I → 𝕜) (c : T → 𝕜) : Prop :=
  u ᵥ* a = c ∧ u ᵥ* b = 0 ∧ v ᵥ* a = 0 ∧ v ᵥ* b = c

def Works (a b : Matrix I T 𝕜) : Prop :=
  ∃ u v c, Corrects a b u v c ∧ ∃ t, c t ≠ 0

def read (a : Matrix I T 𝕜) : (I ⊕ I → 𝕜) →ₗ[𝕜] (T → 𝕜) :=
  (fromRows a (0 : Matrix I T 𝕜)).vecMulLinear

def lists (a b : Matrix I T 𝕜) : Submodule 𝕜 (T → 𝕜) :=
  (constraints a b).vecMulLinear.ker.map (read a)

def both (a b : Matrix I T 𝕜) :=
  let f := (launch a b).vecMulLinear
  (f.prodMap f).comp (LinearEquiv.sumArrowLequivProdArrow I I 𝕜 𝕜).toLinearMap

variable (a b : Matrix I T 𝕜)

theorem row_rank (m : Matrix I T 𝕜) : finrank 𝕜 m.vecMulLinear.range = m.rank := by
  rw [range_vecMulLinear, finrank_span_range_row]

omit [Fintype T] in
theorem read_eq (z : I ⊕ I → 𝕜) : read a z = (z ∘ Sum.inl) ᵥ* a := by
  simp [read, vecMul_fromRows]

omit [Fintype T] in
theorem ker_iff (z : I ⊕ I → 𝕜) :
    z ∈ (constraints a b).vecMulLinear.ker ↔
      (z ∘ Sum.inl) ᵥ* b = 0 ∧ (z ∘ Sum.inr) ᵥ* a = 0 ∧
      (z ∘ Sum.inl) ᵥ* a = (z ∘ Sum.inr) ᵥ* b := by
  rw [LinearMap.mem_ker]
  simp only [constraints, vecMulLinear_apply, vecMul_fromRows, vecMul_fromCols,
    vecMul_zero, vecMul_neg]
  constructor
  · intro h
    refine ⟨?_, ?_, ?_⟩
    · funext t
      simpa using congrFun h (Sum.inl t)
    · funext t
      simpa using congrFun h (Sum.inr (Sum.inl t))
    · funext t
      apply sub_eq_zero.mp
      simpa [sub_eq_add_neg] using congrFun h (Sum.inr (Sum.inr t))
  · rintro ⟨x, y, e⟩
    funext t
    rcases t with t | t | t <;> simp [x, y, e]

omit [Fintype T] in
theorem rows_iff (z : I ⊕ I → 𝕜) (c : T → 𝕜) :
    z ∈ (constraints a b).vecMulLinear.ker ∧ read a z = c ↔
      Corrects a b (z ∘ Sum.inl) (z ∘ Sum.inr) c := by
  rw [ker_iff, read_eq]
  constructor
  · rintro ⟨⟨x,y,e⟩, f⟩
    exact ⟨f,x,y,e.symm.trans f⟩
  · rintro ⟨f,x,y,g⟩
    exact ⟨⟨x,y,f.trans g.symm⟩,f⟩

omit [Fintype T] in
theorem lists_iff (c : T → 𝕜) :
    c ∈ lists a b ↔ ∃ u v, Corrects a b u v c := by
  rw [lists, Submodule.mem_map]
  constructor
  · rintro ⟨z,h,e⟩
    exact ⟨_, _, (rows_iff a b z c).mp ⟨h,e⟩⟩
  · rintro ⟨u,v,h⟩
    exact ⟨Sum.elim u v, (rows_iff a b _ c).mpr h⟩

omit [Fintype T] in
theorem both_ker :
    (constraints a b).vecMulLinear.ker ⊓ (read a).ker = (both a b).ker := by
  ext z
  rw [Submodule.mem_inf, LinearMap.mem_ker (f := read a), rows_iff, LinearMap.mem_ker]
  change Corrects a b (z ∘ Sum.inl) (z ∘ Sum.inr) 0 ↔
    ((z ∘ Sum.inl) ᵥ* launch a b, (z ∘ Sum.inr) ᵥ* launch a b) = 0
  simp only [launch, vecMul_fromCols]
  constructor
  · rintro ⟨e,f,g,h⟩
    ext t <;> cases t <;> simp [e,f,g,h]
  · intro eq
    have u := congrArg Prod.fst eq
    have v := congrArg Prod.snd eq
    refine ⟨?_, ?_, ?_, ?_⟩
    · funext t
      exact congrFun u (Sum.inl t)
    · funext t
      exact congrFun u (Sum.inr t)
    · funext t
      exact congrFun v (Sum.inl t)
    · funext t
      exact congrFun v (Sum.inr t)

theorem both_rank :
    finrank 𝕜 (both a b).range = 2 * (launch a b).rank := by
  let p := (launch a b).vecMulLinear.range
  unfold both
  dsimp only
  rw [LinearMap.range_comp_of_range_eq_top _ (LinearEquiv.range _),
      LinearMap.range_prodMap, (p.prodEquiv p).finrank_eq, finrank_prod]
  unfold p
  rw [row_rank, two_mul]

/- Rank increase upon adding tests for an output list. -/
theorem map_nullity {U V W : Type*} [AddCommGroup U] [Module 𝕜 U] [FiniteDimensional 𝕜 U]
    [AddCommGroup V] [Module 𝕜 V] [AddCommGroup W] [Module 𝕜 W]
    (f : U →ₗ[𝕜] V) (g : U →ₗ[𝕜] W) :
    finrank 𝕜 (f.ker.map g) + finrank 𝕜 (f.ker ⊓ g.ker : Submodule 𝕜 U) =
      finrank 𝕜 f.ker := by
  have h := (g.domRestrict f.ker).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict,
      ← Submodule.finrank_map_subtype_eq f.ker,
      Submodule.map_comap_subtype] at h
  exact h

theorem dimension :
    finrank 𝕜 (lists a b) + (constraints a b).rank = 2 * (launch a b).rank := by
  have h := map_nullity (constraints a b).vecMulLinear (read a)
  rw [both_ker] at h
  have s := (constraints a b).vecMulLinear.finrank_range_add_finrank_ker
  rw [row_rank] at s
  have t := (both a b).finrank_range_add_finrank_ker
  rw [both_rank] at t
  unfold lists
  omega

theorem dimension_difference :
    finrank 𝕜 (lists a b) = 2 * (launch a b).rank - (constraints a b).rank := by
  have h := dimension a b
  omega

omit [Fintype T] in
theorem works_iff : Works a b ↔ lists a b ≠ ⊥ := by
  rw [Submodule.ne_bot_iff]
  constructor
  · rintro ⟨u,v,c,h,t,nz⟩
    refine ⟨c, (lists_iff a b c).mpr ⟨u,v,h⟩, ?_⟩
    exact fun e => nz (congrFun e t)
  · rintro ⟨c,h,nz⟩
    obtain ⟨u,v,e⟩ := (lists_iff a b c).mp h
    refine ⟨u,v,c,e,?_⟩
    by_contra bad
    exact nz (funext fun t => not_not.mp fun z => bad ⟨t,z⟩)

theorem rank_test : Works a b ↔ (constraints a b).rank < 2 * (launch a b).rank := by
  rw [works_iff, ne_eq, ← Submodule.finrank_eq_zero]
  have h := dimension a b
  omega

theorem bound :
    2 * (launch a b).rank ≤ 3 * Fintype.card T + finrank 𝕜 (lists a b) := by
  have h := dimension a b
  have e := (constraints a b).rank_le_card_width
  simp only [Fintype.card_sum] at e
  omega

theorem forced (h : 3 * Fintype.card T < 2 * (launch a b).rank) : Works a b := by
  rw [rank_test]
  have e := (constraints a b).rank_le_card_width
  simp only [Fintype.card_sum] at e
  omega

theorem unrestricted (h : (launch a b).rank = 2 * Fintype.card T) :
    ∀ c : T → 𝕜, ∃ u v, Corrects a b u v c := by
  have e := bound a b
  have eq : lists a b = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    have small := (lists a b).finrank_le
    rw [finrank_pi] at small ⊢
    omega
  intro c
  rw [← lists_iff, eq]
  exact Submodule.mem_top

theorem at_thirteen (r : (launch a b).rank = 20) (h : (constraints a b).rank = 39) :
    Works a b ∧ finrank 𝕜 (lists a b) = 1 := by
  rw [rank_test, dimension_difference, r, h]
  decide

theorem at_fourteen (r : (launch a b).rank = 20) (h : (constraints a b).rank = 40) :
    ¬Works a b ∧ lists a b = ⊥ := by
  rw [rank_test, ← Submodule.finrank_eq_zero, dimension_difference, r, h]
  decide

omit [Fintype T] in
theorem all_inputs (u v : I → 𝕜) (c : T → 𝕜) :
    Corrects a b u v c ↔
    ∀ x y : 𝕜, u ᵥ* (x • a + y • b) = x • c ∧ v ᵥ* (x • a + y • b) = y • c := by
  constructor
  · rintro ⟨h₁,h₂,h₃,h₄⟩ x y
    simp [vecMul_add, vecMul_smul, h₁,h₂,h₃,h₄]
  · intro h
    have x := h 1 0
    have y := h 0 1
    simp at x y
    exact ⟨x.1, y.1, x.2, y.2⟩

/- One extra column asks whether the chosen age can have nonzero amplitude. -/
def extra (a b : Matrix I T 𝕜) (t : T) :=
  fromCols (constraints a b)
    (replicateCol Unit ((fromRows a (0 : Matrix I T 𝕜)).col t))

omit [Fintype T] in
theorem extra_ker (t : T) (z : I ⊕ I → 𝕜) :
    z ∈ (extra a b t).vecMulLinear.ker ↔
      z ∈ (constraints a b).vecMulLinear.ker ∧ read a z t = 0 := by
  simp only [LinearMap.mem_ker, vecMulLinear_apply, extra, vecMul_fromCols]
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · funext i
      exact congrFun h (Sum.inl i)
    · exact congrFun h (Sum.inr ())
  · rintro ⟨h,e⟩
    funext i
    cases i with
    | inl i => exact congrFun h i
    | inr i => exact e

theorem age_test (t : T) :
    (∃ c ∈ lists a b, c t ≠ 0) ↔ (constraints a b).rank < (extra a b t).rank := by
  have small : (extra a b t).vecMulLinear.ker ≤ (constraints a b).vecMulLinear.ker :=
    fun z hz => ((extra_ker a b t z).mp hz).1
  have h := (constraints a b).vecMulLinear.finrank_range_add_finrank_ker
  have g := (extra a b t).vecMulLinear.finrank_range_add_finrank_ker
  rw [row_rank] at h g
  constructor
  · rintro ⟨c, hc, nz⟩
    obtain ⟨z, hz, rfl⟩ := Submodule.mem_map.mp hc
    have le := Submodule.finrank_mono small
    by_contra bad
    have eq := Submodule.eq_of_le_of_finrank_eq small (by omega)
    apply nz
    apply ((extra_ker a b t z).mp _).2
    rwa [eq]
  · intro lt
    by_contra bad
    have rev : (constraints a b).vecMulLinear.ker ≤ (extra a b t).vecMulLinear.ker := by
      intro z hz
      apply (extra_ker a b t z).mpr
      refine ⟨hz, ?_⟩
      by_contra nz
      exact bad ⟨read a z, Submodule.mem_map.mpr ⟨z,hz,rfl⟩, nz⟩
    have le := Submodule.finrank_mono rev
    omega

omit [Fintype T] in
theorem avoid_zeros [Infinite 𝕜] (p : Submodule 𝕜 (T → 𝕜))
    (ok : ∀ t, ∃ c ∈ p, c t ≠ 0) (s : Finset T) :
    ∃ c ∈ p, ∀ t ∈ s, c t ≠ 0 := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, p.zero_mem, by simp⟩
  | @insert t s _ ih =>
    obtain ⟨c, hc, good⟩ := ih
    obtain ⟨d, hd, nz⟩ := ok t
    obtain ⟨x,hx⟩ := ((insert t s).image (fun i => -c i / d i)).exists_notMem
    refine ⟨c + x • d, p.add_mem hc (p.smul_mem x hd), ?_⟩
    intro i hi bad
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at bad
    by_cases zero : d i = 0
    · have e : c i = 0 := by simpa [zero] using bad
      rcases Finset.mem_insert.mp hi with rfl | h
      · exact nz zero
      · exact good i h e
    · apply hx
      exact Finset.mem_image.mpr ⟨i,hi,(eq_div_iff zero).mpr
        (neg_eq_of_add_eq_zero_right bad).symm |>.symm⟩

theorem every_age [Infinite 𝕜] :
    (∃ u v c, Corrects a b u v c ∧ ∀ t, c t ≠ 0) ↔
      ∀ t, (constraints a b).rank < (extra a b t).rank := by
  constructor
  · rintro ⟨u,v,c,h,nz⟩ t
    exact (age_test a b t).mp ⟨c, (lists_iff a b c).mpr ⟨u,v,h⟩, nz t⟩
  · intro h
    obtain ⟨c, hc, nz⟩ := avoid_zeros (lists a b)
      (fun t => (age_test a b t).mpr (h t)) Finset.univ
    obtain ⟨u,v,e⟩ := (lists_iff a b c).mp hc
    exact ⟨u,v,c,e,fun t => nz t (Finset.mem_univ t)⟩

/- The same dimension identity for arbitrary logical dimension. Columns
are indexed by age and logical coordinate. Subtract one selected diagonal
entry times the identity at each age, retaining redundant zero equations. -/
variable {L : Type*}
variable (M : Matrix I (T × L) 𝕜) (o : L)

def rows : (L → I → 𝕜) →ₗ[𝕜] (L → T × L → 𝕜) :=
  LinearMap.piMap (fun _ => M.vecMulLinear)

def scalars : (L → I → 𝕜) →ₗ[𝕜] (T → 𝕜) where
  toFun z t := rows M z o (t,o)
  map_add' _ _ := by ext; simp
  map_smul' _ _ := by ext; simp

def independentRows : (rows M).range ≃ₗ[𝕜] (L → M.vecMulLinear.range) where
  toFun f i := ⟨f.val i, by
    obtain ⟨z,hz⟩ := f.property
    exact ⟨z i, congrFun hz i⟩⟩
  invFun g := ⟨fun i => (g i).val, by
    have h : ∀ i, ∃ u, M.vecMulLinear u = (g i).val := fun i => (g i).property
    choose z hz using h
    exact ⟨z, funext hz⟩⟩
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

variable [DecidableEq L]

def residual : (L → I → 𝕜) →ₗ[𝕜] (L → T × L → 𝕜) where
  toFun z i t := rows M z i t - if i = t.2 then scalars M o z t.1 else 0
  map_add' z w := by
    funext i t
    simp only [map_add, Pi.add_apply]
    split <;> ring
  map_smul' c z := by
    funext i t
    simp only [map_smul, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split <;> ring

def attainable := (residual M o).ker.map (scalars M o)

omit [Fintype T] in
theorem attainable_iff (c : T → 𝕜) :
    c ∈ attainable M o ↔ ∃ z : L → I → 𝕜,
      ∀ i t j, (z i ᵥ* M) (t,j) = if i = j then c t else 0 := by
  rw [attainable, Submodule.mem_map]
  constructor
  · rintro ⟨z,h,rfl⟩
    refine ⟨z, ?_⟩
    intro i t j
    exact sub_eq_zero.mp (congrFun (congrFun (LinearMap.mem_ker.mp h) i) (t,j))
  · rintro ⟨z,h⟩
    have e : scalars M o z = c := by
      funext t
      change (z o ᵥ* M) (t,o) = c t
      simpa using h o t o
    refine ⟨z, LinearMap.mem_ker.mpr ?_, e⟩
    funext i t
    change (z i ᵥ* M) t - (if i = t.2 then scalars M o z t.1 else 0) = 0
    rw [e]
    exact sub_eq_zero.mpr (h i t.1 t.2)

omit [Fintype T] in
theorem residual_ker :
    (residual M o).ker ⊓ (scalars M o).ker = (rows M).ker := by
  ext z
  simp only [Submodule.mem_inf, LinearMap.mem_ker]
  constructor
  · rintro ⟨h,e⟩
    funext i t
    have g := sub_eq_zero.mp (congrFun (congrFun h i) t)
    change rows M z i t = if i = t.2 then scalars M o z t.1 else 0 at g
    simpa [e] using g
  · intro h
    have e : scalars M o z = 0 := funext fun t => congrFun (congrFun h o) (t,o)
    refine ⟨?_,e⟩
    funext i t
    change rows M z i t - (if i = t.2 then scalars M o z t.1 else 0) = 0
    simp [h,e]

theorem general_dimension [Fintype L] :
    finrank 𝕜 (attainable M o) + finrank 𝕜 (residual M o).range =
      Fintype.card L * M.rank := by
  have h := map_nullity (residual M o) (scalars M o)
  rw [residual_ker] at h
  have s := (residual M o).finrank_range_add_finrank_ker
  have t := (rows M).finrank_range_add_finrank_ker
  rw [(independentRows M).finrank_eq, finrank_pi_fintype] at t
  simp only [row_rank, Finset.sum_const, Finset.card_univ, smul_eq_mul] at t
  unfold attainable
  omega

theorem general_rank_test [Fintype L] :
    (∃ c ∈ attainable M o, c ≠ 0) ↔
      finrank 𝕜 (residual M o).range < Fintype.card L * M.rank := by
  rw [← Submodule.ne_bot_iff, ne_eq, ← Submodule.finrank_eq_zero]
  have h := general_dimension M o
  omega

theorem general_bound [Fintype L] :
    finrank 𝕜 (residual M o).range + Fintype.card T ≤
      Fintype.card L ^ 2 * Fintype.card T := by
  let f : (L → T × L → 𝕜) →ₗ[𝕜] (T → 𝕜) :=
    { toFun := fun z t => z o (t,o)
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have full : f.range = ⊤ := by
    apply LinearMap.range_eq_top.mpr
    intro c
    exact ⟨fun _ t => c t.1, rfl⟩
  have le : (residual M o).range ≤ f.ker := by
    rintro _ ⟨z,rfl⟩
    apply LinearMap.mem_ker.mpr
    funext t
    change rows M z o (t,o) - (if o = o then rows M z o (t,o) else 0) = 0
    simp
  have eq := f.finrank_range_add_finrank_ker
  rw [full, finrank_top, finrank_pi, finrank_pi_fintype] at eq
  have size : (∑ _ : L, finrank 𝕜 (T × L → 𝕜)) = Fintype.card L ^ 2 * Fintype.card T := by
    simp [Fintype.card_prod]
    ring
  rw [size] at eq
  have z := Submodule.finrank_mono le
  omega

theorem general_forced [Fintype L]
    (h : Fintype.card L ^ 2 * Fintype.card T < Fintype.card L * M.rank + Fintype.card T) :
    ∃ c ∈ attainable M o, c ≠ 0 := by
  rw [general_rank_test]
  have bound := general_bound M o
  omega

end Cut480

#print axioms Cut480.row_rank
#print axioms Cut480.read_eq
#print axioms Cut480.ker_iff
#print axioms Cut480.rows_iff
#print axioms Cut480.lists_iff
#print axioms Cut480.both_ker
#print axioms Cut480.both_rank
#print axioms Cut480.map_nullity
#print axioms Cut480.dimension
#print axioms Cut480.dimension_difference
#print axioms Cut480.works_iff
#print axioms Cut480.rank_test
#print axioms Cut480.bound
#print axioms Cut480.forced
#print axioms Cut480.unrestricted
#print axioms Cut480.at_thirteen
#print axioms Cut480.at_fourteen
#print axioms Cut480.all_inputs
#print axioms Cut480.extra_ker
#print axioms Cut480.age_test
#print axioms Cut480.avoid_zeros
#print axioms Cut480.every_age
#print axioms Cut480.attainable_iff
#print axioms Cut480.residual_ker
#print axioms Cut480.general_dimension
#print axioms Cut480.general_rank_test
#print axioms Cut480.general_bound
#print axioms Cut480.general_forced
