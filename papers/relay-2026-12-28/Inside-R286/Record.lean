import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record286
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

/- What two short histories fix. -/
theorem same_hold {u a b : ℂ} (hu : u ≠ 0) (h : a*u = u*b) : a=b := by
  rw [mul_comm u] at h
  exact mul_right_cancel₀ hu h

theorem link_gauge {a b t v : ℂ} (ht : t ≠ 0) (h : a*b=t^2) :
    a*v=t*(a*v/t) ∧ b*(a*v/t)=t*v := by
  constructor
  · field_simp
  · field_simp
    linear_combination v*h

theorem transfer {a b v w k : ℝ} (hv : 0 < v) (hw : 0 < w) (hk : 0 < k)
    (x : a^2=w/(k*v)) (y : b^2=v/(k*w)) :
    (a*b*k)^2=1 := by
  rw [mul_pow, mul_pow, x,y]
  field_simp

theorem positive_transfer {x : ℝ} (pos : 0 ≤ x) (eq : x^2=1) : x=1 := by
  nlinarith

theorem common_weight {ι : Type} [Fintype ι] (f g : ι → ℝ) (k l : ℝ)
    (pos : 0 < ∑ i, f i * g i)
    (h : ∑ i, (k*f i)*g i = ∑ i, f i*(l*g i)) : k=l := by
  apply mul_right_cancel₀ (ne_of_gt pos)
  rw [Finset.mul_sum, Finset.mul_sum]
  convert h using 1
  · apply Finset.sum_congr rfl
    intro i _
    ring
  · apply Finset.sum_congr rfl
    intro i _
    ring

theorem profile_step {a b c u v w k r : ℝ}
    (p : a+2*b+c=k*b) (q : u+2*v+w=k*v)
    (x : a=r*u) (y : b=r*v) : c=r*w := by
  rw [x,y] at p
  linear_combination p - r*q

theorem balanced_reverse {u v a b k : ℝ}
    (x : k*a^2*u=v) (y : k*b^2*v=u) (pos : 0<k)
    (p : 0 ≤ a*u) (q : 0 ≤ b*v) : a*u=b*v := by
  have t : (a*u)^2=(b*v)^2 := by
    apply mul_left_cancel₀ (ne_of_gt pos)
    linear_combination u*x - v*y
  nlinarith

/- A real reflection swaps a blank and a unit column. -/
theorem reflector_displacement {E : Type} [AddCommGroup E] [Module ℝ E]
    (m : E →ₗ[ℝ] ℝ) (v x : E) (h : m v = 2) :
    (x - (m x) • v) - m (x - (m x) • v) • v = x := by
  rw [map_sub, map_smul, smul_eq_mul, h]
  rw [show m x - m x * 2 = -(m x) by ring, neg_smul]
  abel

theorem reflector_sends {E : Type} [AddCommGroup E] [Module ℝ E]
    (m : E →ₗ[ℝ] ℝ) (x y : E) (h : m x = 1) :
    x - m x • (x-y) = y := by rw [h,one_smul]; abel

theorem similarity_step {ι : Type} [Fintype ι] (d : ι → ℝ) (hd : ∀ i, d i ≠ 0)
    (A B : Matrix ι ι ℝ) (i j : ι) :
    (∑ k, (d i * A i k / d k) * (d k * B k j / d j)) =
    d i * (A * B) i j / d j := by
  rw [Matrix.mul_apply, Finset.mul_sum, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro k _
  field_simp [hd]

def conjDiag {ι : Type} (d : ι → ℝ) (A : Matrix ι ι ℝ) : Matrix ι ι ℝ :=
  Matrix.of fun i j => d i * A i j / d j

theorem similarity_powers {ι : Type} [Fintype ι] [DecidableEq ι]
    (d : ι → ℝ) (hd : ∀ i, d i ≠ 0)
    (A : Matrix ι ι ℝ) (t : ℕ) :
    (conjDiag d A)^t = conjDiag d (A^t) := by
  induction t with
  | zero =>
    rw [pow_zero, pow_zero]
    ext i j
    by_cases h : i=j
    · subst j
      simp [conjDiag,hd]
    · simp [conjDiag,Matrix.one_apply,h]
  | succ t ih =>
    rw [pow_succ,ih,pow_succ]
    ext i j
    exact similarity_step d hd (A^t) A i j

theorem diagonal_vector {ι : Type} [Fintype ι] (d : ι → ℝ)
    (hd : ∀ i, d i ≠ 0) (A : Matrix ι ι ℝ) (x : ι → ℝ) (c : ℝ)
    (hx : ∀ i, ∑ j, A i j * x j = c*x i) (i : ι) :
    ∑ j, (conjDiag d A) i j * (d j * x j) = c*(d i*x i) := by
  calc
    _ = d i * ∑ j, A i j * x j := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro j _
      simp only [conjDiag,Matrix.of_apply]
      field_simp [hd]
    _ = _ := by rw [hx]; ring

theorem total_slice {s q i j : ℤ} (p : 0 ≤ i) (r : i ≤ s)
    (t : 0 ≤ j) (u : j ≤ s) (e : i+j=q) :
    max 0 (q-s) ≤ i ∧ i ≤ min s q := by omega

theorem width_slice {s q : ℤ} :
    min s q - max 0 (q-s) = s - |q-s| := by
  rw [abs_eq_max_neg]
  omega

theorem threshold6 {b : ℝ} (hb : b^2=3)  :
    (2+b)^12 < 20 * 3^12 := by
  have h : b < 2 := by nlinarith
  have e : (2+b)^12 = 3650401 + 2107560*b := by
    linear_combination (1215435*b^0+694328*b^1+382617*b^2+193896*b^3+85299*b^4+30840*b^5+8721*b^6+1832*b^7+267*b^8+24*b^9+1*b^10)*hb
  linarith

theorem threshold7 {b : ℝ} (hb : b^2=3) (p : 0 ≤ b) :
    (2+b)^14 > 20 * 3^14 := by
  have h : 8/5 < b := by nlinarith
  have e : (2+b)^14 = 50843527 + 29354524*b := by
    linear_combination (16942381*b^0+9746612*b^1+5523215*b^2+3000380*b^3+1499397*b^4+658452*b^5+243543*b^6+73052*b^7+17117*b^8+2996*b^9+367*b^10+28*b^11+1*b^12)*hb
  linarith


/- A row which still sees a closed source cannot see both sides of the guard. -/
theorem guard_keeps {x d a b : ℤ} (p : -d ≤ x) (q : x ≤ d)
    (u : a ≤ x) (v : x ≤ b) : a ≤ d ∧ -d ≤ b := by omega

theorem guard_confines {x d a b w : ℤ} (p : a ≤ d) (q : -d ≤ b)
    (u : a ≤ x) (v : x ≤ b) (r : b-a ≤ w) :
    -d-w ≤ x ∧ x ≤ d+w := by omega

theorem one_stock {x y s d w : ℤ} (h : x=y+s) (p : 0 ≤ s) (q : s ≤ w)
    (j : -d ≤ x) (k : x ≤ d) : -d-w ≤ y ∧ y ≤ d := by omega

theorem double_stock {x y s d w : ℤ} (h : x=y+s) (p : 0 ≤ s) (q : s ≤ w)
    (j : -d-w ≤ y) (k : y ≤ d) (l : w ≤ d) : -2*d ≤ x ∧ x ≤ 2*d := by omega

theorem sum_guard {ι : Type} [Fintype ι] (r a b : ι → ℂ) (c : ℂ)
    (h : ∀ i, r i ≠ 0 → b i = c*a i) :
    ∑ i, r i*b i = c*∑ i, r i*a i := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  by_cases t : r i=0
  · simp [t]
  · rw [h i t]; ring

theorem guard_equivalence {ι : Type} [Fintype ι] (r a b : ι → ℂ) (c : ℂ) (hc : c ≠ 0)
    (h : ∀ i, r i ≠ 0 → b i = c*a i) :
    (∑ i, r i*b i = 0) ↔ (∑ i, r i*a i = 0) := by
  rw [sum_guard r a b c h]
  simp [hc]

theorem drop_unseen {ι : Type} [Fintype ι] (r x : ι → ℂ)
    (h : ∀ i, x i ≠ 0 → r i = 0) :
    ∑ i, r i*x i = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  by_cases t : x i=0
  · simp [t]
  · simp [h i t]

/- Rational packing and service accounts. -/
theorem packed_injective {r r' s s' : ℕ}
    (h : s ≤ 1) (k : s' ≤ 1) (u : (2*r+s)/3 = (2*r'+s')/3)
    (v : (2*r+s)%3 = (2*r'+s')%3) : r=r' ∧ s=s' := by omega

theorem packed_shrinks {r s : ℕ} (h : s ≤ 1) :
    3*((2*r+s)/3) ≤ 2*r+1 := by omega

theorem last_code {r s : ℕ} (h : s ≤ 1) (k : r ≤ 1)
    (u : (2*r+s)/3 ≠ 0) : r=1 ∧ s=1 ∧ (2*r+s)%3=0 := by omega

theorem one_turn_gain {v d : ℝ} (p : 0 ≤ v) (q : v ≤ d/2) (h : 0<d) :
    let z := v/(64*d)
    (1-3*z/4)*(1-3*z/4+3*z) ≥ 1+z := by
  dsimp
  have x : v/(64*d) ≤ 1/128 := by field_simp; linarith
  have y : 0 ≤ v/(64*d) := by positivity
  nlinarith [mul_nonneg y (sub_nonneg.mpr x)]

theorem signed_step {c y : ℝ} (h : y^2 = 1) :
    -c*y = (1+c^2-(c+y)^2)/2 := by linarith

theorem potential_step (H r A B c : ℤ) :
    H*(A+c)+(H-(r+1))*B = H*A+(H-r)*B+(H*c-B) := by ring

theorem service_sector (x y b : ℝ) :
    b*x + 2*(-b*(x+y)/2) + b*y = 0 := by ring

theorem bit_rev {b c : ℕ} (e : b/2=c/2) (f : b%2=c%2) : b=c := by omega

theorem dephased_record {ι : Type} [Fintype ι] (p : ι → ℝ) (m : ℝ)
    (h : ∀ i, 0 ≤ p i) (b : ∀ i, p i ≤ m) (n : ∑ i, p i = 1) :
    ∑ i, (p i)^2 ≤ m := by
  calc
    _ ≤ ∑ i, m*p i := by
      apply Finset.sum_le_sum
      intro i _
      rw [sq]
      exact mul_le_mul_of_nonneg_right (b i) (h i)
    _ = m := by rw [← Finset.mul_sum,n,mul_one]

/- Perfect return at one contact fixes the state. The abstract map f extracts
   the intermediate blank component after undoing the receiver. -/
theorem one_return {A B : Type} [AddCommGroup A] [Module ℂ A]
    [AddCommGroup B] [Module ℂ B]
    (source receiver : A →ₗ[ℂ] B) (f : B →ₗ[ℂ] A) (t : ℂ) (ht : t ≠ 0)
    (hs : ∀ a, f (source a) = t • a)
    (hr : ∀ a, f (receiver a) = t • a)
    (x y : A) (h : source x = receiver y) : x=y := by
  have r := congrArg f h
  rw [hs,hr] at r
  exact smul_right_injective A ht r

theorem reverse_unique {A : Type} [AddCommGroup A] [Module ℂ A]
    (f g : A) (a : ℂ) (ha : a ≠ 0) (h : a • f=a • g) : f=g :=
  smul_right_injective A ha h

theorem error_projection {t p v z : ℝ} (h : t*v=z)
    (e : z^2 ≤ (1-t^2)*(1-p)) : t^2*v^2 ≤ (1-t^2)*(1-p) := by
  rw [← mul_pow,h]
  exact e

theorem unique_positive {ι : Type} [Fintype ι] (u : ι → ℝ) (h : ι → ℝ)
    (c : ℝ) (eq : ∀ i, u i = c * h i) (hp : ∑ i, h i = 1)
    (up : ∑ i, u i = 1) (i : ι) : u i = h i := by
  simp_rw [eq, ← Finset.mul_sum, hp, mul_one] at up
  rw [eq, up,one_mul]

theorem conditional_limit {p z : ℝ} (hp : p ≤ 1/3)
    (a : z ≤ p+(1-p)*(1/20)) :
    z + 1/20 ≤ 5/12 := by linarith

theorem tail_calibration {q e : ℝ} (h : 1-e ≤ q) (d : e ≤ 1/20) :
    19/20 ≤ q := by linarith

theorem trial_tail : 1000 * 1711533355712890625 < (2271857773302207479808 : ℕ) ∧
    1000 * 24388463219573584882665789 < (41943040000000000000000000000 : ℕ) := by
  decide +kernel

end

#print axioms same_hold
#print axioms link_gauge
#print axioms transfer
#print axioms positive_transfer
#print axioms common_weight
#print axioms profile_step
#print axioms balanced_reverse
#print axioms reflector_displacement
#print axioms reflector_sends
#print axioms similarity_step
#print axioms similarity_powers
#print axioms diagonal_vector
#print axioms total_slice
#print axioms width_slice
#print axioms threshold6
#print axioms threshold7
#print axioms guard_keeps
#print axioms guard_confines
#print axioms one_stock
#print axioms double_stock
#print axioms sum_guard
#print axioms guard_equivalence
#print axioms drop_unseen
#print axioms packed_injective
#print axioms packed_shrinks
#print axioms last_code
#print axioms one_turn_gain
#print axioms signed_step
#print axioms potential_step
#print axioms service_sector
#print axioms bit_rev
#print axioms dephased_record
#print axioms one_return
#print axioms reverse_unique
#print axioms error_projection
#print axioms unique_positive
#print axioms conditional_limit
#print axioms tail_calibration
#print axioms trial_tail
end Record286
