import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Tactic.Module

namespace Inside510

/-- On every nonzero product-closed subspace the restricted trace represents a unit. -/
theorem faceUnit {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] (j : V →ₗ[ℝ] V →ₗ[ℝ] V) (t : V →ₗ[ℝ] ℝ)
    (symm : ∀ x y, j x y = j y x)
    (pos : ∀ x : V, x ≠ 0 → 0 < t (j x x))
    (inv : ∀ x y z, t (j (j x y) z) = t (j x (j y z)))
    (U : Submodule ℝ V) (mul : ∀ x ∈ U, ∀ y ∈ U, j x y ∈ U)
    (nontriv : ∃ x ∈ U, x ≠ (0 : V)) :
    ∃ e ∈ U, 0 < t e ∧ ∀ x ∈ U, j e x = x := by
  let g : U →ₗ[ℝ] Module.Dual ℝ U :=
    { toFun := fun x => (t.comp (j x.val)).comp U.subtype
      map_add' := by
        intro x y
        ext z
        simp
      map_smul' := by
        intro r x
        ext z
        simp }
  have inj : Function.Injective g := by
    intro x y h
    by_contra hne
    have hd : (x - y : U).val ≠ 0 :=
      fun h0 => hne (sub_eq_zero.mp (Subtype.ext h0 : x - y = 0))
    have hp := pos _ hd
    change 0 < g (x - y) (x - y) at hp
    rw [map_sub g, h, sub_self, LinearMap.zero_apply] at hp
    exact (lt_irrefl _ hp)
  have dim : Module.finrank ℝ U = Module.finrank ℝ (Module.Dual ℝ U) :=
    Subspace.dual_finrank_eq.symm
  have surj : Function.Surjective g :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank dim).mp inj
  obtain ⟨e, he⟩ := surj (t.comp U.subtype)
  have unit (x : V) (hx : x ∈ U) : j e.val x = x := by
    let y : U := ⟨j e.val x, mul _ e.property _ hx⟩
    suffices y = (⟨x, hx⟩ : U) from congrArg Subtype.val this
    apply inj
    ext z
    change t (j (j e.val x) z.val) = t (j x z.val)
    rw [inv]
    exact DFunLike.congr_fun he ⟨j x z.val, mul _ hx _ z.property⟩
  refine ⟨e.val, e.property, ?_, unit⟩
  have ne : e.val ≠ 0 := by
    obtain ⟨x, hx, hn⟩ := nontriv
    intro hz
    have hu := unit x hx
    rw [symm, hz, map_zero] at hu
    exact hn hu.symm
  simpa only [unit _ e.property] using pos e.val ne

end Inside510

namespace Inside510

section Algebra

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable (j : V →ₗ[ℝ] V →ₗ[ℝ] V) (t : V →ₗ[ℝ] ℝ)

set_option maxHeartbeats 1200000 in
theorem fourthPair
    (symm : ∀ x y, j x y = j y x)
    (fourth : ∀ x : V, j (j x x) (j x x) = j x (j x (j x x)))
    (x y z : V) :
    4 * t (j (j (j x x) (j x y)) z) =
      t (j (j (j x (j x x)) y) z) + t (j (j x (j (j x x) y)) z) +
      2 * t (j (j x (j x (j x y))) z) := by
  let f (w : V) := t (j (j (j w w) (j w w)) z) - t (j (j w (j w (j w w))) z)
  have van : ∀ w : V, f w = 0 := by
    intro w
    dsimp [f]
    rw [fourth, sub_self]
  have pol :
      12 * (4 * t (j (j (j x x) (j x y)) z) -
        (t (j (j (j x (j x x)) y) z) + t (j (j x (j (j x x) y)) z) +
          2 * t (j (j x (j x (j x y))) z))) =
      8 * (f (x + y) - f (x - y)) - f (x + (2 : ℝ) • y) + f (x - (2 : ℝ) • y) := by
    simp only [f, map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, smul_eq_mul, symm y x, symm (j x y) (j x x),
      symm y (j x (j x x)), symm y (j x x)]
    ring
  rw [van, van, van, van] at pol
  linarith only [pol]

theorem jordanFromFourth [FiniteDimensional ℝ V]
    (symm : ∀ x y, j x y = j y x)
    (pos : ∀ x : V, x ≠ 0 → 0 < t (j x x))
    (inv : ∀ x y z, t (j (j x y) z) = t (j x (j y z)))
    (fourth : ∀ x : V, j (j x x) (j x x) = j x (j x (j x x)))
    (x y : V) : j (j x x) (j x y) = j x (j (j x x) y) := by
  have adj (a b d : V) : t (j (j a b) d) = t (j b (j a d)) := by
    rw [symm a b, inv]
  have first (a b : V) :
      t (j (j (j x x) (j x a)) b) = t (j (j x (j (j x x) b)) a) := by
    rw [adj, adj, symm a]
  have third (a b : V) :
      t (j (j (j x (j x x)) a) b) = t (j (j (j x (j x x)) b) a) := by
    rw [adj, symm a]
  have last (a b : V) :
      t (j (j x (j x (j x a))) b) = t (j (j x (j x (j x b))) a) := by
    rw [adj, adj, adj, symm a]
  have test (z : V) : t (j (j (j x x) (j x y)) z) = t (j (j x (j (j x x) y)) z) := by
    have left := fourthPair j t symm fourth x y z
    have right := fourthPair j t symm fourth x z y
    rw [first z y, third z y, ← first y z, last z y] at right
    linarith only [left, right]
  by_contra ne
  have bad := pos _ (sub_ne_zero.mpr ne)
  rw [map_sub j, LinearMap.sub_apply, map_sub t, test, sub_self] at bad
  exact (lt_irrefl _) bad

end Algebra

end Inside510

open Module
namespace Inside510

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- A finite comparison model. The split bounds only the signed return on identical inputs. -/
structure Records (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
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
  pos : ∀ x : V, x ≠ 0 → 0 < t (j x x)
  inv : ∀ x y z, t (j (j x y) z) = t (j x (j y z))
  split : ∀ x ∈ C, ∃ r : ℝ, r • x + j x x ∈ C ∧ r • x - j x x ∈ C

namespace Records
variable (R : Records V)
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

theorem descend {x e : V} (hx : x ∈ R.C) (he : e ∈ R.part x hx) (ht : 0 < R.t e) :
    ∃ s : ℝ, 0 ≤ s ∧ ∃ hy : x - s • e ∈ R.C, R.part (x - s • e) hy < R.part x hx := by
  let A := {a : ℝ | x - a • e ∈ R.C}
  have hc : IsClosed A := R.closed.preimage
    (continuous_const.sub (continuous_id.smul continuous_const))
  have ne : A.Nonempty := ⟨0,by change x - (0:ℝ) • e ∈ R.C; simpa using hx⟩
  have hb : BddAbove A := by
    refine ⟨R.t x / R.t e, ?_⟩
    intro a ha
    have h := R.weight (show x - a • e ∈ R.C from ha)
    rw [map_sub,map_smul,smul_eq_mul] at h
    exact (le_div_iff₀ ht).mpr (sub_nonneg.mp h)
  let s := sSup A
  have hy : x - s • e ∈ R.C := hc.csSup_mem ne hb
  refine ⟨s,le_csSup hb (show (0:ℝ) ∈ A from by
    change x - (0:ℝ) • e ∈ R.C; simpa using hx),hy,lt_of_le_not_ge (R.smaller hx hy
    (sub_mem (R.own hx) ((R.part x hx).smul_mem s he))) ?_⟩
  intro h
  obtain ⟨a,ha,hm⟩ := (h he).1
  have k : s + a⁻¹ ∈ A := by
    change x - (s+a⁻¹) • e ∈ R.C
    have h' := R.scale (inv_pos.mpr ha).le hm
    rw [smul_sub,inv_smul_smul₀ ha.ne'] at h'
    rwa [add_smul,← sub_sub]
  exact (not_lt_of_ge (le_csSup hb k)) (lt_add_of_pos_right s (inv_pos.mpr ha))

def defect (x : V) : V := R.j (R.j x x) (R.j x x) - R.j x (R.j x (R.j x x))

set_option maxHeartbeats 1300000 in
theorem shift {x e : V} (hx : x ∈ R.C) (he : e ∈ R.part x hx)
    (unit : ∀ z ∈ R.part x hx, R.j e z = z) (s : ℝ) :
    R.defect (x - s • e) = R.defect x := by
  have hu := unit x (R.own hx)
  have h₂ := R.sq hx (R.own hx)
  have h₃ := R.prod hx x (R.own hx) _ h₂
  simp only [defect,map_sub,map_smul,LinearMap.sub_apply,LinearMap.smul_apply,
    R.symm x e, R.symm (R.j x x) e, R.symm (R.j x x) x, hu,
    unit e he, unit _ h₂, unit _ h₃]
  module

variable [FiniteDimensional ℝ V]

theorem onCone (x : V) (hx : x ∈ R.C) : R.defect x = 0 := by
  suffices ∀ n : ℕ, ∀ z : V, ∀ hz : z ∈ R.C, finrank ℝ (R.part z hz) = n →
      R.defect z = 0 from this _ x hx rfl
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro z hz hd
    by_cases h : z = 0
    · simp [defect,h]
    obtain ⟨e,he,ht,unit⟩ := faceUnit R.j R.t R.symm R.pos R.inv
      (R.part z hz) (R.prod hz) ⟨z,R.own hz,h⟩
    obtain ⟨s,_,hy,lt⟩ := R.descend hz he ht
    have drop := Submodule.finrank_lt_finrank_of_lt lt
    rw [hd] at drop
    rw [← R.shift hz he unit s]
    exact ih _ drop _ hy rfl

set_option maxHeartbeats 3000000 in
theorem fourth (z : V) :
    R.j (R.j z z) (R.j z z) = R.j z (R.j z (R.j z z)) := by
  apply sub_eq_zero.mp
  change R.defect z = 0
  obtain ⟨x,hx,y,hy,rfl⟩ := R.gen z
  have formula : R.defect (x-y) = (4:ℝ) • R.defect x - (6:ℝ) • R.defect (x+y)
      + (4:ℝ) • R.defect (x+(2:ℝ) • y) - R.defect (x+(3:ℝ) • y)
      + (24:ℝ) • R.defect y := by
    simp only [defect,map_add,map_sub,map_smul,LinearMap.add_apply,LinearMap.sub_apply,
      LinearMap.smul_apply]
    module
  rw [formula, R.onCone x hx, R.onCone _ (R.add hx hy),
    R.onCone _ (R.add hx (R.scale (show (0:ℝ) ≤ 2 by norm_num) hy)),
    R.onCone _ (R.add hx (R.scale (show (0:ℝ) ≤ 3 by norm_num) hy)), R.onCone y hy]
  simp

theorem jordan (x y : V) :
    R.j (R.j x x) (R.j x y) = R.j x (R.j (R.j x x) y) :=
  jordanFromFourth R.j R.t R.symm R.pos R.inv R.fourth x y

theorem fromIdempotents (l : V →ₗ[ℝ] ℝ) (hl : ∀ p : V, R.j p p = p → 0 ≤ l p)
    (x : V) (hx : x ∈ R.C) : 0 ≤ l x := by
  suffices ∀ n : ℕ, ∀ z : V, ∀ hz : z ∈ R.C, finrank ℝ (R.part z hz) = n →
      0 ≤ l z from this _ x hx rfl
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro z hz hd
    by_cases h : z = 0
    · simp [h]
    obtain ⟨e,he,ht,unit⟩ := faceUnit R.j R.t R.symm R.pos R.inv
      (R.part z hz) (R.prod hz) ⟨z,R.own hz,h⟩
    obtain ⟨s,hs,hy,lt⟩ := R.descend hz he ht
    have drop := Submodule.finrank_lt_finrank_of_lt lt
    rw [hd] at drop
    have low := ih _ drop _ hy rfl
    rw [map_sub,map_smul,smul_eq_mul] at low
    exact le_trans (mul_nonneg hs (hl e (unit e he))) (sub_nonneg.mp low)

/-- Extract the term linear in x from the Jordan identity at p, applied to p. -/
theorem peirceCubic {p : V} (hp : R.j p p = p) (x : V) :
    (2 : ℝ) • R.j p (R.j p (R.j p x)) - (3 : ℝ) • R.j p (R.j p x) + R.j p x = 0 := by
  let f (a : V) := R.j (R.j a a) (R.j a p) - R.j a (R.j (R.j a a) p)
  have van (a : V) : f a = 0 := sub_eq_zero.mpr (R.jordan a p)
  calc
    _ = (1/2 : ℝ) • (f (p-x) - f (p+x)) + f x := by
      simp only [f, map_add, map_sub, LinearMap.add_apply, LinearMap.sub_apply,
        hp, R.symm x p, R.symm (R.j p x) p]
      module
    _ = 0 := by rw [van, van, van]; simp

/-- For an idempotent p the comparison against a square is nonnegative. -/
theorem idempotentSquare {p : V} (hp : R.j p p = p) (x : V) :
    0 ≤ R.t (R.j p (R.j x x)) := by
  let a := R.j p x
  let b := R.j p a
  have adj (u v : V) : R.t (R.j (R.j p u) v) = R.t (R.j u (R.j p v)) := by
    rw [R.symm p u, R.inv]
  have paired (z : V) :
      2 * R.t (R.j b (R.j p z)) - 3 * R.t (R.j a (R.j p z)) + R.t (R.j a z) = 0 := by
    have e := congrArg (fun v => R.t (R.j v z)) (R.peirceCubic hp x)
    simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, map_zero, LinearMap.zero_apply, smul_eq_mul] at e
    rw [adj (R.j p (R.j p x)) z, adj (R.j p x) z] at e
    exact e
  have nonneg (v : V) : 0 ≤ R.t (R.j v v) := by
    by_cases h : v = 0
    · simp [h]
    exact (R.pos v h).le
  have e₁ : 2 * R.t (R.j b a) - 3 * R.t (R.j a a) + R.t (R.j a x) = 0 := paired x
  have e₂ : 2 * R.t (R.j b b) - 3 * R.t (R.j a b) + R.t (R.j a a) = 0 := paired a
  rw [R.symm b a] at e₁
  rw [← R.inv]
  change 0 ≤ R.t (R.j a x)
  calc
    _ ≤ R.t (R.j a a) + 4 * R.t (R.j (a-b) (a-b)) :=
      add_nonneg (nonneg a) (mul_nonneg (by norm_num) (nonneg (a-b)))
    _ = _ := by
      simp only [map_sub, LinearMap.sub_apply, R.symm b a]
      linarith only [e₁, e₂]

/-- A record with a maximal-dimensional part already dominates every positive record. -/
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

/-- Minimize the amount of a full record needed to make the unit positive.
If a positive amount were necessary, the complementary idempotent would
have negative overlap with that record. -/
theorem positiveUnit {e : V} (unit : ∀ x, R.j e x = x)
    (nonneg : ∀ d : V, R.j d d = d → ∀ x ∈ R.C, 0 ≤ R.t (R.j d x))
    (x : V) (hx : x ∈ R.C) (full : R.part x hx = ⊤) : e ∈ R.C := by
  by_contra he
  let A := {a : ℝ | a • x + e ∈ R.C}
  have hc : IsClosed A := R.closed.preimage
    ((continuous_id.smul continuous_const).add continuous_const)
  have ne : A.Nonempty := by
    have hm : e ∈ R.part x hx := by rw [full]; exact Submodule.mem_top
    obtain ⟨a, _, ha⟩ := hm.2
    exact ⟨a, by change a • x + e ∈ R.C; rwa [sub_neg_eq_add] at ha⟩
  have hp : ∀ a ∈ A, 0 < a := by
    intro a ha
    by_contra! h
    have k := R.add (R.scale (neg_nonneg.mpr h) hx) (show a • x + e ∈ R.C from ha)
    exact he (by simpa using k)
  have hb : BddBelow A := ⟨0,fun a ha => (hp a ha).le⟩
  let s := sInf A
  have hy : s • x + e ∈ R.C := hc.csInf_mem ne hb
  have hs : 0 < s := hp _ hy
  have outside : e ∉ R.part (s • x + e) hy := by
    intro hm
    have hxm := (R.part _ hy).smul_mem s⁻¹ (sub_mem (R.own hy) hm)
    rw [add_sub_cancel_right, inv_smul_smul₀ hs.ne'] at hxm
    obtain ⟨a, ha, h⟩ := hxm.1
    have k : s - a⁻¹ ∈ A := by
      change (s - a⁻¹) • x + e ∈ R.C
      have h' := R.scale (inv_pos.mpr ha).le h
      rw [smul_sub, inv_smul_smul₀ ha.ne'] at h'
      rw [sub_smul, sub_add_eq_add_sub]
      exact h'
    exact (not_lt_of_ge (csInf_le hb k)) (sub_lt_self s (inv_pos.mpr ha))
  have subunit : ∃ f ∈ R.part _ hy, ∀ z ∈ R.part _ hy, R.j f z = z := by
    by_cases h : ∃ z ∈ R.part _ hy, z ≠ (0 : V)
    · obtain ⟨f, hf, _, u⟩ := faceUnit R.j R.t R.symm R.pos R.inv
        (R.part _ hy) (R.prod hy) h
      exact ⟨f, hf, u⟩
    · refine ⟨0, (R.part _ hy).zero_mem, ?_⟩
      intro z hz
      have hz0 : z = 0 := by by_contra hn; exact h ⟨z, hz, hn⟩
      rw [hz0, map_zero]
  obtain ⟨f, hf, u⟩ := subunit
  let d := e - f
  have hd : d ≠ 0 := sub_ne_zero.mpr (fun h => outside (h.symm ▸ hf))
  have kill (z : V) (hz : z ∈ R.part _ hy) : R.j d z = 0 := by
    simp only [d, map_sub R.j, LinearMap.sub_apply, unit, u _ hz, sub_self]
  have right : R.j d e = d := by rw [R.symm, unit]
  have idemp : R.j d d = d := by
    calc
      R.j d d = R.j d e - R.j d f := map_sub (R.j d) e f
      _ = d := by rw [right, kill _ hf, sub_zero]
  have pos := R.pos d hd
  rw [idemp] at pos
  have hz := congrArg R.t (kill _ (R.own hy))
  rw [map_add, map_smul, right, map_add, map_smul, smul_eq_mul, map_zero] at hz
  exact (add_pos_of_nonneg_of_pos (mul_nonneg hs.le (nonneg d idemp x hx)) pos).ne' hz

theorem idemPositive (p : V) (hp : R.j p p = p) (x : V) (hx : x ∈ R.C) :
    0 ≤ R.t (R.j p x) := by
  apply R.fromIdempotents (R.t.comp (R.j p)) _ x hx
  intro q hq
  simpa only [hq,LinearMap.comp_apply] using R.idempotentSquare hp q

theorem overlap (x : V) (hx : x ∈ R.C) (y : V) (hy : y ∈ R.C) :
    0 ≤ R.t (R.j x y) := by
  apply R.fromIdempotents (R.t.comp (R.j x)) _ y hy
  intro q hq
  simpa only [R.symm q x,LinearMap.comp_apply] using R.idemPositive q hq x hx

theorem neutral (a : V) (ha : R.t a = 1) :
    ∃ w ∈ R.C, R.t w = 1 ∧ ∀ x ∈ R.C, R.t x = 1 →
      R.t (R.j w x) = R.t (R.j w w) ∧
      (x ≠ w → R.t (R.j w w) < R.t (R.j x x)) := by
  obtain ⟨v,hv,full⟩ := R.fullRecord
  have ne : a ≠ 0 := by intro h; simp [h] at ha
  obtain ⟨e,_,ht,u⟩ := faceUnit R.j R.t R.symm R.pos R.inv
    (R.part v hv) (R.prod hv) ⟨a,by rw [full]; trivial,ne⟩
  have unit (z : V) : R.j e z = z := u z (by rw [full]; trivial)
  have he := R.positiveUnit unit R.idemPositive v hv full
  let w := (R.t e)⁻¹ • e
  have tw : R.t w = 1 := by
    simp only [w,map_smul,smul_eq_mul,inv_mul_cancel₀ ht.ne']
  refine ⟨w,R.scale (inv_pos.mpr ht).le he,tw,?_⟩
  intro x _ tx
  have val (b : V) (tb : R.t b = 1) : R.t (R.j w b) = (R.t e)⁻¹ := by
    simp only [w,map_smul,LinearMap.smul_apply,unit,smul_eq_mul,tb,mul_one]
  have agree := (val x tx).trans (val w tw).symm
  refine ⟨agree,?_⟩
  intro nx
  have h := R.pos _ (sub_ne_zero.mpr nx)
  simp only [map_sub,LinearMap.sub_apply,R.symm x w,agree] at h
  linarith only [h]

omit [FiniteDimensional ℝ V] in
theorem onlyNeutral {w z : V} (hw : w ∈ R.C) (tw : R.t w = 1)
    (hz : z ∈ R.C) (tz : R.t z = 1)
    (a : ∀ x ∈ R.C, R.t x = 1 → R.t (R.j w x) = R.t (R.j w w))
    (b : ∀ x ∈ R.C, R.t x = 1 → R.t (R.j z x) = R.t (R.j z z)) : w = z := by
  by_contra ne
  have h := R.pos _ (sub_ne_zero.mpr ne)
  simp only [map_sub,LinearMap.sub_apply,a z hz tz,b w hw tw] at h
  linarith only [h]

end Records
end Inside510

namespace Inside510

/-- The classification list and the two multiplicativity relations are inputs. -/
theorem squareSelection (m n : ℤ) (atleast : 2 ≤ m)
    (single : m = 2 ∨ 2*n = m*(m+1) ∨ n=m^2 ∨ n=m*(2*m-1) ∨ (m=3 ∧ n=27))
    (spin : m = 2 → n^2 = 10 ∨ n^2 = 16 ∨ n^2 = 28)
    (low : m^2*(m^2+1) ≤ 2*n^2)
    (high : n^2 ≤ m^2*(2*m^2-1)) (dimension : 0 ≤ n) :
    n = m^2 := by
  have margin : 0 < m^2*(m-1)^2 :=
    mul_pos (sq_pos_of_pos (by linarith)) (sq_pos_of_pos (by linarith))
  rcases single with h|h|h|h|⟨h,k⟩
  · subst m
    rcases spin rfl with s|s|s
    · rcases le_or_gt n 3 with h|h
      · nlinarith
      · nlinarith
    · nlinarith
    · rcases le_or_gt n 5 with h|h
      · nlinarith
      · nlinarith
  · have sq : (2*n)^2 = (m*(m+1))^2 := congrArg (fun k : ℤ => k^2) h
    nlinarith only [low,margin,sq]
  · exact h
  · rw [h] at high
    nlinarith only [high,margin]
  · subst m
    subst n
    norm_num at high

end Inside510

#print axioms Inside510.faceUnit
#print axioms Inside510.fourthPair
#print axioms Inside510.jordanFromFourth
#print axioms Inside510.Records.domAdd
#print axioms Inside510.Records.domScale
#print axioms Inside510.Records.domTrans
#print axioms Inside510.Records.ofDom
#print axioms Inside510.Records.own
#print axioms Inside510.Records.smaller
#print axioms Inside510.Records.sqPos
#print axioms Inside510.Records.sq
#print axioms Inside510.Records.prod
#print axioms Inside510.Records.descend
#print axioms Inside510.Records.shift
#print axioms Inside510.Records.onCone
#print axioms Inside510.Records.fourth
#print axioms Inside510.Records.jordan
#print axioms Inside510.Records.fromIdempotents
#print axioms Inside510.Records.peirceCubic
#print axioms Inside510.Records.idempotentSquare
#print axioms Inside510.Records.fullRecord
#print axioms Inside510.Records.positiveUnit
#print axioms Inside510.Records.idemPositive
#print axioms Inside510.Records.overlap
#print axioms Inside510.Records.neutral
#print axioms Inside510.Records.onlyNeutral
#print axioms Inside510.squareSelection
