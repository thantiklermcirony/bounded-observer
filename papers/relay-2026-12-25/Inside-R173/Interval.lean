import Beats
open Routes Phase Shell Motion Set
noncomputable section
namespace Interval
set_option maxHeartbeats 2000000

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable (R : Type*) [AddCommGroup R] [Module ℝ R]
variable (C : Clock V)

-- At 0 a rest ray is read. At 1 the instrument moves. The path between
-- these endpoints need only be a path in the calibrated wave branch.
structure Run (w x z : V) (r n : ℝ) where
  S : Set ℝ
  op : IsOpen S
  con : IsPreconnected S
  start : (0:ℝ) ∈ S
  finish : (1:ℝ) ∈ S
  D : ℝ → Bench V R
  leg : ℝ → R
  E : ℝ → ℝ
  p : ℝ → Cov V
  q : ℝ → Cov V
  dp : ∀ t ∈ S, HasDerivAt p (q t) t
  de : ∀ t ∈ S, HasDerivAt E (q t ((D t).travel (leg t))) t
  matched : ∀ t ∈ S, (D t).slope (leg t) = p t
  closed : ∀ t ∈ S, nullTest (D t)
  coverage : ∀ t ∈ S, probe (D t)
  transverse : ∀ t ∈ S, pairTest (D t) (E t) C.G
  omega : 0 < E 0
  positive : 0 < E 1
  l : ℝ
  s : ℝ
  forward : 0 < s
  direction₀ : (D 0).travel (leg 0) = l • x
  direction₁ : (D 1).travel (leg 1) = w + s • z
  base : (p 0 x / E 0)^2 = (1-n) * C.G x x
  source : E 1 - p 1 w = E 0 * r

variable {R C} {x z w : V} {r n : ℝ}

theorem fit (u : Run R C w x z r n) (t : ℝ) (ht : t ∈ u.S) :
    u.p t = u.E t • C.G ((u.D t).travel (u.leg t)) := by
  rw [← u.matched t ht]
  exact carrier (u.D t) (u.closed t ht) (u.coverage t ht) (u.transverse t ht) C.sym _

theorem value (u : Run R C w x z r n) (t : ℝ) (ht : t ∈ u.S)
    (v : V) (hv : (u.D t).travel (u.leg t) = v) :
    u.E t^2 - u.p t (C.K (u.p t)) = u.E t^2 * (1-C.G v v) := by
  rw [fit u t ht, hv, map_smul, C.left]
  change u.E t ^ 2 - u.E t * C.G v (u.E t • v) = _
  rw [map_smul, smul_eq_mul]
  ring

theorem gap (u : Run R C w x z r n) (g : 0 < C.G x x) :
    u.E 1^2 - u.p 1 (C.K (u.p 1)) = u.E 0^2 * n := by
  have e := dispersion C u.S u.op u.con u.D u.leg u.p u.E u.q u.dp u.de
    u.matched u.closed u.coverage u.transverse u.finish u.start
  have f := u.base
  rw [fit u 0 u.start, u.direction₀, map_smul] at f
  change (u.E 0 * (u.l * C.G x x) / u.E 0)^2 = _ at f
  rw [mul_div_cancel_left₀ _ u.omega.ne'] at f
  have sg : u.l^2 * C.G x x = 1-n := by
    apply mul_right_cancel₀ g.ne'
    rw [← f]
    ring
  rw [e, value u 0 u.start _ u.direction₀, map_smul C.G]
  change u.E 0^2 * (1-u.l * C.G x (u.l • x)) = _
  rw [map_smul, smul_eq_mul]
  linear_combination -(u.E 0)^2 * sg

theorem toShot (u : Run R C w x z r n) (g : 0 < C.G x x) :
    ∃ P : Shot (1-C.G w w) (C.G w z) (C.G z z) r n,
      phase P = u.p 1 z / u.E 0 := by
  have h := gap u g
  rw [value u 1 u.finish _ u.direction₁] at h
  have h1 (y : V) : u.p 1 y = u.E 1 * (C.G w y + u.s * C.G z y) := by
    rw [fit u 1 u.finish, u.direction₁, map_add, map_smul]
    rfl
  have f := u.source
  rw [h1, C.sym z w] at f
  have a : u.E 1/u.E 0 * (1-C.G w w-u.s*C.G w z) = r := by
    field_simp [u.omega.ne']
    linarith
  have t : (u.E 1/u.E 0)^2 *
      (1-C.G w w-2*u.s*C.G w z-u.s^2*C.G z z) = n := by
    have expand : C.G (w+u.s • z) (w+u.s • z) =
        C.G w w + 2*u.s*C.G w z + u.s^2*C.G z z := by
      rw [map_add C.G, map_smul C.G]
      change C.G w (w+u.s • z)+u.s*C.G z (w+u.s • z) = _
      rw [map_add,map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul,C.sym z w]
      ring
    rw [expand] at h
    field_simp [u.omega.ne']
    linarith
  refine ⟨⟨u.E 1/u.E 0,u.s,div_pos u.positive u.omega,u.forward,a,t⟩,?_⟩
  rw [h1]
  change u.E 1/u.E 0 * (C.G w z + u.s * C.G z z) = _
  ring

structure Return (R : Type*) [AddCommGroup R] [Module ℝ R]
    (C : Clock V) (w x z : V) (r n : ℝ) where
  out : Run R C w x z r n
  back : Run R C w (-x) (-z) r n
  common : out.E 0 = back.E 0
  read : ((out.p 1 z / out.E 0 + back.p 1 (-z) / back.E 0)/2)^2 = (1-n)*C.G x x

theorem reduce (f : Return R C w x z r n) (g : 0 < C.G x x) :
    same (1-C.G w w) (C.G w z) (C.G z z) r n (C.G x x) := by
  obtain ⟨p,hp⟩ := toShot f.out g
  have j : ∀ t : V, C.G (-t) (-t) = C.G t t := by
    intro t
    rw [map_neg C.G]
    change -(C.G t (-t)) = _
    rw [map_neg,neg_neg]
  have b := toShot f.back (by rw [j]; exact g)
  rw [j,map_neg (C.G w)] at b
  obtain ⟨q,hq⟩ := b
  exact ⟨p,q,by rw [hp,hq]; exact f.read⟩

theorem spacetime {m : ℝ} (f : Return R C w x z r n)
    (k : Return R C w x z r m) (diff : n ≠ m)
    (rest : 0 < C.G x x) (rod : 0 < C.G z z) (sub : 0 < 1-C.G w w) (t : ℝ) :
    r^2 = 1-C.G w w ∧
    t^2 - C.G (t • w+z) (t • w+z) = (r*t-C.G w z/r)^2 - C.G x x := by
  have b := reduce f rest
  have c := reduce k rest
  refine ⟨(pair sub rod diff b c).1,?_⟩
  rw [← interval sub rod diff b c t, map_add C.G, map_smul C.G]
  change t^2 - (t*C.G w (t • w+z) + C.G z (t • w+z)) = _
  rw [map_add,map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul,C.sym z w]
  ring

end Interval
#print axioms Interval.fit
#print axioms Interval.value
#print axioms Interval.gap
#print axioms Interval.toShot
#print axioms Interval.reduce
#print axioms Interval.spacetime
