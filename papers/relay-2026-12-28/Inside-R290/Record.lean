import Mathlib.RingTheory.IntegralClosure.IntegrallyClosed
import Mathlib.RingTheory.Polynomial.RationalRoot
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.LinearAlgebra.Matrix.Nondegenerate
import Mathlib.RingTheory.IntegralClosure.IsIntegralClosure.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

open Matrix Polynomial
namespace Record290
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

/- A zero-error transcript gives integral recurrences for amplitudes. -/
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem integer_eigen (A : Matrix ι ι ℤ) (t : ℂ) (v : ι → ℂ) (ne : v ≠ 0)
    (row : ∀ i, ∑ j, (A i j : ℂ) * v j = t * v i) :
    IsIntegral ℤ t := by
  refine ⟨A.charpoly,A.charpoly_monic,?_⟩
  rw [← eval_map,← Matrix.charpoly_map,Matrix.eval_charpoly]
  by_contra h
  apply ne
  apply Matrix.mulVec_injective_of_det_ne_zero h
  rw [sub_mulVec,Matrix.mulVec_zero,sub_eq_zero]
  ext i
  simp [Matrix.mulVec,dotProduct,Matrix.scalar_apply,Matrix.diagonal_apply,row]

theorem recurrence {d : ℕ} (t : ℂ) (v : ι → ℂ) (ne : v ≠ 0)
    (a : ι → (Fin (d+1) × ι) → ℤ)
    (row : ∀ i, ∑ k : Fin (d+1) × ι, (a i k : ℂ) * (t^k.1.val*v k.2)
       = t^(d+1)*v i) : IsIntegral ℤ t := by
  let w (k : Fin (d+1) × ι) := t^k.1.val*v k.2
  have hw : w ≠ 0 := by
    intro e
    apply ne
    ext i
    simpa [w] using congrFun e ((0:Fin (d+1)),i)
  have h : ∀ i : Fin (d+1) × ι, ∃ z : Fin (d+1) × ι → ℤ,
      (∑ k, (z k:ℂ)*w k)=t*w i := by
    rintro ⟨l,i⟩
    by_cases e : l.val=d
    · refine ⟨a i,?_⟩
      dsimp [w]
      rw [row,e,pow_succ]
      ring
    · let j : Fin (d+1) := ⟨l.val+1,by omega⟩
      refine ⟨fun k => if k=(j,i) then 1 else 0,?_⟩
      simp [w,j,pow_succ]
      ring
  choose z hz using h
  exact integer_eigen (Matrix.of z) t w hw hz


/- Fixed entry of the circuit compressed to the data positions. -/
theorem pair_entry (c s u v : ℝ) :
    (c*u+s*v)^2+(-s*u+c*v)^2=(c^2+s^2)*(u^2+v^2) := by ring

omit [DecidableEq ι] in
theorem two_layers (c s : ℝ) (A : Matrix ι ι ℝ) (v : ι → ℝ) (i : ι)
    (e : ∑ j, A i j * v j = (c/s)^2*v i) (hs : s ≠ 0) :
    c^2*v i - s^2*∑ j, A i j * v j=0 := by
  rw [e]
  field_simp
  ring

theorem reader_vector (c s : ℝ) (hs : s ≠ 0) (n j : ℕ) (h : j ≤ n) :
    (c^2)^j * (s^2)^(n-j) = (s^2)^n * ((c/s)^2)^j := by
  rw [div_pow,div_pow,← Nat.sub_add_cancel h]
  rw [Nat.add_sub_cancel,pow_add]
  field_simp

theorem overlap_coordinate (c s : ℝ) (u : c^2+s^2=1) :
    (c/s)^2=c^2/(1-c^2) := by rw [div_pow,show 1-c^2=s^2 by linarith]

theorem layer_sign (z : ℝ) (n : ℕ) :
    z^(n+2)-z^n*z^2=0 := by rw [pow_add,sub_self]

theorem square_integral (t : ℂ) : IsIntegral ℤ (t^2) ↔ IsIntegral ℤ t :=
  IsIntegral.pow_iff (by decide : 0 < (2:ℕ))


/- Wrong-decision rows, padded to a common positive degree. -/
theorem necessary {d : ℕ} (t : ℂ) (v : ι → ℂ) (ne : v ≠ 0)
    (a : ι → ι → Fin (d+1) → ℤ)
    (zero : ∀ i, ∑ j, ((if i=j then t^(d+1) else 0) +
        ∑ l : Fin (d+1), (a i j l:ℂ)*t^l.val) * v j = 0) :
    IsIntegral ℤ (t^2) := by
  apply (square_integral t).mpr
  apply recurrence t v ne (fun i k => -a i k.2 k.1)
  intro i
  have q := zero i
  simp only [add_mul,Finset.sum_add_distrib,ite_mul,zero_mul,
    Finset.sum_ite_eq,Finset.mem_univ,ite_true,Finset.sum_mul] at q
  rw [Fintype.sum_prod_type, Finset.sum_comm]
  simp only [Int.cast_neg,neg_mul,← mul_assoc,Finset.sum_neg_distrib]
  exact neg_eq_of_add_eq_zero_left q

theorem no_finite_rows {d : ℕ} (t : ℂ) (fail : ¬IsIntegral ℤ (t^2)) (v : ι → ℂ)
    (a : ι → ι → Fin (d+1) → ℤ)
    (zero : ∀ i, ∑ j, ((if i=j then t^(d+1) else 0) +
        ∑ l : Fin (d+1), (a i j l:ℂ)*t^l.val) * v j = 0) :
    v = 0 := by
  by_contra ne
  exact fail (necessary t v ne a zero)


theorem rational_test {t : ℂ} {q : ℚ} (eq : t^2=(q:ℂ)) :
    IsIntegral ℤ (t^2) ↔ ∃ m : ℤ, (m:ℚ)=q := by
  rw [eq,isIntegral_ratCast_iff,IsIntegrallyClosed.isIntegral_iff]
  simp

theorem rational_return {q : ℚ} (h : q ≠ 1) (m : ℤ) :
    (m:ℚ)=q/(1-q) ↔ (m:ℚ)+1=1/(1-q) := by
  have a : 1-q ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  field_simp
  constructor <;> intro e <;> linarith

omit [DecidableEq ι] in
theorem signed_paths {α : Type*} [Fintype α] (A : Matrix ι ι ℝ)
    (i : ι) (w : α → ι → ℝ)
    (h : ∀ j, ∑ k, w k j = -A i j) (v : ι → ℝ) :
    (∑ k, ∑ j, w k j * v j) = -∑ j, A i j * v j := by
  rw [Finset.sum_comm]
  simp [← Finset.sum_mul,h,Finset.sum_neg_distrib]

theorem uniform_weight_one (m : ℕ) (c s : ℝ) (h : c^2=((m:ℝ)+1)*s^2) :
    c^(m+2) - ((m:ℝ)+1)*s^2*c^m = 0 := by rw [pow_add,h]; ring

omit [DecidableEq ι] in
theorem route_zero {α : Type*} [Fintype α] (A : Matrix ι ι ℝ)
    (v : ι → ℝ) (c s : ℝ) (hs : s ≠ 0) (m : ℕ)
    (e : ∀ i, ∑ j, A i j * v j = (c/s)^2*v i)
    (w : ι → α → ι → ℝ) (h : ∀ i j, ∑ k, w i k j = -A i j) (i : ι) :
    c^(m+2)*v i + c^m*s^2*(∑ k, ∑ j, w i k j * v j) = 0 := by
  rw [signed_paths A i (w i) (h i) v,pow_add]
  linear_combination c^m * two_layers c s A v i (e i) hs

def split (a b c : ℝ) := (2+a)*b+(2-a)*c

def eight (x : ℝ) :=
  let t2 := x^2-2
  let t3 := x^3-3*x
  let t4 := x^4-4*x^2+2
  let t5 := x^5-5*x^3+5*x
  let t7 := x^7-7*x^5+14*x^3-7*x
  split t2 (split t2 (split t7 x t4) (split t2 t4 2))
    (split t2 (split t4 t2 t4) (split t5 t3 x))

theorem eight_identity (x : ℝ) :
    eight x = (x^4-x^3-4*x^2+4*x+1) *
      (-64*x-64*x^2+64*x^3+68*x^4-20*x^5-31*x^6-6*x^7+9*x^8+6*x^9-x^10-x^11) := by
  unfold eight split
  ring

theorem eight_zero (x : ℝ) (h : x^4-x^3-4*x^2+4*x+1=0) :
    eight x/128=0 := by rw [eight_identity,h,zero_mul,zero_div]

theorem primitive_factor (u : ℂ) (h : u^15=1) (a : u^5≠1) (b : u^3≠1) :
    (u+1/u)^4-(u+1/u)^3-4*(u+1/u)^2+4*(u+1/u)+1=0 := by
  have nz : u≠0 := by rintro rfl;norm_num at h
  apply mul_left_cancel₀ (mul_ne_zero (sub_ne_zero.mpr a) (sub_ne_zero.mpr b))
  apply mul_left_cancel₀ (pow_ne_zero 4 nz)
  have key : (u^5-1)*(u^3-1)*(u^8-u^7+u^5-u^4+u^3-u+1)=0 := by
    linear_combination (u-1)*h
  rw [mul_zero,mul_zero,← mul_assoc, mul_right_comm]
  field_simp
  convert key using 1
  ring

/- Deterministic paths using only basis permutations and forward queries.
   Coefficients are indexed by ascending powers of y. -/
theorem path_factor (c s : ℝ) (hs : s ≠ 0) (k d j : ℕ) (h : j ≤ d) :
    c^(k+2*j)*s^(2*(d-j)) = c^k*s^(2*d)*((c/s)^2)^j := by
  rw [pow_add,pow_mul c,pow_mul s,pow_mul s,div_pow,div_pow]
  have b : (s^2)^d=(s^2)^(d-j)*(s^2)^j := by rw [← pow_add,Nat.sub_add_cancel h]
  rw [b]
  field_simp

theorem paths_exact (c s : ℝ) (hs : s ≠ 0) (k d : ℕ)
    (p : Fin (d+1) → ℤ)
    (root : ∑ j, (p j:ℝ)*((c/s)^2)^j.val=0) :
    ∑ j, (p j:ℝ)*(c^(k+2*j.val)*s^(2*(d-j.val)))=0 := by
  have eq : (∑ j, (p j:ℝ)*(c^(k+2*j.val)*s^(2*(d-j.val)))) =
      c^k*s^(2*d)*∑ j, (p j:ℝ)*((c/s)^2)^j.val := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [path_factor c s hs k d j.val (by omega)]
    ring
  rw [eq,root,mul_zero]

theorem finite_budget (d count : ℕ) (h : 0 < count) :
    2*d ≤ 2*count+(2*d-2) := by omega

theorem leakage (c s : ℝ) (u : c^2+s^2=1) (m : ℕ) :
    (c^(m+2)-((m:ℝ)+1)*s^2*c^m)^2 =
    (c^2)^m * (((m:ℝ)+2)*c^2-((m:ℝ)+1))^2 := by
  rw [pow_add,show s^2=1-c^2 by linarith,← pow_mul, mul_comm 2 m,pow_mul]
  ring

/- The last finite count in the bare eleven-call obstruction. -/
def pairs (n : ℕ) := n*(n-1)/2

def missing (l k r z : ℕ) :=
  pairs l + pairs r + pairs k - k*k/4 + min (l*r+k*min z r) (k*min (l+z) r)

def totals (l a b r : ℕ) :=
  missing l a (b+r) 1 + missing r b (a+l) 1 + missing l (a+b) r 0

theorem gap_count :
    ((List.range 9).all fun l => (List.range (9-l)).all fun a =>
       (List.range (9-l-a)).all fun b =>
         decide (32 ≤ totals l a b (8-l-a-b))) = true := by decide

theorem placement (l a b r : ℕ) (s : l+a+b+r=8) :
    32 ≤ totals l a b r := by
  have h := gap_count
  simp only [List.all_eq_true,List.mem_range,decide_eq_true_eq] at h
  rw [show r=8-l-a-b by omega]
  exact h l (by omega) a (by omega) b (by omega)

theorem fourth_order (l a b r : ℕ) (s : l+a+b+r=8) :
    162 - totals l a b r < 134 := by
  have := placement l a b r s
  omega

end

#print axioms integer_eigen
#print axioms recurrence
#print axioms pair_entry
#print axioms two_layers
#print axioms reader_vector
#print axioms overlap_coordinate
#print axioms layer_sign
#print axioms square_integral
#print axioms necessary
#print axioms no_finite_rows
#print axioms rational_test
#print axioms rational_return
#print axioms signed_paths
#print axioms uniform_weight_one
#print axioms route_zero
#print axioms eight_identity
#print axioms eight_zero
#print axioms primitive_factor
#print axioms path_factor
#print axioms paths_exact
#print axioms finite_budget
#print axioms leakage
#print axioms gap_count
#print axioms placement
#print axioms fourth_order
end Record290
