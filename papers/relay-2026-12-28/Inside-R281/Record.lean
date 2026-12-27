import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record281
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

section
theorem filter {K X Y u v w : ℝ} (h : K ≤ X+Y)
    (hx : 0 ≤ X) (hy : 0 ≤ Y) (hu : 0 ≤ u) (hv : u ≤ v) (hw : u ≤ w) :
    u*K ≤ v*X + w*Y := by
  calc
   _ ≤ u*(X+Y) := mul_le_mul_of_nonneg_left h hu
   _ = u*X + u*Y := mul_add _ _ _
   _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_right hv hx) (mul_le_mul_of_nonneg_right hw hy)

theorem filter_exact (u v w : ℝ) (hu : 0 ≤ u) :
    (∀ K X Y : ℝ, K ≤ X+Y → 0 ≤ X → 0 ≤ Y → u*K ≤ v*X + w*Y) ↔ u ≤ v ∧ u ≤ w := by
  constructor
  · intro h
    constructor
    · simpa using h 1 1 0 (by simp) (by simp) le_rfl
    · simpa using h 1 0 1 (by simp) le_rfl (by simp)
  · rintro ⟨hv,hw⟩ K X Y h hx hy
    exact filter h hx hy hu hv hw

theorem cauchy_pair (x y u v : ℝ) :
    (x*u+y*v)^2 + (x*v-y*u)^2 = (x^2+y^2)*(u^2+v^2) := by ring

theorem tail {K x y u v : ℝ} (hk : 0 ≤ K) (h : K ≤ x*u+y*v) :
    K^2 ≤ (x^2+y^2)*(u^2+v^2) := by
  rw [← cauchy_pair]
  exact (pow_le_pow_left₀ hk h 2).trans (le_add_of_nonneg_right (sq_nonneg _))

theorem exact_tail (x y t : ℝ) :
    (x*(t*x)+y*(t*y))^2 = (x^2+y^2)*((t*x)^2+(t*y)^2) := by ring

theorem dark_obstruction {K x y u v : ℝ} (h : K ≤ x*u+y*v)
    (hx : x = 0) (hy : y = 0) : K ≤ 0 := by
  simpa [hx,hy] using h

theorem raw_budget {K X Y R : ℝ} (h : K^2 ≤ X*Y)
    (hx : 0 ≤ X) (hp : X+Y+R ≤ 1) : K^2 ≤ X*(1-X-R) := by
  exact h.trans (mul_le_mul_of_nonneg_left (by linarith) hx)

theorem confidence {K X Y R kn xu rn : ℝ} (h : K^2 ≤ X*Y)
    (hx : 0 ≤ X) (hp : X+Y+R ≤ 1) (hz : 0 ≤ kn)
    (hkn : kn ≤ K) (hu : X ≤ xu) (hl : rn ≤ R) (hcap : 2*xu+rn ≤ 1) :
    kn^2 ≤ xu*(1-xu-rn) := by
  calc
   _ ≤ K^2 := pow_le_pow_left₀ hz hkn 2
   _ ≤ X*(1-X-R) := raw_budget h hx hp
   _ ≤ X*(1-X-rn) := mul_le_mul_of_nonneg_left (by linarith) hx
   _ ≤ _ := by nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ 1-xu-X-rn by linarith)]

theorem curvature (a b x s : ℝ) :
    a*(x+s)^2 + b*(x+s) + (a*(x-s)^2 + b*(x-s)) -
     2*(a*x^2+b*x) = 2*a*s^2 := by ring

theorem quadratic_room {a : ℝ} (ha : 0 ≤ a) (b x s : ℝ) :
    2*(a*x^2+b*x) ≤ a*(x+s)^2 + b*(x+s) + (a*(x-s)^2+b*(x-s)) := by
  apply sub_nonneg.mp
  rw [curvature]
  positivity

theorem integer_drop {i j k : ℕ} (hk : 0 < k) (h : j*j ≤ i*k)
    (hd : j ≥ 2*k) : i ≥ 2*j := by
  apply le_of_mul_le_mul_right _ hk
  nlinarith [Nat.mul_le_mul_left j hd]

theorem plateau {i j k : ℕ} (hp : 0 < j) (h : j*j ≤ i*k)
    (heq : i = j) : j ≤ k := by
  rw [heq] at h
  exact le_of_mul_le_mul_left h hp

end

section
variable {𝕜 V W : Type} [Field 𝕜] [AddCommGroup V] [Module 𝕜 V] [FiniteDimensional 𝕜 V]
    [AddCommGroup W] [Module 𝕜 W] [FiniteDimensional 𝕜 W]

theorem kernel_budget (L : V →ₗ[𝕜] W) :
    Module.finrank 𝕜 V ≤ Module.finrank 𝕜 W + Module.finrank 𝕜 (LinearMap.ker L) := by
  have a := L.finrank_range_add_finrank_ker
  have b := (LinearMap.range L).finrank_le
  omega

theorem low_null (L : V →ₗ[𝕜] W) (h : Module.finrank 𝕜 W < Module.finrank 𝕜 V) :
    ∃ x : V, x ≠ 0 ∧ L x = 0 := by
  have a := kernel_budget L
  have b : 0 < Module.finrank 𝕜 (LinearMap.ker L) := by omega
  have c : Nontrivial (LinearMap.ker L) := Module.finrank_pos_iff.mp b
  obtain ⟨x,hx⟩ := exists_ne (0 : LinearMap.ker L)
  exact ⟨x,fun h0 => hx (Subtype.ext h0),x.property⟩

theorem four (L : V →ₗ[𝕜] W) (h : Module.finrank 𝕜 W = 3)
    (k : 4 ≤ Module.finrank 𝕜 V) : ∃ x : V, x ≠ 0 ∧ L x = 0 :=
  low_null L (by omega)

theorem six (L : V →ₗ[𝕜] W) (h : Module.finrank 𝕜 W = 3)
    (k : 6 ≤ Module.finrank 𝕜 V) : 3 ≤ Module.finrank 𝕜 (LinearMap.ker L) := by
  have := kernel_budget L
  omega

theorem seven (L : V →ₗ[𝕜] W) (h : Module.finrank 𝕜 W = 3)
    (k : 7 ≤ Module.finrank 𝕜 V) : 4 ≤ Module.finrank 𝕜 (LinearMap.ker L) := by
  have := kernel_budget L
  omega
end

theorem quaternion (a b c d : ℝ) :
    ((a:ℂ)+Complex.I*b)*(a-Complex.I*b) -
    ((c:ℂ)+Complex.I*d)*(-c+Complex.I*d) =
    ((a^2+b^2+c^2+d^2:ℝ):ℂ) := by
  push_cast
  linear_combination -(↑b^2+↑d^2)*(Complex.I_sq)

theorem row_orthogonal (a b c d : ℝ) :
    ((a:ℂ)+Complex.I*b)*(-c-Complex.I*d) +
    ((c:ℂ)+Complex.I*d)*(a+Complex.I*b) = 0 := by ring

theorem factor (a b c d f g x y z t : ℂ) (ht : t^2 = f^2-d*g) (hd : d ≠ 0) :
    a*x^2+2*b*x*y+2*c*x*z+d*y^2+2*f*y*z+g*z^2 =
    x*(a*x+2*b*y+2*c*z)+(d*y+(f+t)*z)*(y+((f-t)/d)*z) := by
  apply mul_left_cancel₀ hd
  rw [show d*(x*(a*x+2*b*y+2*c*z)+(d*y+(f+t)*z)*(y+(f-t)/d*z)) =
       d*x*(a*x+2*b*y+2*c*z)+(d*y+(f+t)*z)*(d*y+d*((f-t)/d)*z) by ring]
  rw [mul_div_cancel₀ _ hd]
  linear_combination z^2*ht

theorem signed_order (a b c d : ℂ) (h : a*d = b*c) :
    a*d - b*c = 0 := sub_eq_zero.mpr h

theorem gate (z : ℂ) :
    (-1/2:ℂ)*(z/2) - (1/2:ℂ)*(-1/2) = (1-z)/4 := by ring

theorem grouped (s t u v : ℂ) :
    (s*u)*(t*v) - (s*v)*(t*u) = 0 := by ring

theorem split (w u v z a b c d : ℂ) (h : w*z = u*v-(a*d-b*c))
    (hw : w = 0) (hu : u = 0) : a*d-b*c = 0 := by
  rw [hw,hu,zero_mul,zero_mul,zero_sub] at h
  exact neg_eq_zero.mp h.symm

theorem phase_same_counts {z : ℂ} (h : ‖z‖ = 1) :
    ‖z/2‖ = ‖(1:ℂ)/2‖ := by
  rw [Complex.norm_div,Complex.norm_div,h,norm_one]

theorem exact_gate (z : ℂ) :
    2*‖(-1/2:ℂ)*(z/2) - (1/2:ℂ)*(-1/2)‖ = ‖(1:ℂ)-z‖ / 2 := by
  rw [gate,Complex.norm_div]
  norm_num
  ring

theorem thermal_ratio (a b x t : ℝ) :
    (a*(x-t)^2+b*(x-t))+(a*(x+t)^2+b*(x+t)) =
      2*(a*x^2+b*x)+2*a*t^2 := by ring

theorem calibration_real (p q x : ℝ) :
    (p+q+2*x)/2 - (p+q)/2 = x := by ring

theorem calibration_imag (p q x : ℝ) :
    (p+q)/2 - (p+q-2*x)/2 = x := by ring

theorem strength_fraction {p d c k : ℝ} (h : k ≤ d+c+p/2) :
    2*(k-d-c) ≤ p := by linarith

theorem step_loss {r v k : ℝ} (hv : 0 ≤ v) (hk : v ≤ 2*k)
    (h : k^2 ≤ r) : v^2 ≤ 4*r := by
  have hp := pow_le_pow_left₀ hv hk 2
  nlinarith

theorem bell_test {k r p : ℝ} (h : r*(3*p-2) ≤ 2*k) :
    r*(3*p-2)/2 ≤ k := by linarith

theorem fractional_budget {k a c R : ℝ} (h : 0 < a+c)
    (hk : k^2 ≤ (a+c)*(1-a-c-R)) :
    k^2/(a+c) ≤ 1-a-c-R := by
  rw [div_le_iff₀ h,mul_comm]
  exact hk

theorem gate_from_dark (a b c d : ℂ) (h : a*d ≠ b*c) :
    a*d-b*c ≠ 0 := sub_ne_zero.mpr h

section
def hit (x y z w l h : ℝ) := x+y*h+z*l+w*x

theorem two_beat_loss {x y z w : ℝ} (l h : ℝ) (n : x+y+z+w = 1) :
    1-hit x y z w l h = y*(1-h)+z*(1-l)+w*(1-x) := by
  unfold hit
  linear_combination -n

theorem empty_twice {x y z w l h : ℝ} (hy : 0 ≤ y) (hz : 0 ≤ z) (hw : 0 ≤ w)
    (hl : l ≤ 1) (hh : h ≤ 1) (n : x+y+z+w = 1) :
    w^2 ≤ 1-hit x y z w l h := by
  rw [two_beat_loss l h n]
  nlinarith [mul_nonneg hy (sub_nonneg.mpr hh),
    mul_nonneg hz (sub_nonneg.mpr hl),mul_nonneg hw (add_nonneg hy hz)]

theorem empty_zero {x y z w l h : ℝ} (hy : 0 ≤ y) (hz : 0 ≤ z) (hw : 0 ≤ w)
    (hl : l ≤ 1) (hh : h ≤ 1) (n : x+y+z+w = 1)
    (s : hit x y z w l h = 1) : w = 0 := by
  have p := empty_twice hy hz hw hl hh n
  rw [s] at p
  nlinarith

theorem both_swap {x y z w l h : ℝ} (hy : 0 < y) (hz : 0 < z) (hw : 0 ≤ w)
    (hl : l ≤ 1) (hh : h ≤ 1) (n : x+y+z+w = 1) (s : hit x y z w l h = 1) :
    l=1 ∧ h=1 ∧ w=0 := by
  have e := empty_zero hy.le hz.le hw hl hh n s
  have a := two_beat_loss l h n
  rw [s,e] at a
  have p := mul_nonneg hy.le (sub_nonneg.mpr hh)
  have q := mul_nonneg hz.le (sub_nonneg.mpr hl)
  have v : z*(1-l) = 0 := by linarith
  have u : y*(1-h) = 0 := by linarith
  have v' := (mul_eq_zero.mp v).resolve_left hz.ne'
  have u' := (mul_eq_zero.mp u).resolve_left hy.ne'
  exact ⟨by linarith,by linarith,e⟩

theorem split_balance {x u v : ℝ} (n : x+u^2+v^2 = 1) :
    1-x-2*u*v=(u-v)^2 := by linear_combination -n

theorem concurrence_limit {x u v : ℝ} (n : x+u^2+v^2 = 1) :
    2*u*v ≤ 1-x := by
  linarith [split_balance n,sq_nonneg (u-v)]

theorem sharp_bell {x u v : ℝ} (n : x+u^2+v^2 = 1) (hx : 0 ≤ x) (c : 2*u*v=1) :
    x=0 ∧ u=v := by
  have p := concurrence_limit n
  have s := split_balance n
  exact ⟨by linarith,by nlinarith [sq_nonneg (u-v)]⟩

theorem transfer_floor {p y h e : ℝ} (hp : 0 < p) (he : 0 ≤ e)
    (hh : 0 ≤ h) (out : y*h=p) (loss : y*(1-h) ≤ e) : p/(p+e) ≤ h := by
  apply (div_le_iff₀ (by positivity : 0 < p+e)).mpr
  have hy : y ≤ p+e := by linarith
  nlinarith [mul_le_mul_of_nonneg_left hy hh]

theorem pulse_obstruction {a b c d r : ℂ} (w : r*c*d = 0) :
    (r*a*d)*(r*c*b) = 0 := by
  rw [show (r*a*d)*(r*c*b) = r*a*b*(r*c*d) by ring,w,mul_zero]

theorem feed_product {l h : ℝ} :
    l*h+l*(1-h)+(1-l)*h+(1-l)*(1-h)=1 := by ring
end

section
theorem pointwise {D X R : ℝ} (h : 4*D^2 ≤ X) (hx : 0 ≤ X)
    (hr : X + R ≤ 3/4) : D^2 ≤ X * (1-X-R) := by
  nlinarith [mul_le_mul_of_nonneg_left hr hx]

theorem det_chart (a b c d : ℂ) :
    (b/2)*(d/2)-((c+a)/2)*((c-a)/2) = (a^2+b*d-c^2)/4 := by ring

theorem chart_rank :
    (!![(0:ℂ),0,1/8;0,-1/4,0;1/8,0,0]).det = 1/256 := by
  rw [Matrix.det_fin_three]
  norm_num

theorem anisotropic {x y z : ℝ} (hy : 0 ≤ y) (h : x+y+z=1) (b : z ≤ 1/2) :
    1/8 ≤ x/4+y/2 := by linarith

theorem overlap_cap {p f a : ℝ} (hp : 0 ≤ p)
    (h : a ≤ p*(1-f)) (b : 1/8 ≤ f) : 8*a ≤ 7*p := by nlinarith

theorem leakage_relax {l d u v a : ℝ} (hl : 0 ≤ l) (hd : 0 ≤ d)
    (h : l/8 ≤ u+d/2+v) (hu : 2*u^2 ≤ l*d) (hv : v^2 ≤ 3*a) :
    l ≤ 40*d + 768*a + 1/4 := by
  have p : u ≤ l/16+2*d := by
    by_contra! n
    nlinarith [sq_nonneg (l-32*d),mul_self_lt_mul_self (show 0 ≤ l/16+2*d by positivity) n]
  nlinarith [sq_nonneg (v-1/32)]
end
section
/-- The obstruction holds for arbitrary complex coefficients, even at tiny scale. -/
theorem no_binary_product (a b c d e f k : ℂ)
    (h : ∀ x y z : ℂ, (a*x+b*y+c*z)*(d*x+e*y+f*z)=k*(x*z-y^2)) :
    k = 0 := by
  by_contra ne
  have h1 := h 1 0 0
  have h2 := h 0 1 0
  have h3 := h 0 0 1
  have h12 := h 1 1 0
  have h13 := h 1 0 1
  simp at h1 h2 h3 h12 h13
  have be : b*e ≠ 0 := by rw [h2]; exact neg_ne_zero.mpr ne
  have bn := left_ne_zero_of_mul be
  have en := right_ne_zero_of_mul be
  have H : a = 0 ∧ d = 0 := by
    rcases h1 with ha | hd
    · refine ⟨ha, ?_⟩
      rw [ha, zero_add] at h12
      have eq : b*d = 0 := by linear_combination h12 - h2
      exact (mul_eq_zero.mp eq).resolve_left bn
    · refine ⟨?_, hd⟩
      rw [hd, zero_add] at h12
      have eq : a*e = 0 := by linear_combination h12 - h2
      exact (mul_eq_zero.mp eq).resolve_right en
  rw [H.1,H.2,zero_add,zero_add] at h13
  exact ne (h13.symm.trans (mul_eq_zero.mpr h3))

theorem branch_impossible (a b c d e f s : ℂ)
    (h : ∀ x y z : ℂ, (a*x+b*y+c*z)*(d*x+e*y+f*z) =
      -((s*x/2)*(s*z/2)-(s*y/2)*(s*y/2))) : s = 0 := by
  have hz := no_binary_product a b c d e f (-(s^2)/4)
    (fun x y z => by rw [h]; ring)
  by_contra ne
  exact (div_ne_zero (neg_ne_zero.mpr (pow_ne_zero 2 ne)) (by norm_num : (4:ℂ) ≠ 0)) hz

theorem source_columns (p q : ℝ) (hp : p^2 = 1/2) (hq : q^2 = 3/4) :
    let W := !![(1:ℝ)/2,0,0;0,1/2,0;1/2,0,0;0,1/2,0;0,1/2,0;0,0,1/2;p,0,0;0,1/2,0;0,0,q]
    W.transpose * W = 1 := by
  dsimp
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply] <;>
    nlinarith
end

structure Row where
  a : ℂ
  b : ℂ
  c : ℂ

def Row.run (l : Row) (x y z : ℂ) := l.a*x + l.b*y + l.c*z

section
variable {ι : Type} [Fintype ι]
theorem vanish (f : ι → ℂ) (h : ∑ i, ‖f i‖^2 = 0) (i : ι) : f i = 0 := by
  have v : ‖f i‖^2 ≤ ∑ j, ‖f j‖^2 :=
    Finset.single_le_sum (f := fun j => ‖f j‖^2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ i)
  rw [h] at v
  exact norm_eq_zero.mp (by nlinarith [norm_nonneg (f i)])


def dark (f : ι → ℂ) := ∑ i, ‖f i‖^2 = 0

/-- In a finite refined ensemble the forbidden probabilities at four
preparations cannot all vanish if the first input ever gives 00. -/
theorem four_settings (a b c d u v w z : ι → Row)
    (gauss : ∀ i x y r, (w i).run x y r * (z i).run x y r =
      (u i).run x y r * (v i).run x y r - ((a i).run x y r * (d i).run x y r -
      (b i).run x y r * (c i).run x y r))
    (ua : dark fun i => (u i).a) (ub : dark fun i => (u i).b)
    (uc : dark fun i => (u i).c)
    (ba : dark fun i => (b i).a) (ca : dark fun i => (c i).a)
    (da : dark fun i => (d i).a)
    (ab : dark fun i => (a i).b) (db : dark fun i => (d i).b)
    (bcEq : dark fun i => (b i).b - (c i).b)
    (ac : dark fun i => (a i).c) (bc : dark fun i => (b i).c)
    (cc : dark fun i => (c i).c)
    (h1 : dark fun i => (a i).run 1 1 1 - (b i).run 1 1 1)
    (h2 : dark fun i => (a i).run 1 1 1 - (d i).run 1 1 1) :
    ∑ i, ‖(a i).a‖^2 = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  have p := vanish _ h1 i
  have q := vanish _ h2 i
  have n := vanish _ bcEq i
  have g := gauss i
  simp only [Row.run, vanish _ ua i, vanish _ ub i, vanish _ uc i,
    vanish _ ba i, vanish _ ca i, vanish _ da i, vanish _ ab i,
    vanish _ db i, vanish _ ac i, vanish _ bc i, vanish _ cc i,
    zero_mul, mul_one, zero_add, add_zero, zero_sub, sub_eq_zero] at p q g n
  have h : (a i).a = 0 := by
    have h0 : -((a i).a^2) = 0 := by
      apply no_binary_product (w i).a (w i).b (w i).c (z i).a (z i).b (z i).c
      intro x y r
      rw [g, ← q, ← n, ← p]
      ring
    by_contra hne
    exact (pow_ne_zero 2 hne) (neg_eq_zero.mp h0)
  simp [h]
end

theorem local_leakage {l d r s a : ℝ} (hl : l ≤ 40*d + 768*(4*a) + 1/4)
    (ht : l+d=4*r) (hd : d ≤ 33*s) :
    4*r ≤ 1353*s+3072*a+1/4 := by linarith
end

#print axioms filter
#print axioms filter_exact
#print axioms cauchy_pair
#print axioms tail
#print axioms exact_tail
#print axioms dark_obstruction
#print axioms raw_budget
#print axioms confidence
#print axioms curvature
#print axioms quadratic_room
#print axioms integer_drop
#print axioms plateau
#print axioms kernel_budget
#print axioms low_null
#print axioms four
#print axioms six
#print axioms seven
#print axioms quaternion
#print axioms row_orthogonal
#print axioms factor
#print axioms signed_order
#print axioms gate
#print axioms grouped
#print axioms split
#print axioms phase_same_counts
#print axioms exact_gate
#print axioms thermal_ratio
#print axioms calibration_real
#print axioms calibration_imag
#print axioms strength_fraction
#print axioms step_loss
#print axioms bell_test
#print axioms fractional_budget
#print axioms gate_from_dark
#print axioms two_beat_loss
#print axioms empty_twice
#print axioms empty_zero
#print axioms both_swap
#print axioms split_balance
#print axioms concurrence_limit
#print axioms sharp_bell
#print axioms transfer_floor
#print axioms pulse_obstruction
#print axioms feed_product
#print axioms pointwise
#print axioms det_chart
#print axioms chart_rank
#print axioms anisotropic
#print axioms overlap_cap
#print axioms leakage_relax
#print axioms no_binary_product
#print axioms branch_impossible
#print axioms source_columns
#print axioms vanish
#print axioms four_settings
#print axioms local_leakage
end Record281
