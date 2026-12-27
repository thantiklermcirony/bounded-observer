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
namespace Record287
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

/- Reverse time multiplication of the two tested words. -/
theorem longer_climb {M : Type} [Monoid M] (A B H : M)
    (s j : ℕ) (le : j ≤ s)
    (h : A * B^j * A^j=H^2 * B^(j-1) * A^j) :
    A * B^j * A^s=H^2 * B^(j-1) * A^s := by
  have e := congrArg (fun x : M => x * A^(s-j)) h
  simpa only [mul_assoc, ← pow_add, Nat.add_sub_of_le le] using e

theorem reflected_climb {M : Type} [Monoid M] (A B H : M)
    (s j : ℕ) (le : j ≤ s)
    (h : B * A^j * B^j=H^2 * A^(j-1) * B^j) :
    B * A^j * B^s=H^2 * A^(j-1) * B^s :=
  longer_climb B A H s j le h

theorem commute_through {M : Type} [Monoid M] (h : M) (xs : List M)
    (ok : ∀ a ∈ xs, h*a=a*h) : h*xs.prod=xs.prod*h := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.prod_cons, ← mul_assoc, ok x (by simp), mul_assoc, ih, mul_assoc]
    intro a ha
    exact ok a (by simp [ha])

theorem same_eigenvalue {ι : Type} [Fintype ι]
    (x y : ι → ℝ) (a b : ℝ) (p : 0 < ∑ i, x i*y i)
    (h : ∑ i, (a*x i)*y i = ∑ i, x i*(b*y i)) : a=b := by
  apply mul_right_cancel₀ (ne_of_gt p)
  rw [Finset.mul_sum, Finset.mul_sum]
  convert h using 1
  · apply Finset.sum_congr rfl
    intro i _
    ring
  · apply Finset.sum_congr rfl
    intro i _
    ring

theorem ladder_unique (x y : ℕ → ℝ) (a c : ℝ) (s : ℕ)
    (u : x 0=c*y 0) (v : x 1=c*y 1)
    (p : ∀ j, j<s → x (j+2)=a*x (j+1)-x j)
    (q : ∀ j, j<s → y (j+2)=a*y (j+1)-y j) :
    ∀ j, j≤s → x j=c*y j ∧ x (j+1)=c*y (j+1) := by
  intro j
  induction j with
  | zero => exact fun _ => ⟨u,v⟩
  | succ j ih =>
    intro e
    obtain ⟨h,k⟩ := ih (by omega)
    refine ⟨k,?_⟩
    rw [p j (by omega),q j (by omega),h,k]
    ring

theorem no_zero_hold (x : ℕ → ℝ) (s : ℕ)
    (start : x 0=1) (stop : x (s+1)=0)
    (h : ∀ j, j≤s → x (j+1)=x j) : False := by
  have aux : ∀ i, i≤s+1 → x i=1 := by
    intro i
    induction i with
    | zero => exact fun _ => start
    | succ j ih =>
      intro e
      rw [h j (by omega),ih (by omega)]
  have e := aux (s+1) (by omega)
  linarith

/- These telescoping identities are for four tested paths. -/
theorem width_selector (a r s : ℕ) (h : a+r≤s) :
    (1:ℤ) - (if 0<a then 1 else 0) - (if a+r<s then 1 else 0) +
    (if 0<a ∧ a+r<s then 1 else 0) =
    if a=0 ∧ r=s then 1 else 0 := by
  split_ifs <;> omega

theorem rank_step (n : ℕ) :
    n*2^(n+1)+1+(n+2)*2^(n+1)=(n+1)*2^(n+2)+1 := by
  ring

theorem rank_record (n : ℕ) :
    ∑ j ∈ Finset.range (n+1), (j+1)*2^j = n*2^(n+1)+1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih]
    exact rank_step n

theorem record_from_turn {a b : ℕ} (h : a < b) : a + (b-a) = b := by omega

theorem illegal_sweep {s a j : ℕ} (h : s<a) (k : a≤j) : s+1 ≤ j := by omega

theorem range_intersection {i j a b r s : ℤ}
    (p : i≤a) (q : b≤j) (e : b-a=j-i)
    (l : r≤a) (v : b≤s) (f : b-a=s-r) : i=r ∧ j=s := by omega

/- Path space beyond individual histories. -/
theorem kernel_minor {a b i j : ℤ} (x : a < b) (y : i < j)
    (p : j ≤ a+1) (q : b ≤ i+1) : a=i ∧ b=j ∧ b=a+1 := by omega

theorem pair_minor (a b u v : ι → ℝ) (i j : ι) :
    (a i*b j-a j*b i)*(u i*v j-u j*v i) =
     (a i*u i*(b j*v j)-a i*v i*(b j*u j))+
     (a j*u j*(b i*v i)-a j*v j*(b i*u i)) := by ring

theorem ordered_convolution {ι : Type} [Fintype ι] (a b u v : ι → ℝ)
    (h : ∀ i j, 0 ≤ (a i*b j-a j*b i)*(u i*v j-u j*v i)) :
    (∑ i, a i*v i)*(∑ j, b j*u j) ≤ (∑ i, a i*u i)*(∑ j, b j*v j) := by
  have z := Finset.sum_nonneg (s := Finset.univ) fun i _ =>
    Finset.sum_nonneg (s := Finset.univ) fun j _ => h i j
  simp_rw [pair_minor, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul] at z
  simp_rw [← Finset.mul_sum] at z
  linarith

/- Probability distortion for a positive bridge reweighting. -/
theorem distortion {r a b p : ℝ}
    (hr : 1 ≤ r) (l : 0 ≤ p)
    (h : a*(1-p) ≤ r^2*b*p) (norm : a+b=1) :
    (a-p)*(r+1) ≤ r-1 := by
  have m : 0 < 1-p+r^2*p := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hr) l,
       mul_nonneg (sq_nonneg (r-1)) l]
  have bd : a*(1-p+r^2*p) ≤ r^2*p := by
    rw [show b=1-a by linarith] at h
    linarith
  apply le_of_mul_le_mul_right _ m
  have e := mul_le_mul_of_nonneg_right bd (show 0 ≤ r+1 by linarith)
  have f := mul_nonneg (sub_nonneg.mpr hr) (sq_nonneg ((r+1)*p-1))
  linarith only [e,f]

theorem change_of_measure {x y p : ℝ} (h : 0 ≤ p)
    (k : 0 ≤ 1-p) (a : x ≤ p) (b : 1-p ≤ y) :
    x * (1-p) ≤ y*p := by
  rw [mul_comm y]
  exact mul_le_mul a b k h

theorem normalized_spread {e r : ℝ} (x : 0 ≤ e) (y : e<1)
    (h : r*(1-e)=1+e) : 1 ≤ r ∧ r-1 = e*(r+1) := by
  constructor
  · apply le_of_mul_le_mul_right _ (show 0 < 1-e by linarith)
    linarith
  · linarith

theorem gram_insert {a b e : ℝ} (x : 0 ≤ e) (y : e ≤ 1)
    (p : |a-1| ≤ e) (q : |b-1| ≤ e) :
    (1-e)^2 ≤ a*b ∧ a*b ≤ (1+e)^2 := by
  rw [abs_le] at p q
  constructor
  · rw [sq]
    exact mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)
  · rw [sq]
    exact mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)

theorem independent_guard {u v p : ℝ} (e : u≤p) (f : v≤p) : u+v≤2*p := by
  linarith

theorem test_horizon {x y : ℝ} (p : x^2 ≤ 3/2000)
    (q : y ≤ 1/100) : x+y<1/20 := by
  have h : x<1/25 := by nlinarith
  linarith

theorem sample_order : (1997:ℕ)^2000 * 20 < 2000^2000 := by
  decide +kernel

theorem target_order : (2000:ℕ)*20 ≤ 40000 := by
  decide +kernel

/- Lower and upper gap inequalities. -/
theorem sum_squares {a b c : ℝ} (p : c ≤ a*b) : 2*c ≤ a^2+b^2 := by
  nlinarith [sq_nonneg (a-b)]

theorem coarse_gap : (3:ℝ)/5 ≤ 2*(31/33)^3-1 := by norm_num

theorem pair_gap {e n a b : ℝ} (p : n ≤ (1+e)^3*a)
    (q : (1-e)^3*a ≤ b) (h : 0 ≤ 1+e) (l : e ≤ 1) :
    (1-e)^3*n ≤ (1+e)^3*b := by
  nlinarith [mul_le_mul_of_nonneg_left p (pow_nonneg (sub_nonneg.mpr l) 3),
    mul_le_mul_of_nonneg_left q (pow_nonneg h 3)]

theorem repeated_gap {h e f : ℝ} (x : h>0) (p : h^2 ≥ (1-2*e)*h)
    (q : 1-2*e ≥ f) : f ≤ h := by
  apply le_of_mul_le_mul_right _ x
  nlinarith [mul_le_mul_of_nonneg_right q x.le]

theorem overlap_bound {u v w : ℝ} (p : u ≤ 1/32)
    (q : v ≤ 1/32) (r : w ≤ 1/32) : u+v+w ≤ 3/32 := by linarith

theorem pair_losses (a b : ℝ) : a^2-b^2=(a-b)*(a+b) := by ring

theorem local_to_window {a b c : ℝ} (hc : c ≤ a + b) : c ≤ 2 * max a b := by
  rcases le_total a b with h|h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

theorem telescoping_expectations (x : ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ Finset.range n, (x j - x (j+1)) = x 0 - x n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih]
    ring

theorem enlarge {q j : ℝ} (h : 0 ≤ q) (k : 0 ≤ j) :
    q+2*j+1 ≤ (q+1)*(j+1)^2 := by
  nlinarith [mul_nonneg h k,mul_nonneg h (sq_nonneg j)]

theorem rate_cap {e x z m : ℝ} (q : m ≤ z+e) (l : x ≤ m+e) : x ≤ z+2*e := by linarith

theorem least_mass {x y p r a b : ℝ} (hx : x ≤ y)
    (delta : 0 < r) (base : a + p*r ≤ x) (upper : y ≤ b) :
    p ≤ (b-a)/r := by
  rw [le_div_iff₀ delta]
  linarith

theorem normalization_error {x y n w d : ℝ} (v : |x-y| ≤ d)
    (h : |1-n| ≤ d) (q : y=w*n) (p : 0 ≤ w) (u : w ≤ 1) :
    |x-w| ≤ 2*d := by
  rw [abs_le] at h v ⊢
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left h.1 p, mul_le_mul_of_nonneg_left h.2 p, mul_nonneg (sub_nonneg.mpr u) (show 0 ≤ d by linarith)]

/- No logarithmic cutoff. The last term is the residual compressed expectation. -/
theorem geometric_budget (r : ℝ) (low : 0 ≤ r) (high : r < 1) (n : ℕ) :
    (1-r)^2 * (∑ j ∈ Finset.range n, ((j:ℝ)+1)*r^j) ≤ 1 := by
  have iden : ∀ k : ℕ, (1-r)^2 * (∑ j ∈ Finset.range k, ((j:ℝ)+1)*r^j)
      = 1 - (1+(k:ℝ)*(1-r))*r^k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ,mul_add,ih,pow_succ,Nat.cast_succ]
      ring
  rw [iden]
  have z : 0 ≤ 1-r := by linarith
  exact sub_le_self _ (by positivity)

theorem compression_budget (x : ℕ → ℝ) (r b : ℝ) (low : 0 ≤ r)
    (high : r < 1) (pos : 0 ≤ b)
    (step : ∀ j : ℕ, |x j - x (j+1)| ≤ b * (((j:ℝ)+1)*r^j)) (n : ℕ) :
    |x 0| ≤ b / (1-r)^2 + |x n| := by
  have aux : |x 0 - x n| ≤ b * (∑ j ∈ Finset.range n, ((j:ℝ)+1)*r^j) := by
    rw [← telescoping_expectations,Finset.mul_sum]
    exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => step j)
  have sub : |x 0 - x n| ≤ b / (1-r)^2 := by
    apply aux.trans
    rw [le_div_iff₀ (pow_pos (sub_pos.mpr high) 2)]
    rw [mul_assoc,mul_comm _ ((1-r)^2)]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left (geometric_budget r low high n) pos
  exact sub_le_iff_le_add.mp ((abs_sub_abs_le_abs_sub (x 0) (x n)).trans sub)

end

#print axioms longer_climb
#print axioms reflected_climb
#print axioms commute_through
#print axioms same_eigenvalue
#print axioms ladder_unique
#print axioms no_zero_hold
#print axioms width_selector
#print axioms rank_step
#print axioms rank_record
#print axioms record_from_turn
#print axioms illegal_sweep
#print axioms range_intersection
#print axioms kernel_minor
#print axioms pair_minor
#print axioms ordered_convolution
#print axioms distortion
#print axioms change_of_measure
#print axioms normalized_spread
#print axioms gram_insert
#print axioms independent_guard
#print axioms test_horizon
#print axioms sample_order
#print axioms target_order
#print axioms sum_squares
#print axioms coarse_gap
#print axioms pair_gap
#print axioms repeated_gap
#print axioms overlap_bound
#print axioms pair_losses
#print axioms local_to_window
#print axioms telescoping_expectations
#print axioms enlarge
#print axioms rate_cap
#print axioms least_mass
#print axioms normalization_error
#print axioms geometric_budget
#print axioms compression_budget
end Record287
