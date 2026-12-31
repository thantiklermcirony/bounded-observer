import Inside
import Mathlib.Tactic.Module

namespace Inside517.Clock

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (D : Inside514.Device V)

/-- The minus branch bounds the squared reading of each physical state. -/
theorem selfBound (u : V) (hu : u ∈ D.C) (tu : D.t u = 1) :
    D.t (D.j u u) ≤ 1 := by
  have h := D.candidate.weight (D.branches u hu u hu).2
  change 0 ≤ D.t (D.n u u - D.j u u) at h
  rw [map_sub, D.total, tu, one_mul] at h
  exact sub_nonneg.mp h

/-- The largest allowed point along a ray is forced to the unit shell by
closure of the positive branch, provided an initial positive step exists. -/
theorem endOfRay (c d : V) (tc : D.t c = 1) (td : D.t d = 0)
    (sq : ∀ a : ℝ, D.j (c + a • d) (c + a • d) =
      ((1 + 3 * a ^ 2) / 2) • c + a • d)
    (start : c + (1/3 : ℝ) • d ∈ D.C) :
    ∃ a : ℝ, 0 < a ∧ 3 * a ^ 2 = 1 ∧ c + a • d ∈ D.C := by
  let A := {a : ℝ | c + a • d ∈ D.C}
  have wt (a : ℝ) : D.t (c + a • d) = 1 := by
    simp [tc, td]
  have cap (a : ℝ) (ha : a ∈ A) : 3 * a ^ 2 ≤ 1 := by
    have h := selfBound D _ ha (wt a)
    rw [sq, map_add, map_smul, map_smul, tc, td, smul_eq_mul, smul_eq_mul] at h
    linarith only [h]
  have bounded : BddAbove A := by
    refine ⟨1, fun a ha => ?_⟩
    nlinarith only [cap a ha, sq_nonneg (a - 1)]
  have closed : IsClosed A := D.closed.preimage
    (continuous_const.add (continuous_id.smul continuous_const))
  let a := sSup A
  have ha : a ∈ A := closed.csSup_mem ⟨1/3, start⟩ bounded
  have pos : 0 < a :=
    lt_of_lt_of_le (by norm_num : (0:ℝ) < 1/3) (le_csSup bounded start)
  let r : ℝ := (3 + 3 * a ^ 2) / 2
  have hr : 0 < r := by unfold r; nlinarith only [sq_nonneg a]
  have plus := (D.branches _ ha _ ha).1
  rw [D.identical, wt, one_smul, sq] at plus
  have move : r • c + (2 * a) • d ∈ D.C := by
    rw [show r • c + (2 * a) • d =
      c + a • d + (((1 + 3 * a ^ 2) / 2) • c + a • d) by unfold r; module]
    exact plus
  have next : (2 * a) / r ∈ A := by
    change c + ((2 * a) / r) • d ∈ D.C
    have h := D.scale (inv_pos.mpr hr).le move
    rw [smul_add, inv_smul_smul₀ hr.ne', smul_smul, ← div_eq_inv_mul] at h
    exact h
  have maximal : (2 * a) / r ≤ a := le_csSup bounded next
  have grow := (div_le_iff₀ hr).mp maximal
  have h2 : 2 ≤ r := le_of_mul_le_mul_left (by rwa [mul_comm a 2]) pos
  refine ⟨a, pos, le_antisymm (cap a ha) ?_, ha⟩
  unfold r at h2
  linarith only [h2]

/-- The algebra on an ordered trine supplies the required physical ray. -/
theorem trineRay (x y z : V) (hx : x ∈ D.C) (hz : z ∈ D.C)
    (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1)
    (xx : D.j x x = x) (yy : D.j y y = y) (zz : D.j z z = z)
    (xy : D.j x y = (1/4 : ℝ) • (x+y-z)) (yz : D.j y z = (1/4 : ℝ) • (y+z-x))
    (zx : D.j z x = (1/4 : ℝ) • (z+x-y)) :
    ∃ a : ℝ, 0 < a ∧ 3 * a ^ 2 = 1 ∧ (1/3 : ℝ) • (x+y+z) + a • (x-y) ∈ D.C := by
  apply endOfRay D ((1/3 : ℝ) • (x+y+z)) (x-y)
  · simp only [map_add, map_smul, tx, ty, tz, smul_eq_mul]
    norm_num
  · rw [map_sub, tx, ty, sub_self]
  · intro a
    simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, D.symm y x, D.symm z y, D.symm x z, xx, yy, zz, xy, yz, zx]
    module
  · rw [show (1/3 : ℝ) • (x+y+z) + (1/3 : ℝ) • (x-y) =
      (2/3 : ℝ) • x + (1/3 : ℝ) • z by module]
    exact D.add (D.scale (by norm_num : (0:ℝ) ≤ 2/3) hx)
      (D.scale (by norm_num : (0:ℝ) ≤ 1/3) hz)

/-- The two ends occur with the same positive coefficient. -/
theorem trineDiameter (x y z : V) (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C)
    (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1)
    (xx : D.j x x = x) (yy : D.j y y = y) (zz : D.j z z = z)
    (xy : D.j x y = (1/4 : ℝ) • (x+y-z)) (yz : D.j y z = (1/4 : ℝ) • (y+z-x))
    (zx : D.j z x = (1/4 : ℝ) • (z+x-y)) :
    ∃ a : ℝ, 0 < a ∧ 3 * a ^ 2 = 1 ∧
      (1/3 : ℝ) • (x+y+z) + a • (x-y) ∈ D.C ∧
      (1/3 : ℝ) • (x+y+z) - a • (x-y) ∈ D.C := by
  obtain ⟨a, ha, sa, pa⟩ := trineRay D x y z hx hz tx ty tz xx yy zz xy yz zx
  obtain ⟨b, hb, sb, pb⟩ := trineRay D y x z hy hz ty tx tz yy xx zz
    (by rw [D.symm, xy, add_comm x y]) (by rw [D.symm, zx, add_comm z x])
    (by rw [D.symm, yz, add_comm y z])
  have eq : b = a := (sq_eq_sq₀ hb.le ha.le).mp (by linarith only [sa, sb])
  refine ⟨a, ha, sa, pa, ?_⟩
  rw [eq] at pb
  rw [show (1/3 : ℝ) • (x+y+z) - a • (x-y) =
    (1/3 : ℝ) • (y+x+z) + a • (y-x) by module]
  exact pb

variable [FiniteDimensional ℝ V]

/-- Two physical diameters of the same direction and saturated length
cannot have different centers. -/
theorem forcedCenter (m c d : V)
    (mp : m+d ∈ D.C) (mm : m-d ∈ D.C) (cp : c+d ∈ D.C) (cm : c-d ∈ D.C)
    (tm : D.t m = 1) (td : D.t d = 0)
    (cc : D.t (D.j c c) = 1/2) (dd : D.t (D.j d d) = 1/2) : m = c := by
  have hp := selfBound D _ mp (by rw [map_add, tm, td, add_zero])
  have hm := selfBound D _ mm (by rw [map_sub, tm, td, sub_zero])
  have a := D.recordLaw.2.2.2.1 _ mp _ cm
  have b := D.recordLaw.2.2.2.1 _ mm _ cp
  by_contra ne
  have h := D.recordLaw.2.1 (m-c) (sub_ne_zero.mpr ne)
  simp only [map_add, map_sub, LinearMap.add_apply, LinearMap.sub_apply,
    D.symm c m] at hp hm a b h
  linarith only [hp, hm, a, b, h, cc, dd]

/-- Two successive steps on a trine force the third for any positive,
weight-preserving linear map. There is no invertibility assumption. -/
theorem clock (x y z : V) (hx : x ∈ D.C) (hy : y ∈ D.C) (hz : z ∈ D.C)
    (tx : D.t x = 1) (ty : D.t y = 1) (tz : D.t z = 1)
    (xx : D.j x x = x) (yy : D.j y y = y) (zz : D.j z z = z)
    (xy : D.j x y = (1/4 : ℝ) • (x+y-z)) (yz : D.j y z = (1/4 : ℝ) • (y+z-x))
    (zx : D.j z x = (1/4 : ℝ) • (z+x-y))
    (T : V →ₗ[ℝ] V) (positive : ∀ v ∈ D.C, T v ∈ D.C)
    (tp : ∀ v, D.t (T v) = D.t v) (stepX : T x = y) (stepY : T y = z) :
    T z = x := by
  obtain ⟨a, ha, sa, pp, pm⟩ := trineDiameter D x y z hx hy hz tx ty tz xx yy zz xy yz zx
  obtain ⟨b, hb, sb, qp, qm⟩ := trineDiameter D y z x hy hz hx ty tz tx yy zz xx yz zx xy
  have eq : b = a := (sq_eq_sq₀ hb.le ha.le).mp (by linarith only [sa, sb])
  rw [eq, show y+z+x = x+y+z by module] at qp qm
  let c := (1/3 : ℝ) • (x+y+z)
  let d := a • (y-z)
  have mp : T c + d ∈ D.C := by
    have h := positive _ pp
    rw [map_add, map_smul T a, map_sub, stepX, stepY] at h
    exact h
  have mm : T c - d ∈ D.C := by
    have h := positive _ pm
    rw [map_sub, map_smul T a, map_sub, stepX, stepY] at h
    exact h
  have tc : D.t c = 1 := by
    simp only [c, map_smul, map_add, smul_eq_mul, tx, ty, tz]
    norm_num
  have td : D.t d = 0 := by simp [d, ty, tz]
  have cc : D.t (D.j c c) = 1/2 := by
    have h : D.j c c = (1/2 : ℝ) • c := by
      simp only [c, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply,
        D.symm y x, D.symm z y, D.symm x z, xx, yy, zz, xy, yz, zx]
      module
    rw [h, map_smul, tc, smul_eq_mul, mul_one]
  have dd : D.t (D.j d d) = 1/2 := by
    simp only [d, map_smul, map_sub, LinearMap.smul_apply, LinearMap.sub_apply,
      D.symm z y, yy, zz, yz, map_add, tx, ty, tz, smul_eq_mul]
    linarith only [sa]
  have fixed := forcedCenter D (T c) c d mp mm qp qm ((tp c).trans tc) td cc dd
  have hsum : y + z + T z = x + y + z := by
    have h := congrArg (fun v : V => (3 : ℝ) • v) fixed
    simp only [c, map_smul, map_add, stepX, stepY, smul_smul] at h
    norm_num at h
    exact h
  apply add_left_cancel (a := y+z)
  exact hsum.trans (by module)

end Inside517.Clock

#print axioms Inside517.Clock.selfBound
#print axioms Inside517.Clock.endOfRay
#print axioms Inside517.Clock.trineRay
#print axioms Inside517.Clock.trineDiameter
#print axioms Inside517.Clock.forcedCenter
#print axioms Inside517.Clock.clock
