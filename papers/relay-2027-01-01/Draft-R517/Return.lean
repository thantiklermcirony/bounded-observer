import Trine
import Clock

namespace Inside517.Return

open Inside517.Trine
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
    (D : Inside514.Device V)

/-- Associativity forbids a negative mean of the two recorded signs' product. -/
theorem associativeBound (assoc : ∀ x y z, D.j (D.j x y) z = D.j x (D.j y z))
    (x y z : V) (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C) :
    0 ≤ b D x y z := by
  let R := D.candidate.records
  rw [← rot D z x y,swap]
  apply R.fromIdempotents (D.t.comp ((D.j z).comp (D.j y))) _ x hx
  intro p hp
  change D.j p p = p at hp
  change 0 ≤ D.t (D.j z (D.j y p))
  rw [D.symm y p]
  apply R.fromIdempotents (D.t.comp ((D.j z).comp (D.j p))) _ y hy
  intro q hq
  change D.j q q = q at hq
  change 0 ≤ D.t (D.j z (D.j p q))
  have h := quadratic D z hz (D.j p q)
  unfold b at h
  rwa [assoc p q,← assoc q p q,D.symm q p,assoc p q q,hq,← assoc p p q,hp] at h

/-- An idempotent measures at most the full weight of any record. -/
theorem cap (e : V) (he : D.j e e = e) (q : V) (hq : q ∈ D.C) :
    g D q e ≤ D.t q := by
  let R := D.candidate.records
  apply sub_nonneg.mp
  unfold g
  rw [D.symm q e]
  apply R.fromIdempotents (D.t - D.t.comp (D.j e)) _ q hq
  intro p hp
  have h := R.idempotentSquare hp (p-e)
  change D.j p p = p at hp
  change 0 ≤ D.t (D.j p (D.j (p-e) (p-e))) at h
  change 0 ≤ D.t p - D.t (D.j e p)
  simp only [map_sub,LinearMap.sub_apply,he,hp,D.symm e p] at h
  rw [← D.across,hp] at h
  rw [D.symm e p]
  linarith only [h]

/-- At half a coarse step, the best possible intermediate record is forced.
The error in the two readings bounds its squared distance. -/
theorem midpoint (x y z : V) (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1)
    (model : Pattern D x y z) (q : V) (hq : q ∈ D.C) (tq : D.t q = 1) :
    let m := (2/3:ℝ) • (x+y+z)-z
    g D q x + g D q y ≤ 3/2 ∧
    g D (q-m) (q-m) ≤ 2*(3/2 - g D q x - g D q y) ∧
    (g D q x + g D q y = 3/2 ↔ q = m) := by
  obtain ⟨xx,yy,zz,xy,yz,zx⟩ := model
  let e := (2/3:ℝ) • (x+y+z)
  let m := e-z
  have he : D.j e e = e := by
    simp only [e,map_smul,map_add,LinearMap.add_apply,LinearMap.smul_apply,
      D.symm y x,D.symm z y,D.symm x z,xx,yy,zz,xy,yz,zx]
    module
  have ez : D.j e z = z := by
    simp only [e,map_smul,map_add,LinearMap.add_apply,LinearMap.smul_apply,
      D.symm x z,zz,yz,zx]
    module
  have hm : D.j m m = m := by
    simp only [m,map_sub,LinearMap.sub_apply,D.symm z e,he,ez,zz]
    module
  have tm : D.t m = 1 := by
    simp only [m,e,map_sub,map_smul,map_add,smul_eq_mul,tx,ty,tz]
    norm_num
  have sm : g D m m = 1 := by unfold g; rw [hm,tm]
  have a := cap D e he q hq
  have u := (diagonal D q hq tq).1
  have d : 0 ≤ g D (q-m) (q-m) := by
    by_cases h : q-m = 0
    · simp [g,h]
    exact (D.recordLaw.2.1 _ h).le
  have h : g D q x + g D q y = g D q m + g D q e / 2 := by
    unfold g
    simp only [m,e,map_sub,map_smul,map_add,smul_eq_mul]
    ring
  have l : g D (q-m) (q-m) = g D q q - 2*g D q m + g D m m := by
    simp only [g,map_sub,LinearMap.sub_apply,D.symm m q]
    ring
  have r : g D (q-m) (q-m) ≤ 2*(3/2 - g D q x - g D q y) := by
    linarith only [a,tq,u,h,l,sm]
  dsimp only
  refine ⟨by linarith only [r,d],by linarith only [r,d],?_,?_⟩
  · intro eq
    change q = m
    by_contra ne
    have j : 0 < g D (q-m) (q-m) := D.recordLaw.2.1 _ (sub_ne_zero.mpr ne)
    linarith only [r,eq,j]
  · intro eq
    change q = m at eq
    subst q
    have oe : g D m e = 1 := by
      unfold g
      rw [D.symm]
      change D.t (D.j e (e-z)) = 1
      rw [map_sub,he,ez]
      exact tm
    linarith only [h,sm,oe]

/-- One experiment on three iterates of a single positive step.
The extremal mean forces a genuine period of three on this record. -/
theorem cycle (T : V →ₗ[ℝ] V) (positive : ∀ v ∈ D.C, T v ∈ D.C)
    (tp : ∀ v, D.t (T v) = D.t v) (x : V) (hx : x ∈ D.C) (tx : D.t x = 1)
    (observed : b D x (T x) (T (T x)) = -1/8) :
    Pattern D x (T x) (T (T x)) ∧ T (T (T x)) = x ∧ T x ≠ x ∧ T (T x) ≠ x := by
  let y := T x
  let z := T y
  have hy : y ∈ D.C := positive x hx
  have hz : z ∈ D.C := positive y hy
  have ty : D.t y = 1 := (tp x).trans tx
  have tz : D.t z = 1 := (tp y).trans ty
  have h := (singleTrial D x y z hx hy hz tx ty tz).2.mp observed
  refine ⟨h,?_⟩
  obtain ⟨xx,yy,zz,xy,yz,zx⟩ := h
  have h3 := Inside517.Clock.clock D x y z hx hy hz tx ty tz xx yy zz xy yz zx
    T positive tp rfl rfl
  have h1 : y ≠ x := by
    intro eq
    have a := congrArg D.t xy
    simp only [map_smul,map_add,map_sub,smul_eq_mul,tx,ty,tz] at a
    rw [eq,xx,tx] at a
    norm_num at a
  have h2 : z ≠ x := by
    intro eq
    rw [eq] at h3
    exact h1 h3
  exact ⟨h3,h1,h2⟩

end Inside517.Return

#print axioms Inside517.Return.associativeBound
#print axioms Inside517.Return.cap
#print axioms Inside517.Return.midpoint
#print axioms Inside517.Return.cycle
