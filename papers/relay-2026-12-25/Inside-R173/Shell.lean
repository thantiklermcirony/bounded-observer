import Phase
open Routes Phase Set
noncomputable section
namespace Shell
set_option maxHeartbeats 1500000

variable {V R : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
  [AddCommGroup R] [Module ℝ R]

structure Clock (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  G : Form V
  K : Cov V →L[ℝ] V
  sym : ∀ y z, G y z = G z y
  left : ∀ v, K (G v) = v
  right : ∀ p, G (K p) = p

variable (C : Clock V)

theorem inverse (p q : Cov V) :
    p (C.K q) = q (C.K p) := by
  have h := C.sym (C.K p) (C.K q)
  rwa [C.right,C.right] at h

theorem velocity (D : Bench V R) (ω : ℝ)
    (h : nullTest D) (a : probe D) (test : pairTest D ω C.G) (x : R) :
    C.K (D.slope x) = ω • D.travel x := by
  rw [carrier D h a test C.sym, map_smul, C.left]

theorem derivative (p : ℝ → Cov V) (E : ℝ → ℝ)
    (t : ℝ) (q : Cov V) (v : V)
    (dp : HasDerivAt p q t) (de : HasDerivAt E (q v) t)
    (eq : C.K (p t) = E t • v) :
    HasDerivAt (fun u => E u * E u - p u (C.K (p u))) 0 t := by
  have k := C.K.hasFDerivAt.comp_hasDerivAt t dp
  have z := (de.mul de).sub (dp.clm_apply k)
  rw [Function.comp_apply, inverse C (p t), eq, map_smul, smul_eq_mul] at z
  rw [show q v * E t + E t * q v - (E t * q v + E t * q v) = 0 by ring] at z
  exact z

theorem constant (S : Set ℝ) (op : IsOpen S) (con : IsPreconnected S)
    (p : ℝ → Cov V) (E : ℝ → ℝ) (q : ℝ → Cov V) (v : ℝ → V)
    (dp : ∀ t ∈ S, HasDerivAt p (q t) t)
    (de : ∀ t ∈ S, HasDerivAt E (q t (v t)) t)
    (law : ∀ t ∈ S, C.K (p t) = E t • v t)
    {x y : ℝ} (hx : x ∈ S) (hy : y ∈ S) :
    E x ^ 2 - p x (C.K (p x)) = E y ^ 2 - p y (C.K (p y)) := by
  have h := fun t ht => derivative C p E t (q t) (v t) (dp t ht) (de t ht) (law t ht)
  rw [sq,sq]
  exact op.is_const_of_deriv_eq_zero con
    (fun t ht => (h t ht).differentiableAt.differentiableWithinAt)
    (fun t ht => (h t ht).deriv) hx hy

theorem dispersion (S : Set ℝ) (op : IsOpen S) (con : IsPreconnected S)
    (D : ℝ → Bench V R) (leg : ℝ → R)
    (p : ℝ → Cov V) (E : ℝ → ℝ) (q : ℝ → Cov V)
    (dp : ∀ t ∈ S, HasDerivAt p (q t) t)
    (de : ∀ t ∈ S, HasDerivAt E (q t ((D t).travel (leg t))) t)
    (matchRay : ∀ t ∈ S, (D t).slope (leg t) = p t)
    (firstOrder : ∀ t ∈ S, nullTest (D t))
    (directions : ∀ t ∈ S, probe (D t))
    (secondOrder : ∀ t ∈ S, pairTest (D t) (E t) C.G)
    {x y : ℝ} (hx : x ∈ S) (hy : y ∈ S) :
    E x ^ 2 - p x (C.K (p x)) = E y ^ 2 - p y (C.K (p y)) := by
  refine constant C S op con p E q (fun t => (D t).travel (leg t)) dp de ?_ hx hy
  intro t ht
  rw [← matchRay t ht]
  exact velocity C (D t) (E t) (firstOrder t ht) (directions t ht)
    (secondOrder t ht) (leg t)

end Shell
#print axioms Shell.inverse
#print axioms Shell.velocity
#print axioms Shell.derivative
#print axioms Shell.constant
#print axioms Shell.dispersion
