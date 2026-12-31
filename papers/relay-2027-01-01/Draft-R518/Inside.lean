import Base510
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Fintype.Card
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Module.NatInt
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open Module Filter Topology
namespace Inside514
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- A comparison model before positive definiteness has been derived. -/
structure Candidate (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  C : Set V
  t : V →ₗ[ℝ] ℝ
  j : V →ₗ[ℝ] V →ₗ[ℝ] V
  zero : (0 : V) ∈ C
  add : ∀ {x y}, x ∈ C → y ∈ C → x + y ∈ C
  scale : ∀ {a : ℝ} {x}, 0 ≤ a → x ∈ C → a • x ∈ C
  closed : IsClosed C
  gen : ∀ z, ∃ x ∈ C, ∃ y ∈ C, z = x - y
  weight : ∀ {x}, x ∈ C → 0 ≤ t x
  symm : ∀ x y, j x y = j y x
  strict : ∀ x ∈ C, x ≠ 0 → 0 < t x
  self : ∀ x ∈ C, x ≠ 0 → 0 < t (j x x)
  tangent : ∀ z : V, t z = 0 → 0 ≤ t (j z z)
  visible : ∀ z : V, t z = 0 → (∀ y : V, t (j z y) = 0) → z = 0
  inv : ∀ x y z, t (j (j x y) z) = t (j x (j y z))
  split : ∀ x ∈ C, ∃ r : ℝ, r • x + j x x ∈ C ∧ r • x - j x x ∈ C

namespace Candidate
variable (R : Candidate V)
def dom (x v : V) : Prop := ∃ a : ℝ, 0 < a ∧ a • x - v ∈ R.C

theorem domAdd {x u v : V} (hu : R.dom x u) (hv : R.dom x v) : R.dom x (u+v) := by
  obtain ⟨a,ha,h⟩ := hu
  obtain ⟨b,hb,k⟩ := hv
  refine ⟨a+b, add_pos ha hb, ?_⟩
  rw [show (a+b) • x - (u+v) = (a • x-u)+(b • x-v) by module]
  exact R.add h k

theorem domScale {x v : V} {a : ℝ} (ha : 0 < a) (hv : R.dom x v) : R.dom x (a • v) := by
  obtain ⟨b,hb,h⟩ := hv
  refine ⟨a*b,mul_pos ha hb,?_⟩
  rw [mul_smul, ← smul_sub]
  exact R.scale ha.le h

theorem domTrans {x y v : V} (hy : R.dom x y) (hv : R.dom y v) : R.dom x v := by
  obtain ⟨b,hb,k⟩ := hv
  obtain ⟨a,ha,h⟩ := R.domScale hb hy
  exact ⟨a,ha,by rw [← sub_add_sub_cancel (a • x) (b • y) v]; exact R.add h k⟩

/-- Directions dominated in both signs by a multiple of x. -/
def part (x : V) (hx : x ∈ R.C) : Submodule ℝ V where
  carrier := {v | R.dom x v ∧ R.dom x (-v)}
  zero_mem' := by
    have h : R.dom x 0 := ⟨1,one_pos, by simpa using hx⟩
    exact ⟨h,by simpa using h⟩
  add_mem' := by
    intro u v hu hv
    exact ⟨R.domAdd hu.1 hv.1, by rw [neg_add]; exact R.domAdd hu.2 hv.2⟩
  smul_mem' := by
    intro a v hv
    change R.dom x (a • v) ∧ R.dom x (-(a • v))
    rcases lt_trichotomy a 0 with ha|ha|ha
    · exact ⟨by simpa using R.domScale (neg_pos.mpr ha) hv.2,
        by simpa using R.domScale (neg_pos.mpr ha) hv.1⟩
    · have h : R.dom x 0 := ⟨1,one_pos, by simpa using hx⟩
      simpa [ha] using h
    · exact ⟨R.domScale ha hv.1, by rw [← smul_neg]; exact R.domScale ha hv.2⟩

theorem ofDom {x v : V} (hx : x ∈ R.C) (hv : v ∈ R.C) (h : R.dom x v) :
    v ∈ R.part x hx :=
  ⟨h,1,one_pos,by simpa using R.add hx hv⟩

theorem own {x : V} (hx : x ∈ R.C) : x ∈ R.part x hx :=
  R.ofDom hx hx ⟨1,one_pos,by simpa using R.zero⟩

theorem smaller {x y : V} (hx : x ∈ R.C) (hy : y ∈ R.C) (h : y ∈ R.part x hx) :
    R.part y hy ≤ R.part x hx := by
  intro z hz
  exact ⟨R.domTrans h.1 hz.1,R.domTrans h.1 hz.2⟩

theorem sqPos {x z : V} (hx : x ∈ R.C) (hz : z ∈ R.C) (m : z ∈ R.part x hx) :
    R.j z z ∈ R.part x hx := by
  obtain ⟨r,p,q⟩ := R.split z hz
  obtain ⟨a,ha,h⟩ := ((R.part x hx).smul_mem r m).1
  constructor
  · exact ⟨a,ha,by rw [← sub_add_sub_cancel (a • x) (r • z) (R.j z z)]; exact R.add h q⟩
  · refine ⟨a,ha,?_⟩
    rw [← sub_add_sub_cancel (a • x) (r • z) (-(R.j z z)),sub_neg_eq_add]
    exact R.add h p

theorem sq {x z : V} (hx : x ∈ R.C) (m : z ∈ R.part x hx) :
    R.j z z ∈ R.part x hx := by
  obtain ⟨a,ha,h⟩ := m.1
  let u := a • x
  let w := u-z
  have hu : u ∈ R.C := R.scale ha.le hx
  have mu := (R.part x hx).smul_mem a (R.own hx)
  have mw : w ∈ R.part x hx := sub_mem mu m
  have e : R.j z z = (2:ℝ) • (R.j u u + R.j w w) - R.j (u+w) (u+w) := by
    calc
      _ = R.j (u-w) (u-w) := by rw [show u-w=z by unfold w; module]
      _ = _ := by simp only [map_add,map_sub,LinearMap.add_apply,LinearMap.sub_apply]; module
  rw [e]
  exact sub_mem ((R.part x hx).smul_mem _ (add_mem (R.sqPos hx hu mu) (R.sqPos hx h mw)))
    (R.sqPos hx (R.add hu h) (add_mem mu mw))

theorem prod {x : V} (hx : x ∈ R.C) (u : V) (hu : u ∈ R.part x hx)
    (v : V) (hv : v ∈ R.part x hx) : R.j u v ∈ R.part x hx := by
  have e : R.j u v = (1/2:ℝ) • (R.j (u+v) (u+v)-R.j u u-R.j v v) := by
    simp only [map_add,LinearMap.add_apply,R.symm v u]
    module
  rw [e]
  exact (R.part x hx).smul_mem _ (sub_mem (sub_mem (R.sq hx (add_mem hu hv))
    (R.sq hx hu)) (R.sq hx hv))


variable [FiniteDimensional ℝ V]

theorem fullRecord : ∃ x : V, ∃ hx : x ∈ R.C, R.part x hx = ⊤ := by
  let D : Set ℕ := {n | ∃ x : V, ∃ hx : x ∈ R.C, finrank ℝ (R.part x hx) = n}
  have ne : D.Nonempty := ⟨_, 0, R.zero, rfl⟩
  have bd : BddAbove D := by
    refine ⟨finrank ℝ V, ?_⟩
    rintro n ⟨x, hx, rfl⟩
    exact Submodule.finrank_le _
  obtain ⟨x, hx, hd⟩ := Nat.sSup_mem ne bd
  have all (y : V) (hy : y ∈ R.C) : y ∈ R.part x hx := by
    have hxy := R.add hx hy
    have mx : x ∈ R.part (x + y) hxy :=
      R.ofDom hxy hx ⟨1, one_pos, by simpa using hy⟩
    have bound : finrank ℝ (R.part (x + y) hxy) ≤ finrank ℝ (R.part x hx) := by
      rw [hd]
      exact le_csSup bd ⟨x + y, hxy, rfl⟩
    rw [Submodule.eq_of_le_of_finrank_le (R.smaller hxy hx mx) bound]
    exact R.ofDom hxy hy ⟨1, one_pos, by simpa using hx⟩
  refine ⟨x, hx, top_unique ?_⟩
  intro z _
  obtain ⟨a, ha, b, hb, rfl⟩ := R.gen z
  exact sub_mem (all a ha) (all b hb)


omit [FiniteDimensional ℝ V] in
theorem nullTangent {u v : V} (hu : R.t u = 0) (hv : R.t v = 0)
    (h : R.t (R.j u u) = 0) : R.t (R.j u v) = 0 := by
  let a := R.t (R.j u v)
  let b := R.t (R.j v v)
  have pos := R.tangent ((b+1) • u - (2*a) • v) (by simp [hu,hv])
  simp only [map_sub,map_smul,LinearMap.smul_apply,LinearMap.sub_apply,smul_eq_mul,
    h,R.symm v u] at pos
  change 0 ≤ (b+1) * ((b+1)*0 - 2*a*a) - 2*a*((b+1)*a - 2*a*b) at pos
  change a = 0
  nlinarith only [pos]

omit [FiniteDimensional ℝ V] in
theorem separate {x : V} (hx : x ∈ R.C) (nx : x ≠ 0)
    {v : V} (hv : v ∈ R.part x hx) (t0 : R.t v = 0)
    (h : ∀ y ∈ R.part x hx, R.t (R.j v y) = 0) : v = 0 := by
  apply R.visible v t0
  intro z
  have eq := R.nullTangent t0 (v := R.t x • z - R.t z • x)
    (by simp only [map_sub,map_smul,smul_eq_mul]; ring) (h v hv)
  rw [map_sub,map_smul,map_smul,map_sub,map_smul,map_smul,h x (R.own hx),
    smul_eq_mul,smul_eq_mul,mul_zero,sub_zero] at eq
  exact (mul_eq_zero.mp eq).resolve_left (R.strict x hx nx).ne'


omit [FiniteDimensional ℝ V] in
theorem rayBound (x d : V) (hn : -d ∉ R.C) :
    BddAbove {a : ℝ | x - a • d ∈ R.C} := by
  by_contra h
  let A := {a : ℝ | x - a • d ∈ R.C}
  have freq : ∃ᶠ a in atTop, a ∈ A := by
    rw [frequently_atTop]
    intro a
    by_contra! bad
    exact h ⟨a,fun b hb => le_of_not_ge (fun hh => bad b hh hb)⟩
  have lim : Tendsto (fun a : ℝ => a⁻¹ • x - d) atTop (𝓝 (-d)) := by
    have aux : Tendsto (fun a : ℝ => a⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
    simpa using (aux.smul_const x).sub_const d
  apply hn
  apply R.closed.mem_of_frequently_of_tendsto _ lim
  apply (freq.and_eventually (eventually_gt_atTop (0 : ℝ))).mono
  rintro a ⟨ha,hp⟩
  have q := R.scale (inv_pos.mpr hp).le (show x - a • d ∈ R.C from ha)
  rwa [smul_sub, inv_smul_smul₀ hp.ne'] at q


omit [FiniteDimensional ℝ V] in
theorem endpoint {x d : V} (hx : x ∈ R.C) (hd : d ∈ R.part x hx) (hn : -d ∉ R.C) :
    ∃ s : ℝ, 0 < s ∧ ∃ hy : x - s • d ∈ R.C,
      R.part (x - s • d) hy < R.part x hx ∧ d ∉ R.part (x - s • d) hy := by
  let A := {a : ℝ | x - a • d ∈ R.C}
  have hc : IsClosed A := R.closed.preimage
    (continuous_const.sub (continuous_id.smul continuous_const))
  obtain ⟨a,ha,hm⟩ := hd.1
  have pos : a⁻¹ ∈ A := by
    have h' := R.scale (inv_pos.mpr ha).le hm
    rw [smul_sub,inv_smul_smul₀ ha.ne'] at h'
    exact h'
  have hb := R.rayBound x d hn
  let s := sSup A
  have hy : x - s • d ∈ R.C := hc.csSup_mem ⟨_,pos⟩ hb
  have no : d ∉ R.part _ hy := by
    intro h
    obtain ⟨b,hb',hm'⟩ := h.1
    have k : s + b⁻¹ ∈ A := by
      change x - (s+b⁻¹) • d ∈ R.C
      have h' := R.scale (inv_pos.mpr hb').le hm'
      rw [smul_sub,inv_smul_smul₀ hb'.ne'] at h'
      rwa [add_smul,← sub_sub]
    exact (not_lt_of_ge (le_csSup hb k)) (lt_add_of_pos_right s (inv_pos.mpr hb'))
  exact ⟨s, lt_of_lt_of_le (inv_pos.mpr ha) (le_csSup hb pos), hy,
    lt_of_le_not_ge (R.smaller hx hy (sub_mem (R.own hx) ((R.part x hx).smul_mem _ hd)))
      (fun h => no (h hd)), no⟩


omit [FiniteDimensional ℝ V] in
theorem positiveUnitForm {x e : V} (hx : x ∈ R.C) (nx : x ≠ 0)
    (he : e ∈ R.part x hx) (unit : ∀ a ∈ R.part x hx, R.j e a = a) (hp : 0 < R.t e)
    (a : V) (ha : a ∈ R.part x hx) (na : a ≠ 0) : 0 < R.t (R.j a a) := by
  by_contra! bad
  have low := R.tangent (R.t e • a - R.t a • e)
    (by simp only [map_sub,map_smul,smul_eq_mul];ring)
  simp only [map_sub,map_smul,LinearMap.smul_apply,LinearMap.sub_apply,
    smul_eq_mul,R.symm a e,unit _ ha,unit _ he] at low
  have z : R.t a = 0 := by
    by_contra hn
    have neg := mul_pos hp (sq_pos_of_ne_zero hn)
    have high := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg (R.t e)) bad
    linarith only [neg,high,low]
  apply na
  apply R.separate hx nx ha z
  intro b hb
  have aux := R.nullTangent z (v := R.t e • b - R.t b • e)
    (by simp only [map_sub,map_smul,smul_eq_mul];ring) (le_antisymm bad (R.tangent _ z))
  simp only [map_sub,map_smul,smul_eq_mul,R.symm a e,unit _ ha,z,
    mul_zero,sub_zero] at aux
  exact (mul_eq_zero.mp aux).resolve_left hp.ne'


/-- A failing face contains a direction of nonpositive square acting as
minus the identity or zero, in suitable units. -/
theorem direction {x : V} (hx : x ∈ R.C) (nx : x ≠ 0)
    (bad : ¬ ∀ a ∈ R.part x hx, a ≠ 0 → 0 < R.t (R.j a a)) :
    ∃ d ∈ R.part x hx, d ∉ R.C ∧ -d ∉ R.C ∧
      ∃ k : ℝ, 0 ≤ k ∧ ∀ a ∈ R.part x hx, R.j d a = -(k • a) := by
  let U := R.part x hx
  let g : U →ₗ[ℝ] Module.Dual ℝ U :=
    { toFun := fun z => (R.t.comp (R.j z.val)).comp U.subtype
      map_add' := by intro u v; ext a; simp
      map_smul' := by intro r u; ext a; simp }
  have outside (z : V) (nz : z ≠ 0) (q : R.t (R.j z z) ≤ 0) :
      z ∉ R.C ∧ -z ∉ R.C := by
    refine ⟨fun h => (R.self z h nz).not_ge q,fun h => ?_⟩
    have p := R.self (-z) h (neg_ne_zero.mpr nz)
    simp only [map_neg,LinearMap.neg_apply,neg_neg] at p
    exact p.not_ge q
  by_cases inj : Function.Injective g
  · have dim : finrank ℝ U = finrank ℝ (Module.Dual ℝ U) :=
      Subspace.dual_finrank_eq.symm
    have surj := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank dim).mp inj
    obtain ⟨e,he⟩ := surj (R.t.comp U.subtype)
    have unit (z : V) (hz : z ∈ U) : R.j e.val z = z := by
      let y : U := ⟨R.j e.val z,R.prod hx _ e.property _ hz⟩
      suffices y = (⟨z,hz⟩ : U) from congrArg Subtype.val this
      apply inj
      ext w
      change R.t (R.j (R.j e.val z) w.val) = R.t (R.j z w.val)
      rw [R.inv]
      exact DFunLike.congr_fun he ⟨R.j z w.val,R.prod hx _ hz _ w.property⟩
    have nz : e.val ≠ 0 := by
      intro h
      have a := unit x (R.own hx)
      rw [h,map_zero,LinearMap.zero_apply] at a
      exact nx a.symm
    have neg : R.t e.val ≤ 0 := le_of_not_gt (fun h =>
      bad (R.positiveUnitForm hx nx e.property unit h))
    have o := outside e.val nz (by rw [unit _ e.property]; exact neg)
    refine ⟨-e.val,neg_mem e.property,o.2,by simpa using o.1,1,one_pos.le,?_⟩
    intro a ha
    rw [map_neg,LinearMap.neg_apply,unit _ ha,one_smul]
  · unfold Function.Injective at inj
    push Not at inj
    obtain ⟨a,b,h,ne⟩ := inj
    let z : U := a-b
    have nz : z.val ≠ 0 := fun e => ne (sub_eq_zero.mp (Subtype.ext e : a-b = 0))
    have gz : g z = 0 := by rw [show z = a-b from rfl,map_sub,h,sub_self]
    have zero (v : V) (hv : v ∈ U) : R.t (R.j z.val v) = 0 :=
      DFunLike.congr_fun gz (⟨v,hv⟩ : U)
    have o := outside z.val nz (zero _ z.property).le
    refine ⟨z.val,z.property,o.1,o.2,0,le_rfl,?_⟩
    intro v hv
    rw [zero_smul,neg_zero]
    apply R.separate hx nx (R.prod hx _ z.property _ hv) (zero _ hv)
    intro w hw
    rw [R.inv]
    exact zero _ (R.prod hx _ hv _ hw)

end Candidate
end Inside514
namespace Inside514

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]

/-- A record whose face spans the whole space pairs strictly positively
with the square of every nonzero direction. -/
theorem faithful (R : Inside510.Records V) (x : V) (hx : x ∈ R.C)
    (top : ∀ z : V, z ∈ R.part x hx) (a : V) (ha : a ≠ 0) :
    0 < R.t (R.j (R.j x a) a) := by
  let l := R.t.comp (R.j (R.j a a))
  have hl (p : V) (hp : R.j p p = p) : 0 ≤ l p := by
    change 0 ≤ R.t (R.j (R.j a a) p)
    rw [R.symm]
    exact R.idempotentSquare hp a
  obtain ⟨e, he, _, unit⟩ := Inside510.faceUnit R.j R.t R.symm R.pos R.inv
    (R.part x hx) (R.prod hx) ⟨a, top a, ha⟩
  have strict : 0 < l e := by
    change 0 < R.t (R.j (R.j a a) e)
    rw [R.symm, unit _ (top _)]
    exact R.pos a ha
  obtain ⟨r, hr, hdom⟩ := he.1
  have h := R.fromIdempotents l hl _ hdom
  rw [map_sub, map_smul, smul_eq_mul] at h
  have good : 0 < l x := by
    by_contra! hle
    exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos hr.le hle))
      (lt_of_lt_of_le strict (sub_nonneg.mp h))
  rw [R.inv, R.symm x]
  exact good

end Inside514
namespace Inside514.Cut

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (j : V →ₗ[ℝ] V →ₗ[ℝ] V)

/-- A nonnegative scalar shift preserves strict positivity of the tested form. -/
theorem shiftInj (t : V →ₗ[ℝ] ℝ) (Z : Submodule ℝ V) (y z : V) (c : ℝ)
    (shift : ∀ a ∈ Z, j y a = j z a + c • a)
    (pos : ∀ a ∈ Z, a ≠ 0 → 0 < t (j (j z a) a))
    (sq : ∀ a ∈ Z, a ≠ 0 → 0 < t (j a a)) (hc : 0 ≤ c) :
    Set.InjOn (j y) Z := by
  intro a ha b hb eq
  have hd := Z.sub_mem ha hb
  by_contra hn
  have ne := sub_ne_zero.mpr hn
  have hpos := add_pos_of_pos_of_nonneg (pos _ hd ne) (mul_nonneg hc (sq _ hd ne).le)
  have hz : j y (a - b) = 0 := by rw [map_sub, eq, sub_self]
  have ht : t (j (j y (a - b)) (a - b)) = 0 := by
    rw [hz, map_zero, LinearMap.zero_apply, map_zero]
  rw [shift _ hd, map_add j, LinearMap.add_apply, map_smul j, LinearMap.smul_apply,
    map_add, map_smul, smul_eq_mul] at ht
  exact hpos.ne' ht

variable [FiniteDimensional ℝ V]

/-- Injectivity on Z lifts membership of the product in Y back to the input.
The product condition is necessary, as well as sufficient. -/
theorem memberIff (Y Z : Submodule ℝ V) (y z : V)
    (closedY : ∀ u ∈ Y, ∀ v ∈ Y, j u v ∈ Y)
    (hy : y ∈ Y) (hz : z ∈ Z)
    (stable : ∀ a ∈ Z, j y a ∈ Z) (inj : Set.InjOn (j y) Z) :
    z ∈ Y ↔ j y z ∈ Y := by
  refine ⟨closedY y hy z, ?_⟩
  intro meet
  let W := Y ⊓ Z
  have stays : ∀ a ∈ W, j y a ∈ W :=
    fun a ha => ⟨closedY y hy a ha.1, stable a ha.2⟩
  have restricted : Set.InjOn (j y) W := fun _ ha _ hb => inj ha.2 hb.2
  have onto : Set.SurjOn (j y) W W :=
    (LinearMap.injOn_iff_surjOn stays).mp restricted
  have common : j y z ∈ W := ⟨meet, stable z hz⟩
  obtain ⟨w, hw, heq⟩ := onto common
  exact (inj hw.2 hz heq) ▸ hw.1

/-- The other half of mutual preservation supplies the missing product. -/
theorem mutualCut (Y Z : Submodule ℝ V) (y z : V)
    (symm : ∀ u v, j u v = j v u)
    (closedY : ∀ u ∈ Y, ∀ v ∈ Y, j u v ∈ Y)
    (hy : y ∈ Y) (hz : z ∈ Z)
    (stable : ∀ a ∈ Z, j y a ∈ Z) (inj : Set.InjOn (j y) Z)
    (other : ∀ a ∈ Y, j z a ∈ Y) : z ∈ Y :=
  (memberIff j Y Z y z closedY hy hz stable inj).mpr (by rw [symm]; exact other y hy)

/-- One shift identity on y suffices in place of mutual preservation. -/
theorem shiftCut (Y Z : Submodule ℝ V) (y z : V)
    (closedY : ∀ u ∈ Y, ∀ v ∈ Y, j u v ∈ Y)
    (hy : y ∈ Y) (hz : z ∈ Z)
    (stable : ∀ a ∈ Z, j y a ∈ Z) (inj : Set.InjOn (j y) Z)
    (c : ℝ) (cross : j y z = j y y - c • y) : z ∈ Y := by
  apply (memberIff j Y Z y z closedY hy hz stable inj).mpr
  rw [cross]
  exact Y.sub_mem (closedY y hy y hy) (Y.smul_mem c hy)

/-- With only one direction of preservation, even coordinatewise
multiplication on two real coordinates and a positive test give a counterexample. -/
theorem oneWayCounterexample :
    ∃ (m : (ℝ × ℝ) →ₗ[ℝ] (ℝ × ℝ) →ₗ[ℝ] (ℝ × ℝ)) (t : (ℝ × ℝ) →ₗ[ℝ] ℝ)
      (Y Z : Submodule ℝ (ℝ × ℝ)) (y z : ℝ × ℝ),
      (∀ u v, m u v = m v u) ∧
      (∀ u ∈ Y, ∀ v ∈ Y, m u v ∈ Y) ∧
      (∀ u ∈ Z, ∀ v ∈ Z, m u v ∈ Z) ∧
      y ∈ Y ∧ z ∈ Z ∧ (∀ a ∈ Z, m y a ∈ Z) ∧ Set.InjOn (m y) Z ∧
      (∀ a ∈ Z, m y a = m z a + (0 : ℝ) • a) ∧
      (∀ a ∈ Z, a ≠ 0 → 0 < t (m (m z a) a)) ∧
      (∀ a ∈ Z, a ≠ 0 → 0 < t (m a a)) ∧ z ∉ Y := by
  let Y : Submodule ℝ (ℝ × ℝ) :=
    { carrier := {a | a.1 = a.2}
      zero_mem' := rfl
      add_mem' := fun hu hv => congrArg₂ (· + ·) hu hv
      smul_mem' := fun r _ hu => congrArg (r • ·) hu }
  let Z : Submodule ℝ (ℝ × ℝ) :=
    { carrier := {a | a.2 = 0}
      zero_mem' := rfl
      add_mem' := by
        intro u v hu hv
        exact (congrArg₂ (· + ·) hu hv).trans (zero_add _)
      smul_mem' := by
        intro r u hu
        exact (congrArg (r • ·) hu).trans (smul_zero _) }
  let m := LinearMap.mul ℝ (ℝ × ℝ)
  let t := LinearMap.fst ℝ ℝ ℝ + LinearMap.snd ℝ ℝ ℝ
  let y : ℝ × ℝ := 1
  let z : ℝ × ℝ := (1,0)
  have left (a : ℝ × ℝ) : m y a = a := one_mul a
  have localZ (a : ℝ × ℝ) (ha : a ∈ Z) : m z a = a := by
    change a.2 = 0 at ha
    exact Prod.ext (one_mul _) ((zero_mul _).trans ha.symm)
  have pos (a : ℝ × ℝ) (ha : a ∈ Z) (ne : a ≠ 0) : 0 < t (m a a) := by
    change a.2 = 0 at ha
    have hn : a.1 ≠ 0 := fun h => ne (Prod.ext h ha)
    change 0 < a.1 * a.1 + a.2 * a.2
    rw [ha, zero_mul, add_zero]
    exact mul_self_pos.mpr hn
  refine ⟨m,t,Y,Z,y,z,fun u v => mul_comm u v, ?_, ?_, rfl, rfl, ?_, ?_, ?_, ?_, pos, ?_⟩
  · exact fun _ hu _ hv => congrArg₂ (· * ·) hu hv
  · exact fun _ hu _ hv => (congrArg₂ (· * ·) hu hv).trans (zero_mul _)
  · exact fun a ha => by rw [left]; exact ha
  · intro a _ b _ eq
    rwa [left, left] at eq
  · intro a ha
    rw [left, localZ a ha, zero_smul, add_zero]
  · intro a ha ne
    rw [localZ a ha]
    exact pos a ha ne
  · exact one_ne_zero

end Inside514.Cut

namespace Inside514
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
namespace Candidate
variable (R : Candidate V) [FiniteDimensional ℝ V]


/-- Apply the checked R510 result only within a face where the comparison
pairing is already positive definite, as supplied by induction. -/
theorem localStrict {x : V} (hx : x ∈ R.C)
    (pos : ∀ a ∈ R.part x hx, a ≠ 0 → 0 < R.t (R.j a a))
    (a : V) (ha : a ∈ R.part x hx) (na : a ≠ 0) :
    0 < R.t (R.j (R.j x a) a) := by
  let U := R.part x hx
  let j' : U →ₗ[ℝ] U →ₗ[ℝ] U :=
    { toFun := fun u => ((R.j u.val).comp U.subtype).codRestrict U
          (fun v => R.prod hx _ u.property _ v.property)
      map_add' := by
        intro u v
        apply LinearMap.ext
        intro w
        apply Subtype.ext
        change R.j (u.val+v.val) w.val = R.j u.val w.val + R.j v.val w.val
        rw [map_add,LinearMap.add_apply]
      map_smul' := by
        intro k v
        apply LinearMap.ext
        intro w
        apply Subtype.ext
        change R.j (k • v.val) w.val = k • R.j v.val w.val
        rw [map_smul,LinearMap.smul_apply] }
  let S : Inside510.Records U :=
    { C := {v | v.val ∈ R.C}
      t := R.t.comp U.subtype
      j := j'
      zero := R.zero
      add := fun hu hv => R.add hu hv
      scale := fun ht hv => R.scale ht hv
      closed := R.closed.preimage continuous_subtypeVal
      gen := by
        intro v
        obtain ⟨k,hk,h⟩ := v.property.1
        let b : U := ⟨k • x,U.smul_mem k (R.own hx)⟩
        exact ⟨b,R.scale hk.le hx,b-v,h,by rw [sub_sub_cancel]⟩
      weight := fun hv => R.weight hv
      symm := fun u v => Subtype.ext (R.symm u.val v.val)
      pos := fun v nv => pos v.val v.property (fun h => nv (Subtype.ext h))
      inv := fun u v w => R.inv u.val v.val w.val
      split := fun v hv => R.split v.val hv }
  let X : U := ⟨x,R.own hx⟩
  have top (z : U) : z ∈ S.part X (show X ∈ S.C from hx) := by
    obtain ⟨⟨k,hk,h⟩,⟨l,hl,g⟩⟩ := z.property
    exact ⟨⟨k,hk,h⟩,⟨l,hl,g⟩⟩
  exact faithful S X hx top ⟨a,ha⟩ (fun h => na (congrArg Subtype.val h))


/-- Positive signed differences and positive self-readings suffice. -/
theorem forcePositive (v : V) (nv : v ≠ 0) : 0 < R.t (R.j v v) := by
  obtain ⟨b,hb,top⟩ := R.fullRecord
  suffices ∀ n : ℕ, ∀ x : V, ∀ hx : x ∈ R.C, finrank ℝ (R.part x hx) = n →
      ∀ a ∈ R.part x hx, a ≠ 0 → 0 < R.t (R.j a a) from
    this _ b hb rfl v (by rw [top]; exact Submodule.mem_top) nv
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro x hx dim
    by_cases nx : x = 0
    · intro a ha na
      obtain ⟨k,_,m⟩ := ha.1
      obtain ⟨l,_,p⟩ := ha.2
      rw [nx,smul_zero,zero_sub] at m
      rw [nx,smul_zero,zero_sub,neg_neg] at p
      have h := R.weight m
      rw [map_neg] at h
      exact False.elim ((not_lt_of_ge (neg_nonneg.mp h)) (R.strict _ p na))
    by_contra bad
    obtain ⟨d,hd,od,nd,k,hk,action⟩ := R.direction hx nx bad
    obtain ⟨s,hs,hy,dy,miss⟩ := R.endpoint hx hd nd
    obtain ⟨r,hr,hz,dz,_⟩ := R.endpoint hx (neg_mem hd) (by simpa using od)
    let y := x - s • d
    let z := x - r • (-d)
    let Y := R.part y hy
    let Z := R.part z hz
    have drop := Submodule.finrank_lt_finrank_of_lt dz
    rw [dim] at drop
    have pos := ih _ drop _ hz rfl
    have shift (a : V) (ha : a ∈ R.part x hx) :
        R.j y a = R.j z a + ((s+r)*k) • a := by
      simp only [y,z,map_sub,map_smul,map_neg,LinearMap.sub_apply,LinearMap.smul_apply,
        LinearMap.neg_apply,action a ha]
      module
    have stable (a : V) (ha : a ∈ Z) : R.j y a ∈ Z := by
      rw [shift _ (dz.le ha)]
      exact Z.add_mem (R.prod hz _ (R.own hz) _ ha) (Z.smul_mem _ ha)
    have inj := Cut.shiftInj R.j R.t Z y z ((s+r)*k) (fun a ha => shift a (dz.le ha))
      (R.localStrict hz pos) pos (mul_nonneg (add_pos hs hr).le hk)
    have cross : R.j y z = R.j y y - ((s+r)*k) • y := by
      have eq := shift y (dy.le (R.own hy))
      rw [R.symm z y] at eq
      exact (eq_sub_iff_add_eq.mpr eq.symm)
    have hit := Cut.shiftCut R.j Y Z y z (R.prod hy) (R.own hy) (R.own hz)
      stable inj ((s+r)*k) cross
    have hd' : (s+r) • d ∈ Y := by
      rw [show (s+r) • d = z-y by unfold z y; module]
      exact Y.sub_mem hit (R.own hy)
    exact miss ((Y.smul_mem_iff (add_pos hs hr).ne').mp hd')

def records : Inside510.Records V where
  C := R.C
  j := R.j
  t := R.t
  zero := R.zero
  add := R.add
  scale := R.scale
  closed := R.closed
  gen := R.gen
  weight := R.weight
  symm := R.symm
  inv := R.inv
  split := R.split
  pos := R.forcePositive

theorem forcedJordan (x y : V) :
    R.j (R.j x x) (R.j x y) = R.j x (R.j (R.j x x) y) :=
  R.records.jordan x y


end Candidate

/-- A record model using tests on positive records. Here n is the average
return and j is the signed return. Observability means the linear space is
already quotiented by equality of all future comparison histories. -/
structure Device (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  C : Set V
  t : V →ₗ[ℝ] ℝ
  j : V →ₗ[ℝ] V →ₗ[ℝ] V
  n : V →ₗ[ℝ] V →ₗ[ℝ] V
  zero : (0 : V) ∈ C
  add : ∀ {x y}, x ∈ C → y ∈ C → x + y ∈ C
  scale : ∀ {a : ℝ} {x}, 0 ≤ a → x ∈ C → a • x ∈ C
  closed : IsClosed C
  gen : ∀ z, ∃ x ∈ C, ∃ y ∈ C, z = x - y
  strict : ∀ x ∈ C, x ≠ 0 → 0 < t x
  symm : ∀ x y, j x y = j y x
  flip : ∀ x y, n x y = n y x
  total : ∀ x y, t (n x y) = t x * t y
  branches : ∀ x ∈ C, ∀ y ∈ C, n x y + j x y ∈ C ∧ n x y - j x y ∈ C
  minimal : ∀ U : Submodule ℝ V, (∀ z ∈ U, t z = 0) →
    (∀ z ∈ U, ∀ y, j z y ∈ U) → (∀ z ∈ U, ∀ y, n z y ∈ U) → ∀ z ∈ U, z = 0
  self : ∀ x ∈ C, x ≠ 0 → 0 < t (j x x)
  distinguish : ∀ x ∈ C, ∀ y ∈ C, t x = t y →
    2 * t (j x y) ≤ t (j x x) + t (j y y)
  triples : ∀ x ∈ C, ∀ y ∈ C, ∀ z ∈ C, t (j (j x y) z) = t (j x (j y z))
  repeatTest : ∀ x ∈ C, ∀ y ∈ C,
    2 * t (j (n x y) x) = t y * t (j x x) + t x * t (j y x)

namespace Device
variable (D : Device V)

theorem across (x y z : V) : D.t (D.j (D.j x y) z) = D.t (D.j x (D.j y z)) := by
  obtain ⟨a,ha,b,hb,rfl⟩ := D.gen x
  obtain ⟨c,hc,d,hd,rfl⟩ := D.gen y
  obtain ⟨e,he,f,hf,rfl⟩ := D.gen z
  simp only [map_sub,LinearMap.sub_apply,D.triples _ ha _ hc _ he,D.triples _ ha _ hc _ hf,
    D.triples _ ha _ hd _ he,D.triples _ ha _ hd _ hf,D.triples _ hb _ hc _ he,
    D.triples _ hb _ hc _ hf,D.triples _ hb _ hd _ he,D.triples _ hb _ hd _ hf]

theorem tangent (v : V) (hv : D.t v = 0) : 0 ≤ D.t (D.j v v) := by
  obtain ⟨x,hx,y,hy,rfl⟩ := D.gen v
  rw [map_sub] at hv
  simp only [map_sub,LinearMap.sub_apply,D.symm y x]
  linarith only [D.distinguish _ hx _ hy (sub_eq_zero.mp hv)]


def cost (x y z : V) :=
  2 * D.t (D.j (D.n x y) z) - D.t y * D.t (D.j x z) - D.t x * D.t (D.j y z)

theorem costFlip (x y z : V) : D.cost x y z = D.cost y x z := by
  unfold cost
  rw [D.flip x y]
  ring

theorem costZero {x y : V} (hx : x ∈ D.C) (hy : y ∈ D.C) : D.cost x y x = 0 := by
  unfold cost
  linarith only [D.repeatTest x hx y hy]

theorem polarized {x y z : V} (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C) :
    D.cost x y z + D.cost z y x = 0 := by
  have a : D.cost (x+z) y (x+z) =
      D.cost x y x + D.cost z y z + (D.cost x y z + D.cost z y x) := by
    simp only [cost,map_add,LinearMap.add_apply]
    ring
  rw [D.costZero (D.add hx hz) hy,D.costZero hx hy,D.costZero hz hy] at a
  linarith only [a]

theorem testAll {x y z : V} (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C) :
    D.cost x y z = 0 := by
  have a := D.polarized hx hy hz
  have b := D.polarized hy hx hz
  have c := D.polarized hx hz hy
  rw [D.costFlip y x z,D.costFlip z x y] at b
  rw [D.costFlip y z x] at c
  linarith only [a,b,c]

theorem returnTable (x y z : V) : D.cost x y z = 0 := by
  have a (u v : V) (hu : u ∈ D.C) (hv : v ∈ D.C) (w : V) : D.cost u v w = 0 := by
    obtain ⟨p,hp,q,hq,rfl⟩ := D.gen w
    rw [show D.cost u v (p-q) = D.cost u v p - D.cost u v q by
      simp only [cost,map_sub];ring,D.testAll hu hv hp,D.testAll hu hv hq,sub_zero]
  have b (u : V) (hu : u ∈ D.C) (v : V) : D.cost u v z = 0 := by
    obtain ⟨p,hp,q,hq,rfl⟩ := D.gen v
    rw [show D.cost u (p-q) z = D.cost u p z - D.cost u q z by
      simp only [cost,map_sub,LinearMap.sub_apply];ring,a u p hu hp z,a u q hu hq z,sub_zero]
  obtain ⟨p,hp,q,hq,rfl⟩ := D.gen x
  rw [show D.cost (p-q) y z = D.cost p y z - D.cost q y z by
    simp only [cost,map_sub,LinearMap.sub_apply];ring,b p hp y,b q hq y,sub_zero]


theorem visible (v : V) (tv : D.t v = 0) (zero : ∀ y : V, D.t (D.j v y) = 0) :
    v = 0 := by
  let U : Submodule ℝ V :=
    { carrier := {x | D.t x = 0 ∧ ∀ y, D.t (D.j x y) = 0}
      zero_mem' := by simp
      add_mem' := by
        rintro x y ⟨tx,hx⟩ ⟨ty,hy⟩
        simp only [Set.mem_ofPred_eq,map_add,LinearMap.add_apply,tx,ty,hx,hy,add_zero,
          implies_true,and_self]
      smul_mem' := by
        rintro k x ⟨tx,hx⟩
        simp only [Set.mem_ofPred_eq,map_smul,LinearMap.smul_apply,tx,hx,smul_zero,
          implies_true,and_self] }
  refine D.minimal U (fun _ hx => hx.1) ?_ ?_ v ⟨tv,zero⟩
  · intro z hz y
    refine ⟨hz.2 y,?_⟩
    intro w
    rw [D.across,hz.2]
  · intro z hz y
    refine ⟨by rw [D.total,hz.1,zero_mul],?_⟩
    intro w
    have h := D.returnTable z y w
    rw [cost,hz.2,hz.1] at h
    linarith only [h]

theorem average (x y : V) :
    (2 : ℝ) • D.n x y = D.t y • x + D.t x • y := by
  apply sub_eq_zero.mp
  apply D.visible
  · simp only [map_sub,map_add,map_smul,smul_eq_mul,D.total]
    ring
  intro z
  simp only [map_sub,map_add,map_smul,LinearMap.sub_apply,LinearMap.add_apply,
    LinearMap.smul_apply,smul_eq_mul]
  have h := D.returnTable x y z
  unfold cost at h
  linarith only [h]

theorem identical (x : V) : D.n x x = D.t x • x := by
  calc
    _ = (1/2 : ℝ) • ((2 : ℝ) • D.n x x) := by module
    _ = _ := by rw [D.average];module

def candidate : Candidate V where
  C := D.C
  j := D.j
  t := D.t
  zero := D.zero
  add := D.add
  scale := D.scale
  closed := D.closed
  gen := D.gen
  weight := by
    intro x hx
    by_cases h : x = 0
    · simp [h]
    exact (D.strict x hx h).le
  symm := D.symm
  self := D.self
  tangent := D.tangent
  visible := D.visible
  strict := D.strict
  inv := D.across
  split := by
    intro x hx
    have h := D.branches _ hx _ hx
    rw [D.identical] at h
    exact ⟨D.t x,h⟩

variable [FiniteDimensional ℝ V]

theorem recordLaw :
    (∀ x y, (2 : ℝ) • D.n x y = D.t y • x + D.t x • y) ∧
    (∀ v : V, v ≠ 0 → 0 < D.t (D.j v v)) ∧
    (∀ x y, D.j (D.j x x) (D.j x y) = D.j x (D.j (D.j x x) y)) ∧
    (∀ x ∈ D.C, ∀ y ∈ D.C, 0 ≤ D.t (D.j x y)) ∧
    (∀ a : V, D.t a = 1 → ∃ w ∈ D.C, D.t w = 1 ∧ ∀ x ∈ D.C, D.t x = 1 →
      D.t (D.j w x) = D.t (D.j w w) ∧ (x ≠ w → D.t (D.j w w) < D.t (D.j x x))) := by
  refine ⟨D.average,D.candidate.forcePositive,D.candidate.forcedJordan,?_,D.candidate.records.neutral⟩
  intro x hx y hy
  exact D.candidate.records.overlap x hx y hy
end Device
end Inside514

namespace Inside514.Blind

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (K : Set V) (h : V → V) {ε : ℝ}
    (bounded : ∀ x ∈ K, ‖x‖ ≤ 1)
    (step : ∀ x ∈ K, x + h x ∈ K)
    (diag : ∀ x ∈ K, |inner ℝ (h x) x| ≤ ε)
    (pair : ∀ x ∈ K, ∀ y ∈ K, |inner ℝ (h x) y + inner ℝ (h y) x| ≤ 14 * ε)

include step diag pair

/-- Adjacent displacements retain almost the full squared length in their pairing. -/
theorem adjacent (x : V) (hx : x ∈ K) :
    ‖h x‖ ^ 2 - 16 * ε ≤ inner ℝ (h (x + h x)) (h x) := by
  have hy := step x hx
  have low := (abs_le.mp (diag _ hy)).1
  have high := (abs_le.mp (pair x hx _ hy)).2
  rw [inner_add_right] at low
  rw [inner_add_right, real_inner_self_eq_norm_sq] at high
  linarith only [low, high, (abs_le.mp (diag x hx)).1]

theorem displacement (x : V) (hx : x ∈ K) :
    ‖h x‖ ^ 2 - 32 * ε ≤ ‖h (x + h x)‖ ^ 2 := by
  have dist := sq_nonneg ‖h (x + h x) - h x‖
  rw [norm_sub_sq_real] at dist
  linarith only [dist, adjacent K h step diag pair x hx]

include bounded

/-- Induction restarts at the returned record. The initial squared norm
can be kept on the left, even for zero steps. -/
theorem orbitBudget (x : V) (hx : x ∈ K) (n : ℕ) :
    ‖x‖ ^ 2 + (n : ℝ) * ‖h x‖ ^ 2 ≤
      1 + 2 * n * ε + 16 * n * ((n : ℝ) - 1) * ε := by
  induction n generalizing x with
  | zero =>
    have hsq := pow_le_pow_left₀ (norm_nonneg x) (bounded x hx) 2
    simpa using hsq
  | succ n ih =>
    have next := ih _ (step x hx)
    have keep := mul_le_mul_of_nonneg_left (displacement K h step diag pair x hx)
      (Nat.cast_nonneg (α := ℝ) n)
    rw [norm_add_sq_real, real_inner_comm (h x) x] at next
    rw [Nat.cast_succ]
    linarith only [next, keep, (abs_le.mp (diag x hx)).1]

/-- Dimension-free bound for every natural orbit length. -/
theorem blindBound (x : V) (hx : x ∈ K) (n : ℕ) :
    (n : ℝ) * ‖h x‖ ^ 2 ≤
      1 + 2 * n * ε + 16 * n * ((n : ℝ) - 1) * ε := by
  linarith only [orbitBudget K h bounded step diag pair x hx n, sq_nonneg ‖x‖]

/-- At zero error any nonzero displacement would exhaust the unit budget. -/
theorem blindZero (zero : ε = 0) (x : V) (hx : x ∈ K) : h x = 0 := by
  by_contra ne
  have hp : 0 < ‖h x‖ ^ 2 := pow_pos (norm_pos_iff.mpr ne) 2
  obtain ⟨n, hn⟩ := exists_nat_gt (1 / ‖h x‖ ^ 2)
  have bound := blindBound K h bounded step diag pair x hx n
  rw [zero] at bound
  exact (not_lt_of_ge (show (n : ℝ) * ‖h x‖ ^ 2 ≤ 1 by simpa using bound))
    ((div_lt_iff₀ hp).mp hn)

end Inside514.Blind

namespace Inside514.Readings

/-- Three midpoint observations with their subtractions invert the six
permutations of the trilinear discrepancy. -/
theorem isolate (a b c u v w : ℝ)
    (p : a+b = u) (q : a+c = v) (r : b+c = w) :
    a = (u+v-w)/2 := by linarith only [p,q,r]

theorem bound (a b c ε : ℝ)
    (p : |a+b| ≤ 6*ε) (q : |a+c| ≤ 6*ε) (r : |b+c| ≤ 6*ε) :
    |a| ≤ 9*ε := by
  rw [abs_le] at p q r ⊢
  constructor <;> linarith

theorem repeatBound (a b c d ε : ℝ)
    (p : |a| ≤ ε) (q : |b| ≤ ε) (r : |c| ≤ ε) (s : |d| ≤ ε) :
    |4*a - 2*b - c - d| ≤ 8*ε := by
  rw [abs_le] at p q r s ⊢
  constructor <;> linarith

/-- The two orientations of a three-axis label have squared length b.
The overlap of the two specified positive records must be nonnegative. -/
theorem align {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (u v : V) (b : ℝ) (hu : ‖u‖ ^ 2 = b) (hv : ‖v‖ ^ 2 = b)
    (prob : 0 ≤ (inner ℝ u v - b)/8) : u = v := by
  apply sub_eq_zero.mp
  apply norm_eq_zero.mp
  have h : ‖u-v‖^2 ≤ 0 := by
    rw [norm_sub_sq_real, hu, hv]
    linarith
  exact sq_eq_zero_iff.mp (le_antisymm h (sq_nonneg _))

theorem alignError {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (u v : V) (b ε : ℝ) (hu : ‖u‖ ^ 2 = b) (hv : ‖v‖ ^ 2 = b)
    (prob : -ε ≤ (inner ℝ u v - b)/8) : ‖u-v‖^2 ≤ 16*ε := by
  rw [norm_sub_sq_real,hu,hv]
  linarith

theorem positiveEigenvalue (x m : ℝ) (eq : x*x = m*x) (nonneg : 0 ≤ m) :
    0 ≤ x := by
  rcases eq_or_ne x 0 with h|h
  · exact h.ge
  · exact (mul_right_cancel₀ h eq).symm ▸ nonneg

end Inside514.Readings

namespace Inside514.Frame

variable {ι V : Type*} [AddCommGroup V] [Module ℝ V]

/-- Fixing all but one summand lets the last index be exchanged.
The common vector then vanishes by a single sum of positive size. -/
theorem subsetZero (f : ι → V) (T : Finset ι) (k : ℕ)
    (positive : 1 ≤ k) (room : k < T.card)
    (vanish : ∀ S ⊆ T, S.card = k → ∑ i ∈ S, f i = 0) :
    ∀ i ∈ T, f i = 0 := by
  classical
  intro i hi
  have equal (j : ι) (hj : j ∈ T) : f j = f i := by
    by_cases same : j = i
    · exact congrArg f same
    have hj' := Finset.mem_erase.mpr ⟨same, hj⟩
    have enough : k - 1 ≤ ((T.erase i).erase j).card := by
      rw [Finset.card_erase_of_mem hj', Finset.card_erase_of_mem hi]
      omega
    obtain ⟨U, hU, size⟩ := Finset.exists_subset_card_eq enough
    have sub : U ⊆ T := fun _ h => Finset.mem_of_mem_erase (Finset.mem_of_mem_erase (hU h))
    have ui : i ∉ U := fun h => Finset.notMem_erase i T (Finset.mem_of_mem_erase (hU h))
    have uj : j ∉ U := fun h => Finset.notMem_erase j (T.erase i) (hU h)
    have vi := vanish (insert i U) (Finset.insert_subset hi sub)
      (by rw [Finset.card_insert_of_notMem ui]; omega)
    have vj := vanish (insert j U) (Finset.insert_subset hj sub)
      (by rw [Finset.card_insert_of_notMem uj]; omega)
    rw [Finset.sum_insert ui] at vi
    rw [Finset.sum_insert uj] at vj
    exact add_right_cancel (vj.trans vi.symm)
  obtain ⟨S, sub, size⟩ := Finset.exists_subset_card_eq room.le
  have zero := vanish S sub size
  rw [Finset.sum_congr rfl (fun j hj => equal j (sub hj)), Finset.sum_const, size,
    ← Nat.cast_smul_eq_nsmul ℝ] at zero
  have hk : (k : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  have cancel := congrArg (fun v : V => (k : ℝ)⁻¹ • v) zero
  simpa only [smul_smul, inv_mul_cancel₀ hk, one_smul, smul_zero] using cancel

/-- Fix the columns first, then fix a single row. No symmetry of A is needed. -/
theorem disjointRectangles [Fintype ι] (A : ι → ι → V) (r c : ℕ)
    (rows : 1 ≤ r) (cols : 1 ≤ c) (room : r + c < Fintype.card ι)
    (vanish : ∀ P Q : Finset ι, P.card = r → Q.card = c → Disjoint P Q →
      ∑ i ∈ P, ∑ j ∈ Q, A i j = 0) :
    ∀ i j, i ≠ j → A i j = 0 := by
  classical
  intro i j ne
  have space : c < (Finset.univ.erase i).card := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ]
    omega
  apply subsetZero (A i) (Finset.univ.erase i) c cols space _ j
    (Finset.mem_erase.mpr ⟨ne.symm, Finset.mem_univ j⟩)
  intro Q sub size
  have outside : i ∈ Qᶜ := Finset.mem_compl.mpr fun h =>
    Finset.notMem_erase i Finset.univ (sub h)
  have remaining : r < Qᶜ.card := by rw [Finset.card_compl, size]; omega
  apply subsetZero (fun a => ∑ b ∈ Q, A a b) Qᶜ r rows remaining _ i outside
  intro P hp card
  exact vanish P Q card size (Finset.disjoint_left.mpr fun _ h => Finset.mem_compl.mp (hp h))

/-- In particular, two disjoint k-subsets determine every off-diagonal entry. -/
theorem disjointSquares [Fintype ι] (A : ι → ι → V) (k : ℕ)
    (positive : 1 ≤ k) (room : 2 * k < Fintype.card ι)
    (vanish : ∀ P Q : Finset ι, P.card = k → Q.card = k → Disjoint P Q →
      ∑ i ∈ P, ∑ j ∈ Q, A i j = 0) :
    ∀ i j, i ≠ j → A i j = 0 :=
  disjointRectangles A k k positive positive (by omega) vanish

end Inside514.Frame

#print axioms Inside514.Candidate.domAdd
#print axioms Inside514.Candidate.domScale
#print axioms Inside514.Candidate.domTrans
#print axioms Inside514.Candidate.ofDom
#print axioms Inside514.Candidate.own
#print axioms Inside514.Candidate.smaller
#print axioms Inside514.Candidate.sqPos
#print axioms Inside514.Candidate.sq
#print axioms Inside514.Candidate.prod
#print axioms Inside514.Candidate.fullRecord
#print axioms Inside514.Candidate.nullTangent
#print axioms Inside514.Candidate.separate
#print axioms Inside514.Candidate.rayBound
#print axioms Inside514.Candidate.endpoint
#print axioms Inside514.Candidate.positiveUnitForm
#print axioms Inside514.Candidate.direction
#print axioms Inside514.faithful
#print axioms Inside514.Cut.shiftInj
#print axioms Inside514.Cut.memberIff
#print axioms Inside514.Cut.mutualCut
#print axioms Inside514.Cut.shiftCut
#print axioms Inside514.Cut.oneWayCounterexample
#print axioms Inside514.Candidate.localStrict
#print axioms Inside514.Candidate.forcePositive
#print axioms Inside514.Candidate.forcedJordan
#print axioms Inside514.Device.across
#print axioms Inside514.Device.tangent
#print axioms Inside514.Device.costFlip
#print axioms Inside514.Device.costZero
#print axioms Inside514.Device.polarized
#print axioms Inside514.Device.testAll
#print axioms Inside514.Device.returnTable
#print axioms Inside514.Device.visible
#print axioms Inside514.Device.average
#print axioms Inside514.Device.identical
#print axioms Inside514.Device.recordLaw
#print axioms Inside514.Blind.adjacent
#print axioms Inside514.Blind.displacement
#print axioms Inside514.Blind.orbitBudget
#print axioms Inside514.Blind.blindBound
#print axioms Inside514.Blind.blindZero
#print axioms Inside514.Readings.isolate
#print axioms Inside514.Readings.bound
#print axioms Inside514.Readings.repeatBound
#print axioms Inside514.Readings.align
#print axioms Inside514.Readings.alignError
#print axioms Inside514.Readings.positiveEigenvalue
#print axioms Inside514.Frame.subsetZero
#print axioms Inside514.Frame.disjointRectangles
#print axioms Inside514.Frame.disjointSquares
