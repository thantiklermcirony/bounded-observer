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
namespace Record284
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

/- Scalar and finite-sum certificates. p = weight outside the common span. -/
variable {ι : Type*} [Fintype ι]

theorem reflection_step (a b d : ℕ) (ha : a ≤ d) (hb : b ≤ d) :
    min (a+b+2) (2*d+2-a-b) ≤ d+2 ∧
    a+b+2 ≥ 2 ∧ 2*d+2-a-b ≥ 2 := by omega

theorem reflected_fraction (all hit k base : ℝ)
    (hk : 0 ≤ k) (hh : k ≤ hit) (ha : 0 < all) (hb : all ≤ base) :
    k/base ≤ 1 - (all-hit)/all := by
  rw [← div_self ha.ne', ← sub_div, sub_sub_cancel]
  apply (div_le_div_iff₀ (ha.trans_le hb) ha).mpr
  exact mul_le_mul hh hb ha.le (hk.trans hh)

theorem product_failure (a b : ℝ) (ha : a ≤ 1) (hb : b ≤ 1) :
    1-a + (1-b) ≥ 1-a*b := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

theorem thin_product (k : ℕ) (f : ℕ → ℝ) (n : ℝ)
    (hf : ∀ j < k, 0 ≤ f j ∧ f j ≤ 1 ∧ 1 - f j ≤ (2*(j:ℝ)+1)/n) :
    1 - ∏ i ∈ Finset.range k, f i ≤ (k:ℝ)^2/n := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.prod_range_succ, Nat.cast_succ]
    have h := ih fun j hj => hf j (by omega)
    have hk := hf k (by omega)
    have h1 : 0 ≤ 1 - ∏ i ∈ Finset.range k, f i := by
      apply sub_nonneg.mpr
      apply Finset.prod_le_one₀
      · exact fun j hj => (hf j ((Finset.mem_range.mp hj).trans_le (Nat.le_succ k))).1
      · exact fun j hj => (hf j ((Finset.mem_range.mp hj).trans_le (Nat.le_succ k))).2.1
    have h2 := mul_nonneg h1 (sub_nonneg.mpr hk.2.1)
    have e : ((k:ℝ)+1)^2/n = (k:ℝ)^2/n + (2*(k:ℝ)+1)/n := by ring
    rw [e]
    linarith [hk.2.2]

theorem ratio_term (j n : ℝ) (hj : 0 ≤ j) (hn : 0 < n) (h : j ≤ n) :
    let f := (n-j)/(n+j+1)
    0 ≤ f ∧ f ≤ 1 ∧ 1 - f ≤ (2*j+1)/n := by
  dsimp
  have p : 0 < n+j+1 := by linarith
  refine ⟨div_nonneg (sub_nonneg.mpr h) p.le, (div_le_one p).mpr (by linarith), ?_⟩
  field_simp
  nlinarith

theorem half_escape (r : ℕ) (hr : 1 ≤ r) :
    1/2 ≤ ∏ i ∈ Finset.range r, (2*(r:ℝ)^2-i)/(2*(r:ℝ)^2+i+1) := by
  have r1 : (1:ℝ) ≤ r := by exact_mod_cast hr
  have p : 0 < 2*(r:ℝ)^2 := by positivity
  have c := thin_product r (fun i => (2*(r:ℝ)^2-i)/(2*(r:ℝ)^2+i+1)) _
    (fun j hj => ratio_term j _ (Nat.cast_nonneg _) p (by
      have h : (j:ℝ) < r := by exact_mod_cast hj
      nlinarith))
  have eq : (r:ℝ)^2/(2*(r:ℝ)^2) = 1/2 := by field_simp
  rw [eq] at c
  linarith

theorem projection_block (a b : ι → ℝ) (m : ℝ)
    (h : ∀ i, a i ≤ m*b i) (n : ∑ i, b i = 1) :
    1-m ≤ 1-∑ i, a i := by
  have p := Finset.sum_le_sum (s := Finset.univ) fun i _ => h i
  rw [← Finset.mul_sum, n, mul_one] at p
  linarith


/- An adjacent test with parabolic weights. -/
theorem rates_curve (n i : ℝ) :
    let w := fun j => j*(n-j)
    w i - (w (i-1)+w (i+1))/2 = 1 := by dsimp; ring

theorem rates_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (i:ℝ)*(n-i:ℝ) = (n:ℝ)*((n:ℝ)^2-1)/6 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have t : ∑ i ∈ Finset.range n, (i:ℝ) = (n:ℝ)*(n-1:ℝ)/2 := by
      clear ih
      induction n with
      | zero => simp
      | succ k hk => rw [Finset.sum_range_succ, Nat.cast_succ, hk]; ring
    rw [Finset.sum_range_succ, Nat.cast_succ]
    simp_rw [show ∀ i : ℕ, (i:ℝ)*(n+1-(i:ℝ)) = (i:ℝ)*(n-(i:ℝ))+(i:ℝ) from fun i => by ring]
    rw [Finset.sum_add_distrib, ih, t]
    ring

theorem test_deficit (N i : ℝ) (hi : 1 ≤ i) (hj : i ≤ N-1) :
    N-1 ≤ i*(N-i) := by nlinarith [mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hj)]

theorem local_heat (a b l r : ℝ) :
    (a+b)/2 - (l+r)/2 = ((a-l)+(b-r))/2 := by ring

theorem contraction (g L c : ι → ℝ) (r : ℝ)
    (station : ∀ i, c i = r*L i - g i) :
    ∑ i, c i = r*(∑ i, L i) - ∑ i, g i := by
  simp_rw [station, Finset.sum_sub_distrib, Finset.mul_sum]

theorem eigen_bound (v q a : ℝ) (hv : 0 < v) (h : q*v ≤ a*v) :
    q ≤ a := le_of_mul_le_mul_right h hv

theorem adjacent_rate (f p r : ℝ) (hr : 0 < r) (hp : 1/2 ≤ p)
    (gap : p ≤ ((2*r^2)*((2*r^2)^2-1)/6)*f) (hf : 0 ≤ f) :
    3/(8*r^6) ≤ f := by
  rw [div_le_iff₀ (by positivity : 0 < 8*r^6)]
  nlinarith [mul_nonneg (sq_nonneg r) hf]

theorem full_defect (N r : ℝ) (hn : 4 ≤ N) (hr : 1 ≤ r) (hr' : r ≤ N) :
    N/2 ≤ (2*r*(N-r)+r*(r-1)/2)/3 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hr'),
      mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hr)]

theorem local_squared (x : ℝ) (hx : 0 ≤ x) (hy : x ≤ 1) : x^2 ≤ x :=
  by nlinarith

theorem center_sum (x : ι → ℝ) (m : ℝ) :
    ∑ i, (x i-m)^2 =
      ∑ i, (x i)^2 - 2*m*(∑ i, x i) + (Fintype.card ι:ℝ)*m^2 := by
  simp_rw [show ∀ i, (x i-m)^2 = (x i)^2 - 2*m*x i + m^2 from fun i => by ring]
  simp [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]

theorem incident_bound (x : ι → ℝ) (s : ℝ) (ne : 0 < (Fintype.card ι:ℝ))
    (h : ∑ i, x i = 2*s) :
    4*s^2/(Fintype.card ι:ℝ) ≤ ∑ i, (x i)^2 := by
  have t := Finset.sum_nonneg (s := Finset.univ)
    (fun i _ => sq_nonneg (x i - (2*s/(Fintype.card ι:ℝ))))
  rw [center_sum, h] at t
  field_simp at t ⊢
  linarith

/- A is the first moment on the inverse witness, p its second moment before
   the random draw. F2 is the sum of squared effects, B the incident sum. -/
theorem matching_second (n A p F2 B M : ℝ)
    (hn : 4 ≤ n) (hs : F2 ≤ A) (hb : 4*p ≤ n*B)
    (gap : n*A ≤ 2*p)
    (count : (n-1)*(n-3)*M = (n-3)*A + p - B + F2) :
    n*(n-1)*(n-3)*M ≤ (3*n-8)*p := by
  have t := mul_le_mul_of_nonneg_left gap (show 0 ≤ n-2 by linarith)
  have v := mul_le_mul_of_nonneg_left hs (show 0 ≤ n by linarith)
  linear_combination n * count + t + v + hb

theorem parallel_bound (n p M R : ℝ) (hn : 4 ≤ n) (hp : 0 < p) (hr : 0 ≤ R)
    (moment : n*(n-1)*(n-3)*M ≤ (3*n-8)*p)
    (cs : p^2 ≤ (n-1)^2*R*M) :
    n*(n-3)*p ≤ (n-1)*(3*n-8)*R := by
  have h1 := mul_le_mul_of_nonneg_left cs (show 0 ≤ n*(n-3) by
    exact mul_nonneg (by linarith) (by linarith))
  have h2 := mul_le_mul_of_nonneg_left moment (show 0 ≤ (n-1)*R by
    exact mul_nonneg (by linarith) hr)
  apply le_of_mul_le_mul_right _ hp
  linear_combination h1+h2

theorem parallel_third (n p R : ℝ) (hn : 4 ≤ n) (hp : 0 ≤ p)
    (h : n*(n-3)*p ≤ (n-1)*(3*n-8)*R) : p/3 ≤ R := by
  have h1 : 0 < (n-1)*(3*n-8) := mul_pos (by linarith) (by linarith)
  apply le_of_mul_le_mul_left _ h1
  nlinarith [mul_nonneg (show 0 ≤ n-4 by linarith) hp]

theorem guaranteed_batch (n p R : ℝ) (hn : 4 ≤ n) (hp : 1/2 ≤ p)
    (h : n*(n-3)*p ≤ (n-1)*(3*n-8)*R) : 1/6 ≤ R := by
  linarith [parallel_third n p R hn (by linarith) h]

theorem repeated_blocks (s : ℕ → ℝ) (hs : s 0 = 1)
    (h : ∀ i, s (i+1) ≤ (5/6)*s i) : ∀ i, s i ≤ (5/6:ℝ)^i := by
  intro i
  induction i with
  | zero => rw [hs, pow_zero]
  | succ i ih =>
    rw [pow_succ']
    exact (h i).trans (mul_le_mul_of_nonneg_left ih (by norm_num))

theorem seventeen (s : ℕ → ℝ) (hs : s 0 = 1)
    (h : ∀ i, s (i+1) ≤ (5/6)*s i) : s 17 < 1/20 := by
  exact lt_of_le_of_lt (repeated_blocks s hs h 17) (by norm_num)

theorem charge_drift (x d v : ι → ℝ) (z : ℝ)
    (h : ∑ i, v i*(2*x i*d i + (d i)^2) = 0)
    (m : ∑ i, v i*d i = 0) :
    ∑ i, v i*(x i-z)*d i = -(∑ i, v i*(d i)^2)/2 := by
  calc
    _ = (∑ i, v i*(2*x i*d i+(d i)^2))/2 - z*(∑ i, v i*d i) -
        (∑ i, v i*(d i)^2)/2 := by
      simp only [Finset.sum_div, Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by ring
    _ = _ := by rw [h, m]; ring

theorem bare_lower (D F M : ℝ) (hd : 0 < D)
    (drift : 1 ≤ 4*D^2*M) (defect : M^2 ≤ 9*F) :
    1/(144*D^4) ≤ F := by
  rw [div_le_iff₀ (by positivity : 0 < 144*D^4)]
  have h1 : 1^2 ≤ (4*D^2*M)^2 := pow_le_pow_left₀ (by norm_num) drift 2
  nlinarith [mul_le_mul_of_nonneg_left defect (show 0 ≤ 16*D^4 by positivity)]

/- The update preserves the stationary transition after averaging over the
   previous letter. A conditional zero-mean residual suffices. -/
variable {κ : Type*} [Fintype κ]

theorem balanced_update (p : ι → ℝ) (q : κ → ℝ) (C : ι → κ → ℝ)
    (hp : ∑ i, p i = 1) (hq : ∑ j, q j = 1)
    (hc : ∀ j, ∑ i, p i*C i j = 0) (hr : ∀ i, ∑ j, q j*C i j = 0) :
    (∀ i, ∑ j, q j*(1+C i j) = 1) ∧
    (∀ j, ∑ i, p i*(q j*(1+C i j)) = q j) := by
  constructor
  · intro i
    simp_rw [mul_add, mul_one, Finset.sum_add_distrib, hq, hr i, add_zero]
  · intro j
    simp_rw [show ∀ i, p i*(q j*(1+C i j))=q j*(p i+p i*C i j) from fun i => by ring]
    rw [← Finset.mul_sum, Finset.sum_add_distrib, hp, hc, add_zero, mul_one]

theorem memory_gram (a b : ι → ℝ) (v : ι → κ → ℝ)
    (n : ∀ i, ∑ j, (v i j)^2 = 1) :
    ∑ i, ∑ j, (a i*v i j)*(b i*v i j) = ∑ i, a i*b i := by
  apply Finset.sum_congr rfl
  intro i _
  simp_rw [show ∀ j, (a i*v i j)*(b i*v i j) = a i*b i*(v i j)^2 from fun j => by ring]
  rw [← Finset.mul_sum, n, mul_one]

theorem calibrated_deficit (v w : ι → ℝ)
    (a : ∑ i, (v i)^2 = 1) (b : ∑ i, (w i)^2 = 1) :
    1 - ∑ i, v i*w i = (∑ i, (v i-w i)^2)/2 := by
  simp_rw [show ∀ i, (v i-w i)^2=(v i)^2+(w i)^2-2*(v i*w i) from fun i => by ring]
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, a, b]
  ring

/- Projection onto a uniform charge ray, restricted to allowed histories.
   a is the modulus of an amplitude on each of the permitted strings. -/
theorem uniform_projection (a : ι → ℝ)
    (n : ∑ i, (a i)^2 = 1) :
    (∑ i, a i)^2 ≤ (Fintype.card ι:ℝ) := by
  have t := Finset.sum_nonneg (s := Finset.univ) fun i _ =>
    Finset.sum_nonneg (s := Finset.univ) fun j _ => sq_nonneg (a j - a i)
  simp_rw [center_sum, n, Finset.sum_add_distrib, Finset.sum_sub_distrib] at t
  simp only [← Finset.mul_sum, ← Finset.sum_mul, n, Finset.sum_const, nsmul_eq_mul,
    Finset.card_univ] at t
  nlinarith

theorem uniform_attainment (x m : ℝ) (n : m*x^2 = 1) :
    (m*x)^2 = m := by linear_combination m*n

theorem path_square (old new tails current total : ℝ)
    (hc : 0 < current) (step : new = old*(tails/current))
    (h : old*total=current) : new*total = tails := by
  rw [step]
  field_simp
  linear_combination tails*h

theorem dimension_bound (s z m rank : ℝ) (h : m*z ≤ rank) (hk : z+rank ≤ s) :
    (m+1)*z ≤ s := by linarith

theorem passive_cost (m z s t : ℝ) (hs : 0 < s)
    (bound : (m+1)*z ≤ s) (eigen : s*t=z) :
    (m+1)*t ≤ 1 := by
  apply le_of_mul_le_mul_left _ hs
  rw [mul_one, ← mul_assoc, mul_comm s, mul_assoc, eigen]
  exact bound

theorem first_sector (m : ℝ) :
    (m-1)*(m+1) = m^2-1 := by ring

theorem passive_excess (m f q : ℝ) (hm : 0 < m)
    (h : (m+1)*f ≤ (m+1)*q+(1-q)) :
    f ≤ q+(1-q)/(m+1) := by
  have g : 0 < m+1 := by linarith
  field_simp
  linarith

theorem endpoint_penalty (A B S : ℝ) (hA : A ≤ 1001/1000)
    (hs : 0 ≤ S) (h : B ≤ A - 2*S + S/10) :
    B ≤ A*(1-4*S/3) := by
  nlinarith [mul_le_mul_of_nonneg_right hA hs]

theorem error_budget (a b q miss : ℝ) (h : a+b ≤ q)
    (miss0 : miss ≤ 1-q+a) : miss ≤ 1-b := by linarith

theorem repeated_no_reset (n : ℕ) (q : ℝ) (f : ℕ → ℝ)
    (hq : 0 ≤ q) (h0 : f 0 = 1)
    (step : ∀ i < n, f (i+1) ≤ q*f i) :
    f n ≤ q^n := by
  induction n with
  | zero => rw [h0, pow_zero]
  | succ n ih =>
    rw [pow_succ']
    exact (step n (by omega)).trans (mul_le_mul_of_nonneg_left (ih fun i hi =>
      step i (by omega)) hq)

theorem variance_floor (x y D m : ℝ)
    (h : x^2 ≤ D^2) (c : y ≤ x^2/4) (p : 0 < m) :
    y/m^2 ≤ D^2/(4*m^2) := by
  field_simp
  linarith

end

#print axioms reflection_step
#print axioms reflected_fraction
#print axioms product_failure
#print axioms thin_product
#print axioms ratio_term
#print axioms half_escape
#print axioms projection_block
#print axioms rates_curve
#print axioms rates_sum
#print axioms test_deficit
#print axioms local_heat
#print axioms contraction
#print axioms eigen_bound
#print axioms adjacent_rate
#print axioms full_defect
#print axioms local_squared
#print axioms center_sum
#print axioms incident_bound
#print axioms matching_second
#print axioms parallel_bound
#print axioms parallel_third
#print axioms guaranteed_batch
#print axioms repeated_blocks
#print axioms seventeen
#print axioms charge_drift
#print axioms bare_lower
#print axioms balanced_update
#print axioms memory_gram
#print axioms calibrated_deficit
#print axioms uniform_projection
#print axioms uniform_attainment
#print axioms path_square
#print axioms dimension_bound
#print axioms passive_cost
#print axioms first_sector
#print axioms passive_excess
#print axioms endpoint_penalty
#print axioms error_budget
#print axioms repeated_no_reset
#print axioms variance_floor
end Record284
