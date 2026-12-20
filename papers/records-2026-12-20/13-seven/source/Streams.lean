import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Pointwise linear algebra and finite kinetic tests.
   No existence of a physical interface or source, covariance of a response,
   continuity under merging beams or spacetime geometry is postulated here.
   The relevant algebraic consequences appear as hypotheses in each result. -/
namespace Streams

section Normals
variable {V : Type*} [AddCommGroup V] [Module ℝ V]
local notation "Form" => V →ₗ[ℝ] V →ₗ[ℝ] ℝ

/-- For a symmetric jump, two nonorthogonal normal eigenvectors agree in price. -/
theorem common_value (A g : Form) (X Y : V) (a b : ℝ)
    (sa : ∀ x y, A x y = A y x) (sg : ∀ x y, g x y = g y x)
    (hX : ∀ y, A X y = a*g X y) (hY : ∀ y, A Y y = b*g Y y)
    (h : g X Y ≠ 0) : a = b := by
  apply mul_right_cancel₀ h
  rw [← hX,sa,hY,sg Y X]

/-- The spanning hypothesis gives the coordinates in a transverse vector
    e with l(e)=1 and three independent normals in ker l. It also works if
    the restricted metric is degenerate. -/
theorem three_normals (A g : Form) (l : V →ₗ[ℝ] ℝ) (e X Y Z : V)
    (a b c : ℝ) (sa : ∀ x y, A x y = A y x) (sg : ∀ x y, g x y = g y x)
    (hX : ∀ y, A X y = a*g X y) (hY : ∀ y, A Y y = b*g Y y)
    (hZ : ∀ y, A Z y = c*g Z y) (hXY : g X Y ≠ 0) (hXZ : g X Z ≠ 0)
    (span : ∀ x, ∃ p q r : ℝ, x = l x • e + p • X + q • Y + r • Z) :
    ∃ k : ℝ, ∀ x y, A x y = a*g x y + k*(l x*l y) := by
  have ab := common_value A g X Y a b sa sg hX hY hXY
  have ac := common_value A g X Z a c sa sg hX hZ hXZ
  subst b
  subst c
  have cut : ∀ x y, A x y - a*g x y = l x*(A e y - a*g e y) := by
    intro x y
    obtain ⟨p,q,r,h⟩ := span x
    conv_lhs => rw [h]
    simp only [map_add,map_smul,LinearMap.add_apply,LinearMap.smul_apply,
      smul_eq_mul,hX,hY,hZ]
    ring
  refine ⟨A e e - a*g e e, ?_⟩
  intro x y
  have second := cut y e
  rw [sa y e,sg y e] at second
  apply sub_eq_iff_eq_add'.mp
  rw [cut x y,second]
  ring
end Normals

/-- Project away the metric by zeroing the temporal entry at unit time vector e.
    Ray representatives use the convention l(e) = -1. -/
noncomputable def ray {V : Type*} (l : V → ℝ) (g : V → V → ℝ) (x y : V) : ℝ :=
  l x*l y + g x y

theorem projected_jump {V : Type*} (A g : V → V → ℝ) (l : V → ℝ)
    (e : V) (a k : ℝ) (he : g e e = -1) (hl : l e = -1)
    (ha : ∀ x y, A x y = a*g x y + k*(l x*l y)) (x y : V) :
    A x y + A e e * g x y = k * ray l g x y := by
  rw [ha,ha,he,hl]
  unfold ray
  ring

/-- Choose h spacelike and orthogonal to both beams. Choose x where they differ. -/
theorem independent {V : Type*} (l m : V → ℝ) (g : V → V → ℝ)
    (e h x : V) (a b : ℝ) (le : l e = -1) (me : m e = -1)
    (lh : l h = 0) (mh : m h = 0) (gh : g h h ≠ 0) (neq : l x ≠ m x)
    (same : ∀ u v, a * ray l g u v = b * ray m g u v) : a = 0 ∧ b = 0 := by
  have eq := same h h
  simp only [ray,lh,mh,zero_mul,zero_add] at eq
  have ab : a = b := mul_right_cancel₀ gh eq
  subst b
  have cross := same e x
  unfold ray at cross
  rw [le,me] at cross
  have az : a = 0 := by
    apply (mul_eq_zero.mp (show a*(l x-m x)=0 by linarith only [cross])).resolve_right
    exact sub_ne_zero.mpr neq
  exact ⟨az,az⟩

section Rectangles
variable {W : Type*} [AddCommGroup W] [Module ℝ W]

/-- A rectangular change lies on both ray lines and must therefore vanish. -/
theorem rectangle (u v : W) (a b c d : ℝ)
    (free : ∀ p q : ℝ, p • u = q • v → p = 0)
    (paths : b • v + c • u = a • u + d • v) : c = a := by
  apply sub_eq_zero.mp
  apply free (c-a) (d-b)
  rw [sub_smul,sub_smul]
  calc
    c • u - a • u = (b • v + c • u) - a • u - b • v := by abel
    _ = d • v - b • v := by rw [paths]; abel

variable {I : Type*} (dir : I → W) (F : List I → W) (f : I → List I → ℝ)
    (step : ∀ i l, (i::l).Nodup → F (i::l) = F l + f i l • dir i)
    (swap : ∀ i j l, F (i::j::l) = F (j::i::l))
    (free : ∀ i j, i ≠ j → ∀ p q : ℝ, p • dir i = q • dir j → p = 0)
include step swap free

/-- Index each direction once, at its prescribed weight. The response to
    adding one direction is independent of all the others. -/
theorem marginal (i : I) (l : List I) (h : (i::l).Nodup) :
    f i l = f i [] := by
  induction l with
  | nil => rfl
  | cons j l ih =>
    obtain ⟨hi,hj⟩ := List.nodup_cons.mp h
    have ij : i ≠ j := fun a => hi (by simp [a])
    have il : (i::l).Nodup := List.nodup_cons.mpr
      ⟨fun a => hi (List.mem_cons_of_mem _ a),(List.nodup_cons.mp hj).2⟩
    have ji : (j::i::l).Nodup := List.nodup_cons.mpr
      ⟨by simp [Ne.symm ij,(List.nodup_cons.mp hj).1],il⟩
    have path := swap i j l
    rw [step i _ h,step j _ ji,step j _ hj,step i _ il,add_assoc,add_assoc] at path
    have sq := add_left_cancel path
    exact (rectangle _ _ _ _ _ _ (free i j ij) sq).trans (ih il)

theorem finite_beams (l : List I) (h : l.Nodup) :
    F l = F [] + (l.map (fun i => f i [] • dir i)).sum := by
  induction l with
  | nil => simp
  | cons i l ih =>
    rw [step i l h,marginal dir F f step swap free i l h,ih (List.nodup_cons.mp h).2,
      List.map_cons,List.sum_cons]
    abel

/-- Once isolated ray weights have a common price k, the geometric class
    depends only on the summed projected stress and the empty offset. -/
theorem stress_law (k : ℝ) (r : I → ℝ) (price : ∀ i, f i [] = k*r i)
    (l : List I) (h : l.Nodup) :
    F l = F [] + k • (l.map (fun i => r i • dir i)).sum := by
  rw [finite_beams dir F f step swap free l h]
  have eq : ∀ s : List I, (s.map (fun i => f i [] • dir i)).sum =
      k • (s.map (fun i => r i • dir i)).sum := by
    intro s
    induction s with
    | nil => simp
    | cons i l ih =>
      rw [List.map_cons,List.map_cons,List.sum_cons,List.sum_cons,ih,price,
        smul_add,mul_smul]
  rw [eq l]
end Rectangles

/- Transverse momenta cancel in a matched pair. The normal is e1.
   For normalized covectors (-1,u,y,z), (-1,u,-y,-z), the four entries
   of total normal flux are the sums below. -/
theorem pair_flux (r u y z : ℝ) :
    r*(-1)*u + r*(-1)*u = -2*u*r ∧
    r*u*u + r*u*u = 2*u^2*r ∧
    r*y*u + r*(-y)*u = 0 ∧ r*z*u + r*(-z)*u = 0 := by
  repeat' constructor
  all_goals ring

/-- Rotate a fraction of the oppositely directed transverse momenta from
    the y axis to the z axis. The energy component of g(e1,.) is zero. -/
theorem scattering (f : ℝ → ℝ) (u r t : ℝ) (hu : u ≠ 0)
    (matched : -2*u*f (r+t) = -2*u*f r + -2*u*f t) :
    f (r+t) = f r + f t := by
  apply mul_left_cancel₀ (show -2*u ≠ 0 by exact mul_ne_zero (by norm_num) hu)
  rw [mul_add,matched]

theorem copies (f : ℝ → ℝ)
    (add : ∀ x y, 0 ≤ x → 0 ≤ y → f (x+y) = f x + f y)
    (x : ℝ) (hx : 0 ≤ x) (n : ℕ) : f (n*x) = n*f x := by
  induction n with
  | zero =>
    have h := add 0 0 le_rfl le_rfl
    rw [zero_add] at h
    simp only [Nat.cast_zero,zero_mul]
    linarith
  | succ n ih =>
    rw [Nat.cast_succ,add_mul,one_mul,add _ _ (by positivity) hx,ih,add_mul,one_mul]

/-- An additive single-stream function bounded on the unit interval is
    linear on positive weights. No extrapolation to negative energy is needed. -/
theorem linear_weights (f : ℝ → ℝ) (C : ℝ)
    (add : ∀ x y, 0 ≤ x → 0 ≤ y → f (x+y) = f x + f y)
    (bound : ∀ x, 0 ≤ x → x ≤ 1 → |f x| ≤ C)
    (x : ℝ) (hx : 0 ≤ x) : f x = x * f 1 := by
  by_contra ne
  have hp : 0 < |f x - x*f 1| := abs_pos.mpr (sub_ne_zero.mpr ne)
  obtain ⟨n,hn⟩ := exists_nat_gt ((C + |f 1|) / |f x - x*f 1|)
  have large := (div_lt_iff₀ hp).mp hn
  let m := ⌊(n:ℝ)*x⌋₊
  let y := (n:ℝ)*x - m
  have h0 : 0 ≤ y := sub_nonneg.mpr (Nat.floor_le (by positivity))
  have h1 : y ≤ 1 := by
    unfold y m
    linarith [Nat.lt_floor_add_one ((n:ℝ)*x)]
  have s : (n:ℝ)*x = m*1 + y := by unfold y; ring
  have eq := add ((m:ℝ)*1) y (by positivity) h0
  rw [← s,copies f add x hx n,copies f add 1 zero_le_one m] at eq
  have red : (n:ℝ)*(f x - x*f 1) = f y - y*f 1 := by
    rw [mul_sub,eq]
    unfold y
    ring
  have small : |(n:ℝ)*(f x - x*f 1)| ≤ C + |f 1| := by
    rw [red]
    apply (abs_sub _ _).trans
    apply add_le_add (bound y h0 h1)
    rw [abs_mul,abs_of_nonneg h0]
    exact mul_le_of_le_one_left (abs_nonneg _) h1
  rw [abs_mul,abs_of_nonneg (by positivity : 0 ≤ (n:ℝ))] at small
  exact (not_lt_of_ge small) large

theorem scatter_linear (f : ℝ → ℝ) (u C : ℝ) (hu : u ≠ 0)
    (matched : ∀ r t, 0 ≤ r → 0 ≤ t →
      -2*u*f (r+t) = -2*u*f r + -2*u*f t)
    (bound : ∀ x, 0 ≤ x → x ≤ 1 → |f x| ≤ C)
    (x : ℝ) (hx : 0 ≤ x) : f x = x * f 1 :=
  linear_weights f C (fun r t hr ht => scattering f u r t hu (matched r t hr ht))
    bound x hx

/-- A spectator travels along one incoming direction. The other incident beam
    and the two outgoing beams have the same individual response p. The two
    readings q and t are for spectator plus beam, and spectator alone. -/
theorem spectator (u q p t : ℝ) (hu : u ≠ 0)
    (matched : -u*(q+p) = -u*(t+2*p)) : q = t+p := by
  have eq := mul_left_cancel₀ (neg_ne_zero.mpr hu) matched
  linarith only [eq]

theorem spectator_linear (f : ℝ → ℝ) (u C : ℝ) (hu : u ≠ 0)
    (matched : ∀ r t, 0 ≤ r → 0 ≤ t →
      -u*(f (r+t) + f t) = -u*(f r + 2*f t))
    (bound : ∀ x, 0 ≤ x → x ≤ 1 → |f x| ≤ C)
    (x : ℝ) (hx : 0 ≤ x) : f x = x * f 1 :=
  linear_weights f C (fun r t hr ht => spectator u _ _ _ hu (matched r t hr ht))
    bound x hx

/-- Each packet in a single direction may have a different species label.
    This list may include repeated labels. -/
theorem beam_labels {I : Type*} (u : ℝ) (hu : u ≠ 0)
    (P : List I → ℝ) (empty : P [] = 0)
    (matched : ∀ i l, -u*(P (i::l) + P [i]) = -u*(P l + 2*P [i]))
    (l : List I) : P l = (l.map (fun i => P [i])).sum := by
  induction l with
  | nil => simpa using empty
  | cons i l ih =>
    rw [spectator u _ _ _ hu (matched i l),ih,List.map_cons,List.sum_cons,add_comm]

/-- Covariance rescales both the density and the response by the same
    positive factor. A linear law on one ray then fixes another. -/
theorem carry_price (f : ℝ → ℝ) (k d : ℝ) (hd : 0 < d)
    (cov : ∀ r, 0 ≤ r → f (d*r) = d*(k*r))
    (x : ℝ) (hx : 0 ≤ x) : f x = k*x := by
  have a := cov (x/d) (div_nonneg hx hd.le)
  rw [mul_div_cancel₀ _ hd.ne',mul_left_comm,mul_div_cancel₀ _ hd.ne'] at a
  exact a

/-- Two streams swap transverse momenta. Each stream is conserved in
    total particle number. A nonzero exchanged flux is enough. -/
theorem exchange_flux (r u w : ℝ) :
    r*(-w)*u - r*w*u = -(2*r*u*w) ∧
    r*w*u - r*(-w)*u = 2*r*u*w := by
  constructor <;> ring

theorem one_transfer (a b p : ℝ) (hp : p ≠ 0)
    (matched : a*(-p) + b*p = 0) : a = b := by
  apply mul_right_cancel₀ hp
  linarith only [matched]

/-- Equality propagates along a path of allowed collisions. -/
theorem species {I : Type*} (k : I → ℝ) (edge : I → I → Prop)
    (transfer : ∀ i j, edge i j → ∃ p : ℝ, p ≠ 0 ∧ k i*(-p) + k j*p = 0)
    {a b : I} (path : Relation.ReflTransGen edge a b) : k a = k b := by
  induction path with
  | refl => rfl
  | tail _ last ih =>
    obtain ⟨p,hp,h⟩ := transfer _ _ last
    exact ih.trans (one_transfer _ _ _ hp h)

#print axioms common_value
#print axioms three_normals
#print axioms projected_jump
#print axioms independent
#print axioms rectangle
#print axioms marginal
#print axioms finite_beams
#print axioms stress_law
#print axioms pair_flux
#print axioms scattering
#print axioms copies
#print axioms linear_weights
#print axioms scatter_linear
#print axioms spectator
#print axioms spectator_linear
#print axioms beam_labels
#print axioms carry_price
#print axioms exchange_flux
#print axioms one_transfer
#print axioms species
end Streams
