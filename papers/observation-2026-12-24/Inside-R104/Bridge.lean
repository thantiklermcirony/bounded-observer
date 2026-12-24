import Mathlib

/- R104. Algebraic steps of the local consistency argument.
   The field variations, independent jets and integrations are in Gravity/README.md.
   No theorem in this file asserts their physical hypotheses. -/
namespace BO104
noncomputable section

-- Difference of two spatial derivatives at fixed divergence.
theorem through_divergence {X Y Z : Type*}
    [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]
    [Module ℝ X] [Module ℝ Y] [Module ℝ Z]
    (D : X →ₗ[ℝ] Y) (s : Y →ₗ[ℝ] X) (L : X →ₗ[ℝ] Z)
    (right : ∀ y, D (s y) = y)
    (test : ∀ x, D x = 0 → L x = 0) :
    ∃ q : Y →ₗ[ℝ] Z, ∀ x, L x = q (D x) := by
  refine ⟨L.comp s, fun x => ?_⟩
  have h := test (x - s (D x)) (by rw [map_sub, right, sub_self])
  rw [map_sub] at h
  exact sub_eq_zero.mp h

-- The response to every symmetric X is symmetric. Test X=r rᵀ
-- with basis vectors and their pairwise sums.
theorem scalar_response {I : Type*} [DecidableEq I] (Q : I → I → ℝ) (o : I)
    (one : ∀ i j, i ≠ j → Q i j = 0)
    (pair : ∀ i j, Q i i + Q j i = Q i j + Q j j) :
    ∀ i j, Q i j = if i = j then Q o o else 0 := by
  intro i j
  by_cases h : i = j
  · rw [ite_eq_left h, ← h]
    by_cases hi : i = o
    · rw [hi]
    · have h' := pair i o
      rwa [one o i (Ne.symm hi), one i o hi, add_zero, zero_add] at h'
  · rw [ite_eq_right h, one i j h]

-- Symmetric in the first two indices, antisymmetric in the first and third.
theorem cross_vanishes {I : Type*} (T : I → I → I → ℝ)
    (sym : ∀ a b k, T a b k = T b a k)
    (skew : ∀ a b k, T a b k = -T k b a) :
    ∀ a b k, T a b k = 0 := by
  intro a b k
  linarith [sym a b k, skew b a k, sym k a b, skew a k b,
    sym b k a, skew k b a]

-- If dA=2b Id, equality of mixed derivatives gives db=0.
theorem scale_rigid {I : Type*} [DecidableEq I] [Nontrivial I] (db : I → ℝ)
    (mixed : ∀ i j k, db k * (if i = j then 1 else 0) =
      db j * (if i = k then 1 else 0)) : ∀ k, db k = 0 := by
  intro k
  obtain ⟨j,hj⟩ := exists_ne k
  simpa [hj] using mixed j j k

theorem shift (b a tr sq : ℝ) :
    b*((sq + 2*a*tr + 3*a^2) - (tr + 3*a)^2/2) =
    b*(sq - tr^2/2) - b*a*tr - 3*b*a^2/2 := by ring

-- Ratios of component speeds on the constraint surface.
theorem lapse (r u v : ℝ) (hr : r ≠ 0) : (r*u)/(r*v) = u/v := by
  exact mul_div_mul_left u v hr

theorem flat_law (b ell rho : ℝ) (constraint : 3*b*ell^2/2 = rho) :
    (-b*ell/2)^2 = b*rho/6 := by rw [← constraint]; ring

def factor (c y : ℝ) := (1-y)*(1-c*y)^2
def beta (c y : ℝ) := (1-2*y)*(1-c*y)^2 - 2*c*y*(1-y)*(1-c*y)

theorem factor_deriv (c y : ℝ) :
    HasDerivAt (fun x : ℝ => x * factor c x) (beta c y) y := by
  have d := hasDerivAt_id' y
  have s := (hasDerivAt_const y (1 : ℝ)).sub d
  have t := (hasDerivAt_const y (1 : ℝ)).sub (d.const_mul c)
  unfold factor beta
  convert d.mul (s.mul (t.pow 2)) using 1
  simp only [Pi.mul_apply, Pi.pow_apply, Pi.sub_apply]
  ring

theorem peak_mismatch (b c : ℝ) (hb : 0 < b) :
    2*b*(1-beta c 1) ≥ 2*b := by
  unfold beta
  nlinarith [mul_nonneg hb.le (sq_nonneg (1-c))]

theorem no_turn (b rho H : ℝ) (hb : 0 < b) (hp : 0 < rho)
    (law : H^2 = b*rho/6) : H ≠ 0 := by
  intro h
  rw [h, zero_pow (by decide)] at law
  have : 0 < b*rho/6 := by positivity
  linarith

-- At zero spatial gradients, the differentiated matter bracket fixes the
-- sign of the expansion derivative. G is the spatial gradient Hessian.
theorem focusing {I : Type*} [Fintype I] (b Hd : ℝ) (p v : I → ℝ)
    (G : I → I → ℝ)
    (current : ∀ j, ∑ i, v i * G i j = b * p j)
    (stable : ∀ x : I → ℝ, 0 ≤ ∑ j, (∑ i, x i * G i j) * x j)
    (evol : Hd = -b/4 * ∑ j, p j * v j) : Hd ≤ 0 := by
  have h := stable v
  simp_rw [current, mul_assoc b] at h
  rw [← Finset.mul_sum] at h
  rw [evol]
  linarith

theorem stiff_peak (b rho c : ℝ) (hb : 0 < b) (hr : 0 < rho) (hc : c < 1) :
    0 < -b*rho/2 * beta c 1 := by
  have h : beta c 1 = -(1-c)^2 := by unfold beta; ring
  rw [h, show (-b*rho/2)*(-(1-c)^2) = b*rho/2*(1-c)^2 by ring]
  have : 0 < 1-c := by linarith
  positivity

-- E and B volume constraints; r · y = gamma p^2 / T^2.
theorem same_constraint (D V T r y gamma p : ℝ)
    (hV : V ≠ 0) (hT : T ≠ 0) (rel : r*y*T^2 = gamma*p^2) :
    D/(T*V) - r*(T*V)*y = (D/V-gamma*V*p^2)/T := by
  field_simp
  linear_combination -V^2 * rel

def curvature (a m z : ℝ) := a+z-2*m
theorem affine_blind (a m z u v x d : ℝ) :
    curvature (a+u+v*(x-d)) (m+u+v*x) (z+u+v*(x+d)) =
    curvature a m z := by unfold curvature; ring

theorem three_errors (a m z e : ℝ)
    (A : |a| ≤ e) (M : |m| ≤ e) (Z : |z| ≤ e) :
    |curvature a m z| ≤ 4*e := by
  unfold curvature
  obtain ⟨aa,ab⟩ := abs_le.mp A
  obtain ⟨ma,mb⟩ := abs_le.mp M
  obtain ⟨za,zb⟩ := abs_le.mp Z
  exact abs_le.mpr ⟨by linarith, by linarith⟩

-- The inverse-cube reading multiplied by volume is constant.
theorem triple_ratio (lo mid hi w u v a : ℝ)
    (hm : mid ≠ 0) (hu : u ≠ 0)
    (left : lo*w^3 = mid*u^3) (right : hi*v^3 = mid*u^3)
    (ratio : mid^2 = a*(lo*hi)) :
    (w*v/u^2)^3 = a := by
  have eq : ((w*v/u^2)^3 - a) * mid^2 * u^6 = 0 := by
    field_simp
    linear_combination a * hi * v^3 * left + a * mid * u^3 * right + w^3*v^3 * ratio
  exact sub_eq_zero.mp ((mul_eq_zero.mp ((mul_eq_zero.mp eq).resolve_right
    (pow_ne_zero 6 hu))).resolve_right (pow_ne_zero 2 hm))

-- a,b are the nonnegative rest and radiation loads at the minimum,
-- t = exp(-s/3). Then loads away from the minimum involve inverse
-- powers, while the density numerator has only positive powers.
theorem minimum_margin (a b t : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : 0 ≤ t) (hu : t ≤ 1) :
    1 - t^6 ≤ (1+a+b) - (t^6+a*t^3+b*t^4) := by
  have h3 := pow_le_one₀ ht hu (n := 3)
  have h4 := pow_le_one₀ ht hu (n := 4)
  linarith [mul_le_mul_of_nonneg_left h3 ha, mul_le_mul_of_nonneg_left h4 hb]

theorem intervals_disjoint (E B u v e gap lo : ℝ)
    (ein : lo ≤ E) (turn : B ≤ lo - gap)
    (eerr : |u-E| ≤ 4*e) (berr : |v-B| ≤ 4*e)
    (room : 8*e < gap) : v < u := by
  linarith [(abs_le.mp eerr).1, (abs_le.mp berr).2]
end
end BO104

#print axioms BO104.through_divergence
#print axioms BO104.scalar_response
#print axioms BO104.cross_vanishes
#print axioms BO104.scale_rigid
#print axioms BO104.shift
#print axioms BO104.lapse
#print axioms BO104.flat_law
#print axioms BO104.factor_deriv
#print axioms BO104.peak_mismatch
#print axioms BO104.no_turn
#print axioms BO104.focusing
#print axioms BO104.stiff_peak
#print axioms BO104.same_constraint
#print axioms BO104.affine_blind
#print axioms BO104.three_errors
#print axioms BO104.triple_ratio
#print axioms BO104.minimum_margin
#print axioms BO104.intervals_disjoint
