import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Lightcone

/- Algebra of the equal-time light transfer. Derivatives supplied by the paper. -/

theorem focus (l r e y d : ℝ) (h : 0 < l) :
    6*r/l*(e+l/3*y)+2*(l-3)/l*(r*e-d) =
    2*r*(e+y)-2*(l-3)/l*d := by field_simp; ring

theorem redshift_endpoint (T T₁ T₂ Y Y₁ Y₂ r₁ : ℝ) :
    (T₁*Y₁-T*Y₂+T₂*Y-T₁*Y₁)-(r₁+T₂)*Y =
    -T*Y₂-r₁*Y := by ring

theorem flux_inverse (D B N t h k z g : ℝ)
    (hd : D = B + (1-t*h)*z)
    (hn : N = 2*B-g*h-(2*t*h+k)*z) :
    2*D-N = g*h+k*z+2*z := by rw [hd, hn]; ring

theorem inverse_derivative (y h b d z : ℝ) (hz : z=h*b) :
    2*y*(y*h)*b + y^2*d = y^2*(d+2*z) := by rw [hz]; ring

theorem abundance_degeneracy (D z g a t k : ℝ) :
    2*D-2*(z+t)-(g+k)+(a+2*t+k)=2*D-2*z-g+a := by ring

theorem finite_bin_shift (z h q s c g : ℝ) :
    s^2*(-g*h-q*z)-2*c*s*h*z = -(2*s*c*z*h+s^2*(g*h+z*q)) := by ring

theorem radial_variance (l : ℝ) :
    l*(3*l-4)/15-2*l^2/9+l^2/9 = 4*l*(l-3)/45 := by ring

theorem marker_variance (l : ℝ) :
    l*(3*l-4)/15-2*l/3+1=(l-3)*(3*l-5)/15 := by ring

theorem cap_ratio (l : ℝ) (hl : 8 ≤ l) :
    (3*l-5)/(15*(l-3)) ≤ 1/3 := by
  apply (div_le_iff₀ (by linarith : 0 < 15*(l-3))).mpr
  linarith

theorem source_energy (r v h : ℝ) :
    2*r*v+2*v*(-2*h*v-r) = -4*h*v^2 := by ring

theorem scaled_energy (r v p : ℝ) :
    2*r*v+2*v*((p-1)*r)=2*p*r*v := by ring

theorem product_cap (r v : ℝ) :
    |2*r*v| ≤ r^2+v^2 := by
  apply abs_le.mpr
  constructor <;> nlinarith [sq_nonneg (r+v),sq_nonneg (r-v)]

theorem pair_budget (m a b c d e : ℝ)
    (ha : a ≤ m) (hb : -m ≤ b) (hc : c ≤ m) (hd : -m ≤ d) (he : e ≤ m) :
    (a-4*b+6*c-4*d+e)/6 ≤ 8*m/3 := by linarith

theorem conservative_gain (g : ℝ) (hg : 0 ≤ g)
    (h : 10369/10000000 ≤ 8*(g*46/1000000)^2/3) :
    428 < g := by nlinarith

theorem pair_error (e u v w : ℝ) (hu : |u| ≤ e) (hv : |v| ≤ e) (hw : |w| ≤ e^2) :
    |u+v+w| ≤ 2*e+e^2 := by
  linarith [abs_add_le u v,abs_add_le (u+v) w]

theorem fossil_flow (d v l : ℝ) (hv : v=0) (hd : d=l*v) :
    d=0 := by rw [hd,hv,mul_zero]

theorem release (l h hp v u m : ℝ)
    (hg : u = -h*v) (hf : u = -2*h*v-l*m)
    (hd : l*v+hp*v+h*u = 0) : (l+hp-h^2)*v=0 ∧ l*m = -h*v := by
  constructor
  · linear_combination hd - h*hg
  · linarith

/- The redshift/shear statistic and its converse. -/

theorem second_jet (l h hp r v u j : ℝ)
    (hu : u= -2*h*v-l*r) (hj : j= -2*hp*v-2*h*u-l*v) :
    2*(u^2+v*j)+(4*hp+2*h^2+2*l)*v^2=2*(l*r+3*h*v)^2 := by
  rw [hj,hu]; ring

noncomputable def L (l t : ℝ) := 2*t-6/7+4*l/21
noncomputable def M (l t : ℝ) := (l-8)*(6*t-4/3+2*l/9)
noncomputable def J (l : ℝ) := -4*l/21-8/7
noncomputable def B (l t : ℝ) := 6*(t-1)*(l-8)
noncomputable def P (l t : ℝ) := 21*(3*t+1)*L l t+2*M l t

theorem positive_weight (l t : ℝ) (hl : 8 ≤ l) (ht : 0 ≤ t) : 0 < P l t := by
  have x : 0 < L l t := by unfold L; linarith
  have y : 0 ≤ M l t := mul_nonneg (by linarith) (by linarith)
  exact add_pos_of_pos_of_nonneg (mul_pos (by nlinarith) x) (by linarith)

theorem leading (j : ℝ) (hj : 0 ≤ j) :
    1/9-2/3/(2*j+3)+3/((2*j+3)*(2*j+5)) =
    (4*j^2+4*j+12)/(9*(2*j+3)*(2*j+5)) := by
  have h : 0 < 2*j+3 := by linarith
  have k : 0 < 2*j+5 := by linarith
  field_simp
  ring

theorem drop_radial (l t : ℝ) :
    21*(3*t+1)*J l+2*B l t= -84*L l t := by unfold B L J; ring

theorem measured_cross (l t u v a c : ℝ) :
    21*(3*t+1)*((L l t*u-c*J l*v)*a)+2*((M l t*u-c*B l t*v)*a)-
      84*c*(L l t*v*a) = P l t*u*a := by
  unfold P
  linear_combination (-c*v*a)*(drop_radial l t)

theorem recover_vu (g k v u : ℝ) :
    k*v^2-(k*v^2-g*v*u)=g*v*u := by ring

theorem recover_uu (g k i v u : ℝ) :
    (g*u^2-2*k*u*v+i*v^2)+2*k*v*u-i*v^2=g*u^2 := by ring

theorem recover_square (l r u v h a : ℝ) (ha : a=l*r+3*u) :
    a^2+4*u^2+4*h^2*v^2-4*u*a+4*h*v*a-8*h*v*u =
    (u+2*h*v+l*r)^2 := by rw [ha]; ring

theorem one_obstruction (l t r u v h : ℝ) (hl : 8 ≤ l) (ht : 0 ≤ t) :
    P l t*(u+2*h*v+l*r)^2 = 0 ↔ u+2*h*v+l*r = 0 := by
  rw [mul_eq_zero, or_iff_right (ne_of_gt (positive_weight l t hl ht)), sq_eq_zero_iff]

theorem all_obstructions {α : Type} (s : Finset α) (w e : α → ℝ)
    (hp : ∀ i ∈ s, 0 < w i) :
    (∑ i ∈ s, w i*(e i)^2) = 0 ↔ ∀ i ∈ s, e i = 0 := by
  rw [Finset.sum_eq_zero_iff_of_nonneg
      (fun i hi => mul_nonneg (hp i hi).le (sq_nonneg (e i)))]
  constructor
  · intro H i hi
    exact sq_eq_zero_iff.mp ((mul_eq_zero.mp (H i hi)).resolve_left (hp i hi).ne')
  · intro H i hi
    rw [H i hi]
    ring

theorem static_remainder (l : ℝ) :
    P l 0 = 4*l^2/9-20*l/9+10/3 := by unfold P L M; ring

/- Conditional growing tracer and finite-bin Hamilton relation. -/

theorem passive_offset (d b f s : ℝ) (hf : f = d+s) (hb : b*d=f) :
    (b-1)*d=s := by linarith

theorem ratio_slope (x y : ℝ) :
    (4*y/3+4*y^2/7)*(1+2*x/3+x^2/5)-
    (4*x/3+4*x^2/7)*(1+2*y/3+y^2/5) =
    (y-x)*(4/3+4*(x+y)/7+4*x*y/35) := by ring

theorem ratio_unique (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : (4*y/3+4*y^2/7)*(1+2*x/3+x^2/5)=
    (4*x/3+4*x^2/7)*(1+2*y/3+y^2/5)) : y=x := by
  have hp : 0 < 4/3+4*(x+y)/7+4*x*y/35 := by nlinarith [mul_nonneg hx hy]
  have k := ratio_slope x y
  rw [h,sub_self] at k
  exact sub_eq_zero.mp ((mul_eq_zero.mp k.symm).resolve_right hp.ne')

theorem bin_core (a s m c : ℝ) (hs : 0 < s) :
    m-(c+(s^3-a^3)*m)/s^3=(a^3*m-c)/s^3 := by field_simp; ring

theorem core_freedom (a b r k c : ℝ) :
    r*(a-k*(c+b))=r*(a-k*c)-r*k*b := by ring

theorem quadrupole_growth (d b v : ℝ) :
    4*(d+b)*v/3+4*v^2/7=4*d*v/3+4*v^2/7+4*b*v/3 := by ring

end Lightcone

#print axioms Lightcone.focus
#print axioms Lightcone.redshift_endpoint
#print axioms Lightcone.flux_inverse
#print axioms Lightcone.inverse_derivative
#print axioms Lightcone.abundance_degeneracy
#print axioms Lightcone.finite_bin_shift
#print axioms Lightcone.radial_variance
#print axioms Lightcone.marker_variance
#print axioms Lightcone.cap_ratio
#print axioms Lightcone.source_energy
#print axioms Lightcone.scaled_energy
#print axioms Lightcone.product_cap
#print axioms Lightcone.pair_budget
#print axioms Lightcone.conservative_gain
#print axioms Lightcone.pair_error
#print axioms Lightcone.fossil_flow
#print axioms Lightcone.release
#print axioms Lightcone.second_jet
#print axioms Lightcone.positive_weight
#print axioms Lightcone.leading
#print axioms Lightcone.drop_radial
#print axioms Lightcone.measured_cross
#print axioms Lightcone.recover_vu
#print axioms Lightcone.recover_uu
#print axioms Lightcone.recover_square
#print axioms Lightcone.one_obstruction
#print axioms Lightcone.all_obstructions
#print axioms Lightcone.static_remainder
#print axioms Lightcone.passive_offset
#print axioms Lightcone.ratio_slope
#print axioms Lightcone.ratio_unique
#print axioms Lightcone.bin_core
#print axioms Lightcone.core_freedom
#print axioms Lightcone.quadrupole_growth
