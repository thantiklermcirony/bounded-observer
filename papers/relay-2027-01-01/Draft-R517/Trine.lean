import Inside

/- R517. The three-source sign bound. The first part has no finite rank assumption. -/
namespace Inside517.Trine

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (D : Inside514.Device V)

noncomputable def g (x y : V) : ℝ := D.t (D.j x y)
noncomputable def b (x u v : V) : ℝ := D.t (D.j x (D.j u v))
noncomputable def gap (x y z : V) : V := y + z - (1/2:ℝ) • x
noncomputable def q (x y z : V) : ℝ := b D x (gap x y z) (gap x y z)

theorem swap (x y z : V) : b D x y z = b D x z y := by
  unfold b
  rw [D.symm y z]

theorem rot (x y z : V) : b D x y z = b D y z x := by
  unfold b
  rw [D.symm x (D.j y z), D.across]

theorem expand (x y z : V) :
    q D x y z = b D x y y + b D x z z + 2 * b D x y z -
      b D x x y - b D x x z + b D x x x / 4 := by
  unfold q gap b
  simp only [map_sub,map_add,map_smul,LinearMap.smul_apply,LinearMap.add_apply,
    LinearMap.sub_apply,smul_eq_mul,D.symm z y,D.symm y x,D.symm z x]
  ring

/-- The exact deficit identity, with only symmetry of the triple form. -/
theorem budget (x y z : V) :
    24 * (b D x y z + 1/8) =
      (4*q D x y z + (1-b D x x x)) +
      (4*q D y z x + (1-b D y y y)) +
      (4*q D z x y + (1-b D z z z)) := by
  rw [expand,expand,expand,← rot D y z x,← rot D x y z]
  rw [rot D x y y,rot D x z z,rot D y z z,rot D y x x,
      rot D z x x,rot D z y y]
  ring

/-- Both first-sign branches contribute to the expectation of the two-sign product. -/
theorem signProduct (x y z : V) :
    D.t (D.j ((1/2:ℝ) • (D.n x y + D.j x y)) z) -
    D.t (D.j ((1/2:ℝ) • (D.n x y - D.j x y)) z) = b D x y z := by
  simp only [map_smul,map_add,map_sub,LinearMap.smul_apply,LinearMap.add_apply,
    LinearMap.sub_apply,smul_eq_mul,b,← D.across x y z]
  ring

theorem diagonal (x : V) (hx : x ∈ D.C) (tx : D.t x = 1) :
    g D x x ≤ 1 ∧ (g D x x = 1 → D.j x x = x) := by
  have h := (D.branches x hx x hx).2
  rw [D.identical,tx,one_smul] at h
  by_cases eq : x - D.j x x = 0
  · unfold g
    rw [← sub_eq_zero.mp eq,tx]
    simp
  · have pos := D.strict _ h eq
    rw [map_sub,tx] at pos
    unfold g
    constructor
    · linarith
    · intro a
      linarith

/-- A nonnegative quadratic form annihilates its null directions against all probes. -/
theorem zeroPair (x u : V) (pos : ∀ w, 0 ≤ b D x w w)
    (zero : b D x u u = 0) (v : V) : b D x u v = 0 := by
  let k := b D x u v
  let m := b D x v v
  let r := k / (m+1)
  have hh : 0 ≤ b D x u u - 2*r*k + r^2*m := by
    have p := pos (u - r • v)
    unfold k m
    unfold b at p ⊢
    simp only [map_sub,map_smul,LinearMap.sub_apply,LinearMap.smul_apply,
      smul_eq_mul,D.symm v u] at p
    linarith only [p]
  have hm : 0 ≤ m := pos _
  have e : k = r*(m+1) := (div_mul_cancel₀ k (show m+1 ≠ 0 by linarith)).symm
  rw [zero,e] at hh
  have h2 : 0 ≤ r^2 * m := mul_nonneg (sq_nonneg _) hm
  have rz : r = 0 := by nlinarith only [hh,h2,sq_nonneg r]
  change k = 0
  rw [e,rz,zero_mul]

theorem splitDeficit (x y z : V) (hx : x ∈ D.C) (tx : D.t x = 1)
    (diag : b D x x x ≤ g D x x) (pos : ∀ w, 0 ≤ b D x w w) :
    0 ≤ 4*q D x y z + (1-b D x x x) := by
  have h : 0 ≤ q D x y z := pos _
  linarith only [h,diag,(diagonal D x hx tx).1]

/-- A vanishing term fixes the source and its two products as full records. -/
theorem exactRow (x y z : V) (hx : x ∈ D.C) (tx : D.t x = 1)
    (diag : b D x x x ≤ g D x x) (pos : ∀ w, 0 ≤ b D x w w)
    (zero : 4*q D x y z + (1-b D x x x) = 0) :
    D.j x x = x ∧ D.j x y + D.j x z = (1/2:ℝ) • x := by
  obtain ⟨up,id⟩ := diagonal D x hx tx
  have hq : 0 ≤ q D x y z := pos _
  have ix := id (by linarith)
  have h := zeroPair D x (gap x y z) pos (by change q D x y z = 0; linarith)
  have hj : D.j x (gap x y z) = 0 := by
    apply D.visible
    · have p := h x
      rw [swap] at p
      unfold b at p
      rwa [← D.across,ix] at p
    · intro w
      rw [D.across]
      exact h w
  simp only [gap,map_sub,map_add,map_smul,ix] at hj
  exact ⟨ix,sub_eq_zero.mp hj⟩

theorem solveRow (x y z : V)
    (a : D.j x y + D.j x z = (1/2:ℝ) • x)
    (b₁ : D.j y z + D.j y x = (1/2:ℝ) • y)
    (c : D.j z x + D.j z y = (1/2:ℝ) • z) :
    D.j x y = (1/4:ℝ) • (x+y-z) := by
  calc
    _ = (1/2:ℝ) • ((D.j x y + D.j x z) + (D.j y z + D.j y x) -
        (D.j z x + D.j z y)) := by
      rw [D.symm x z,D.symm y x,D.symm z y]
      module
    _ = _ := by rw [a,b₁,c]; module

def Pattern (x y z : V) : Prop :=
    D.j x x = x ∧ D.j y y = y ∧ D.j z z = z ∧
    D.j x y = (1/4:ℝ) • (x+y-z) ∧
    D.j y z = (1/4:ℝ) • (y+z-x) ∧
    D.j z x = (1/4:ℝ) • (z+x-y)

theorem converse (x y z : V) (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1)
    (model : Pattern D x y z) : b D x y z = -1/8 := by
  obtain ⟨ix,_,_,xy,yz,zx⟩ := model
  unfold b
  rw [yz,map_smul,map_sub,map_add,D.symm x z,xy,zx,ix]
  simp only [map_smul,map_add,map_sub,smul_eq_mul,tx,ty,tz]
  norm_num

/-- Rank-free bound and exact multiplication table under three local quadratic tests. -/
theorem three (x y z : V) (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C)
    (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1)
    (dx : b D x x x ≤ g D x x) (dy : b D y y y ≤ g D y y) (dz : b D z z z ≤ g D z z)
    (px : ∀ w, 0 ≤ b D x w w) (py : ∀ w, 0 ≤ b D y w w) (pz : ∀ w, 0 ≤ b D z w w) :
    -1/8 ≤ b D x y z ∧ (b D x y z = -1/8 ↔ Pattern D x y z) := by
  have a := splitDeficit D x y z hx tx dx px
  have d := splitDeficit D y z x hy ty dy py
  have c := splitDeficit D z x y hz tz dz pz
  have h := budget D x y z
  refine ⟨by linarith only [a,d,c,h],?_,converse D x y z tx ty tz⟩
  intro exactness
  obtain ⟨ix,u⟩ := exactRow D x y z hx tx dx px (by linarith only [a,d,c,h,exactness])
  obtain ⟨iy,v⟩ := exactRow D y z x hy ty dy py (by linarith only [a,d,c,h,exactness])
  obtain ⟨iz,w⟩ := exactRow D z x y hz tz dz pz (by linarith only [a,d,c,h,exactness])
  exact ⟨ix,iy,iz,solveRow D x y z u v w,solveRow D y z x v w u,solveRow D z x y w u v⟩

variable [FiniteDimensional ℝ V]

theorem quadratic (x : V) (hx : x ∈ D.C) (u : V) : 0 ≤ b D x u u := by
  let R := D.candidate.records
  change 0 ≤ R.t (R.j x (R.j u u))
  rw [R.symm]
  apply R.fromIdempotents (R.t.comp (R.j (R.j u u))) _ x hx
  intro p hp
  simp only [LinearMap.comp_apply,R.symm (R.j u u) p]
  exact R.idempotentSquare hp u

theorem repeatBound (x : V) (hx : x ∈ D.C) (tx : D.t x = 1) :
    b D x x x ≤ g D x x := by
  have h := (D.branches x hx x hx).2
  rw [D.identical,tx,one_smul] at h
  have r := D.recordLaw.2.2.2.1 x hx _ h
  rw [map_sub,map_sub] at r
  exact sub_nonneg.mp r

/-- Direct consequence of the R514 device hypotheses. -/
theorem singleTrial (x y z : V) (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C)
    (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1) :
    -1/8 ≤ b D x y z ∧ (b D x y z = -1/8 ↔ Pattern D x y z) := by
  exact three D x y z hx hy hz tx ty tz
    (repeatBound D x hx tx) (repeatBound D y hy ty) (repeatBound D z hz tz)
    (quadratic D x hx) (quadratic D y hy) (quadratic D z hz)

end Inside517.Trine

#print axioms Inside517.Trine.swap
#print axioms Inside517.Trine.rot
#print axioms Inside517.Trine.expand
#print axioms Inside517.Trine.budget
#print axioms Inside517.Trine.signProduct
#print axioms Inside517.Trine.diagonal
#print axioms Inside517.Trine.zeroPair
#print axioms Inside517.Trine.splitDeficit
#print axioms Inside517.Trine.exactRow
#print axioms Inside517.Trine.solveRow
#print axioms Inside517.Trine.converse
#print axioms Inside517.Trine.three
#print axioms Inside517.Trine.quadratic
#print axioms Inside517.Trine.repeatBound
#print axioms Inside517.Trine.singleTrial
