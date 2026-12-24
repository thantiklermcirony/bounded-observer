import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/- Real coefficient arrays, read only on indices 0,...,n. The second array
   may be signed. Kernel equality and the first moment shift can either be
   supplied or obtained from the repeated coefficient transformations below. -/
namespace Disk
open Finset
noncomputable section

abbrev Coeff := ℕ → ℝ
abbrev Kernel := ℕ → ℕ → ℝ

def lin (n : ℕ) (a f : Coeff) := ∑ i ∈ range (n+1), a i*f i
def mass (n : ℕ) (a : Coeff) := ∑ i ∈ range (n+1), a i
def mean (n : ℕ) (a : Coeff) := ∑ i ∈ range (n+1), (i:ℝ)*a i
def form (n : ℕ) (a : Coeff) (f : Kernel) := lin n a fun i => lin n a (f i)
def sep (i j : ℕ) : ℝ := |(i:ℝ)-j|
def spread (n : ℕ) (a : Coeff) := form n a sep
def bit (l i : ℕ) : ℝ := if l < i then 1 else 0
def tail (n : ℕ) (a : Coeff) (l : ℕ) := lin n a (bit l)

theorem tail_filter (n : ℕ) (a : Coeff) (l : ℕ) :
    tail n a l = ∑ i ∈ (range (n+1)).filter (fun i => l < i), a i := by
  simp [tail,lin,bit,sum_filter,mul_ite]

theorem bit_sum (n i : ℕ) (hi : i ≤ n) :
    ∑ l ∈ range n, bit l i = (i:ℝ) := by
  have e : (range n).filter (fun l => l < i) = range i := by
    ext l
    simp only [mem_filter,mem_range]
    exact ⟨And.right,fun h => ⟨h.trans_le hi,h⟩⟩
  unfold bit
  rw [← sum_filter,e]
  simp

theorem bit_prod (l i j : ℕ) : bit l i * bit l j = bit l (min i j) := by
  simp only [bit,lt_min_iff]
  by_cases a : l < i <;> by_cases b : l < j <;> simp [a,b]

theorem min_kernel (n i j : ℕ) (hi : i ≤ n) :
    ∑ l ∈ range n, bit l i * bit l j = (min i j : ℕ) := by
  simp_rw [bit_prod]
  exact bit_sum n _ ((min_le_left i j).trans hi)

theorem sep_kernel (i j : ℕ) :
    sep i j=(i:ℝ)+j-2*(min i j : ℕ) := by
  unfold sep
  rcases le_total i j with h|h
  · have hs : (i:ℝ) ≤ j := by exact_mod_cast h
    rw [min_eq_left h,abs_of_nonpos (sub_nonpos.mpr hs)]
    ring
  · have hs : (j:ℝ) ≤ i := by exact_mod_cast h
    rw [min_eq_right h,abs_of_nonneg (sub_nonneg.mpr hs)]
    ring

theorem tail_sum (n : ℕ) (a : Coeff) :
    ∑ l ∈ range n, tail n a l = mean n a := by
  unfold tail lin mean
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [← mul_sum,bit_sum n i (Nat.le_of_lt_succ (mem_range.mp hi)),mul_comm]

theorem double_sum (n : ℕ) (a : Coeff) (f : Kernel) :
    form n a f=∑ i ∈ range (n+1), ∑ j ∈ range (n+1), a i*a j*f i j := by
  simp only [form,lin,mul_sum,mul_assoc]

theorem tail_squares (n : ℕ) (a : Coeff) :
    ∑ l ∈ range n, (tail n a l)^2 = form n a (fun i j => (min i j : ℕ)) := by
  rw [double_sum]
  unfold tail lin
  simp only [sq,sum_mul,mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [← min_kernel n i j (Nat.le_of_lt_succ (mem_range.mp hi)),mul_sum]
  exact sum_congr rfl (fun _ _ => by ring)

theorem distance_identity (n : ℕ) (a : Coeff) :
    2*mean n a*mass n a =
      spread n a + 2*∑ l ∈ range n, (tail n a l)^2 := by
  rw [tail_squares,spread,double_sum,double_sum]
  have e : 2*mean n a*mass n a = mean n a*mass n a + mass n a*mean n a := by ring
  rw [e]
  unfold mass mean
  simp only [sum_mul,mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [sep_kernel]
  ring

theorem signed_identity (n : ℕ) (p t : Coeff)
    (mt : mass n t=1) (eq : spread n p=spread n t) :
    2*mean n t = spread n p + 2*∑ l ∈ range n, (tail n t l)^2 := by
  rw [eq,← distance_identity,mt,mul_one]

theorem spread_nonneg (n : ℕ) (p : Coeff) (hp : ∀ i ≤ n, 0 ≤ p i) :
    0 ≤ spread n p := by
  rw [spread,double_sum]
  refine sum_nonneg (fun i hi => sum_nonneg (fun j hj => ?_))
  exact mul_nonneg (mul_nonneg (hp i (Nat.le_of_lt_succ (mem_range.mp hi)))
    (hp j (Nat.le_of_lt_succ (mem_range.mp hj)))) (abs_nonneg _)

theorem refined_bound (n : ℕ) (p t : Coeff) (shift : ℝ)
    (mt : mass n t=1) (eq : spread n p=spread n t)
    (diff : mean n p-mean n t=shift) :
    shift + spread n p/2 ≤ mean n p := by
  have nn : 0 ≤ ∑ l ∈ range n, (tail n t l)^2 := sum_nonneg fun _ _ => sq_nonneg _
  linarith only [signed_identity n p t mt eq,diff,nn]

theorem quadratic_bound (n : ℕ) (p t : Coeff) (shift : ℝ)
    (mt : mass n t=1) (eq : spread n p=spread n t)
    (diff : mean n p-mean n t=shift) :
    (mean n p-shift)^2 ≤ (n:ℝ)*(mean n p-shift-spread n p/2) := by
  have s := sq_sum_le_card_mul_sum_sq (s:=range n) (f:=tail n t)
  rw [tail_sum,card_range] at s
  have e : mean n p-shift-spread n p/2 = ∑ l ∈ range n, (tail n t l)^2 := by
    linarith only [signed_identity n p t mt eq,diff]
  rw [e,show mean n p-shift=mean n t by linarith only [diff]]
  exact s


/- Multiplication by a+bz on the coefficient array of an input of degree
   at most n. Both end effects are included. -/
def step (n : ℕ) (a b : ℝ) (q : Coeff) : Coeff := fun i =>
  (if i ≤ n then a*q i else 0)+(if i=0 then 0 else b*q (i-1))

def run (n : ℕ) (a b : ℝ) (q : Coeff) : ℕ → Coeff
  | 0 => q
  | m+1 => step (n+m) a b (run n a b q m)

theorem lin_step (n : ℕ) (a b : ℝ) (q f : Coeff) :
    lin (n+1) (step n a b q) f=lin n q (fun i => a*f i+b*f (i+1)) := by
  unfold lin step
  simp only [add_mul,sum_add_distrib]
  rw [sum_range_succ,sum_range_succ' (fun i => (if i=0 then 0 else b*q (i-1))*f i)]
  simp only [Nat.not_succ_le_self,ite_false,zero_mul,add_zero,Nat.succ_ne_zero,
    Nat.add_sub_cancel,ite_true,← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  rw [ite_eq_left (Nat.le_of_lt_succ (mem_range.mp hi))]
  ring

theorem mass_step (n : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1) :
    mass (n+1) (step n a b q)=mass n q := by
  have v := lin_step n a b q (fun _ => 1)
  simpa only [lin,mass,mul_one,s] using v

theorem mean_as_lin (n : ℕ) (q : Coeff) : mean n q=lin n q (fun i => i) := by
  unfold mean lin
  exact sum_congr rfl fun _ _ => mul_comm _ _

theorem mean_step (n : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1) :
    mean (n+1) (step n a b q)=mean n q+b*mass n q := by
  rw [mean_as_lin,lin_step]
  unfold lin mean mass
  rw [mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  simp only [Nat.cast_add,Nat.cast_one]
  linarith only [congrArg (fun t => t*(i:ℝ)*q i) s]

def update (a b : ℝ) (f : Kernel) : Kernel := fun i j =>
  a*(a*f i j+b*f i (j+1))+b*(a*f (i+1) j+b*f (i+1) (j+1))

def stationary (f : Kernel) : Prop := ∀ i j, f (i+1) (j+1)=f i j

theorem form_step (n : ℕ) (a b : ℝ) (q : Coeff) (f : Kernel) :
    form (n+1) (step n a b q) f=form n q (update a b f) := by
  unfold form
  simp only [lin_step]
  unfold lin update
  simp only [mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem update_swap (a b : ℝ) (f : Kernel) (h : stationary f) :
    update a b f=update b a f := by
  funext i j
  unfold update
  rw [h i j]
  ring

theorem update_stationary (a b : ℝ) (f : Kernel) (h : stationary f) :
    stationary (update a b f) := by
  intro i j
  unfold update
  rw [h i j,h i (j+1),h (i+1) j,h (i+1) (j+1),h i j]

theorem run_form (n m : ℕ) (a b : ℝ) (q : Coeff) (f : Kernel)
    (h : stationary f) :
    form (n+m) (run n a b q m) f=form (n+m) (run n b a q m) f := by
  induction m generalizing f with
  | zero => rfl
  | succ m ih =>
    rw [Nat.add_succ,run,run,form_step,form_step,update_swap a b f h]
    exact ih _ (update_stationary _ _ f h)

theorem run_spread (n m : ℕ) (a b : ℝ) (q : Coeff) :
    spread (n+m) (run n a b q m)=spread (n+m) (run n b a q m) := by
  apply run_form
  intro i j
  simp [sep]

theorem run_mass (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1) :
    mass (n+m) (run n a b q m)=mass n q := by
  induction m with
  | zero => rfl
  | succ m ih => rw [Nat.add_succ,run,mass_step _ _ _ _ s,ih]

theorem run_mean (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1) :
    mean (n+m) (run n a b q m)=mean n q+m*b*mass n q := by
  induction m with
  | zero => simp [run]
  | succ m ih =>
    rw [Nat.add_succ,run,mean_step _ _ _ _ s,run_mass _ _ _ _ _ s,ih,Nat.cast_succ]
    ring

def evalAt (n : ℕ) (q : Coeff) (z : ℝ) := lin n q (fun i => z^i)

theorem eval_step (n : ℕ) (a b : ℝ) (q : Coeff) (z : ℝ) :
    evalAt (n+1) (step n a b q) z=(a+b*z)*evalAt n q z := by
  unfold evalAt
  rw [lin_step]
  unfold lin
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  simp only [pow_succ]
  ring

theorem run_eval (n m : ℕ) (a b : ℝ) (q : Coeff) (z : ℝ) :
    evalAt (n+m) (run n a b q m) z=(a+b*z)^m*evalAt n q z := by
  induction m with
  | zero => simp [run]
  | succ m ih =>
    rw [Nat.add_succ,run,eval_step,ih,pow_succ]
    ring

theorem gap_shift (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1)
    (h : mass (n+m) (run n a b q m)=1) :
    mean (n+m) (run n a b q m)-mean (n+m) (run n b a q m)=(m:ℝ)*(b-a) := by
  rw [run_mass n m a b q s] at h
  rw [run_mean n m a b q s,run_mean n m b a q (by linarith),h]
  ring

/- Exact coefficient identity for P=(a+bz)^m Q, T=(b+az)^m Q.
   In particular take a=r/(1+r), b=1/(1+r) and absorb (1+r)^m
   into the given coefficient list Q. No sign restriction on Q. -/
theorem disk_identity (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1)
    (h : mass (n+m) (run n a b q m)=1) :
    mean (n+m) (run n a b q m)=(m:ℝ)*(b-a)+
      spread (n+m) (run n a b q m)/2+
      ∑ l ∈ range (n+m), (tail (n+m) (run n b a q m) l)^2 := by
  have k : mass (n+m) (run n b a q m)=1 := by
    rw [run_mass n m b a q (by linarith),← run_mass n m a b q s,h]
  have e := signed_identity _ _ _ k (run_spread n m a b q)
  linarith only [e,gap_shift n m a b q s h]

theorem disk_lower (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1)
    (h : mass (n+m) (run n a b q m)=1) :
    (m:ℝ)*(b-a)+spread (n+m) (run n a b q m)/2 ≤ mean (n+m) (run n a b q m) := by
  have nn : 0 ≤ ∑ l ∈ range (n+m), (tail (n+m) (run n b a q m) l)^2 :=
    sum_nonneg fun _ _ => sq_nonneg _
  linarith only [nn,disk_identity n m a b q s h]

theorem linear_lower (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1)
    (h : mass (n+m) (run n a b q m)=1) (hp : ∀ i ≤ n+m, 0 ≤ run n a b q m i) :
    (m:ℝ)*(b-a) ≤ mean (n+m) (run n a b q m) := by
  linarith only [disk_lower n m a b q s h,spread_nonneg _ _ hp]

theorem ratio_shift (r : ℝ) (hr : 0 ≤ r) :
    r/(1+r)+1/(1+r)=1 ∧ 1/(1+r)-r/(1+r)=(1-r)/(1+r) := by
  constructor
  · rw [← add_div,add_comm r,div_self (by positivity)]
  · exact (sub_div _ _ _).symm
theorem spread_positive (n : ℕ) (p : Coeff) (h : mass n p=1)
    (hp : ∀ i ≤ n, 0 ≤ p i) (z : ℝ) (hz : z ≠ 0) (v : evalAt n p z=0) :
    0 < spread n p := by
  by_contra! t
  have ee := le_antisymm t (spread_nonneg n p hp)
  rw [spread,double_sum] at ee
  have pos : ∀ i ∈ range (n+1), 0 ≤ p i :=
    fun i hi => hp i (Nat.le_of_lt_succ (mem_range.mp hi))
  have nn : ∀ i ∈ range (n+1), ∀ j ∈ range (n+1), 0 ≤ p i*p j*sep i j :=
    fun i hi j hj => mul_nonneg (mul_nonneg (pos i hi) (pos j hj)) (abs_nonneg _)
  obtain ⟨i,hi,u⟩ := exists_ne_zero_of_sum_ne_zero
    (show ∑ j ∈ range (n+1), p j ≠ 0 by rw [← mass,h]; norm_num)
  have row := (sum_eq_zero_iff_of_nonneg (fun i hi => sum_nonneg (nn i hi))).mp ee i hi
  unfold evalAt lin at v
  rw [sum_eq_single_of_mem i hi] at v
  · exact mul_ne_zero u (pow_ne_zero i hz) v
  · intro j hj ne
    have a := (sum_eq_zero_iff_of_nonneg (nn i hi)).mp row j hj
    have ij : (i:ℝ) ≠ j := by exact_mod_cast ne.symm
    have d : sep i j ≠ 0 := abs_ne_zero.mpr (sub_ne_zero.mpr ij)
    have b := (mul_eq_zero.mp ((mul_eq_zero.mp a).resolve_right d)).resolve_left u
    rw [b,zero_mul]

theorem disk_strict (n m : ℕ) (a b : ℝ) (q : Coeff) (s : a+b=1)
    (h : mass (n+m) (run n a b q m)=1) (hp : ∀ i ≤ n+m, 0 ≤ run n a b q m i)
    (hm : m ≠ 0) (ha : 0 < a) (hb : 0 < b) :
    (m:ℝ)*(b-a) < mean (n+m) (run n a b q m) := by
  have e : evalAt (n+m) (run n a b q m) (-a/b)=0 := by
    rw [run_eval,mul_div_cancel₀ _ hb.ne',add_neg_cancel,zero_pow hm,zero_mul]
  have u := spread_positive _ _ h hp _ (div_ne_zero (neg_ne_zero.mpr ha.ne') hb.ne') e
  linarith only [u,disk_lower n m a b q s h]

#print axioms tail_filter
#print axioms bit_sum
#print axioms bit_prod
#print axioms min_kernel
#print axioms sep_kernel
#print axioms tail_sum
#print axioms double_sum
#print axioms tail_squares
#print axioms distance_identity
#print axioms signed_identity
#print axioms spread_nonneg
#print axioms refined_bound
#print axioms quadratic_bound
#print axioms lin_step
#print axioms mass_step
#print axioms mean_as_lin
#print axioms mean_step
#print axioms form_step
#print axioms update_swap
#print axioms update_stationary
#print axioms run_form
#print axioms run_spread
#print axioms run_mass
#print axioms run_mean
#print axioms eval_step
#print axioms run_eval
#print axioms gap_shift
#print axioms disk_identity
#print axioms disk_lower
#print axioms linear_lower
#print axioms ratio_shift
#print axioms spread_positive
#print axioms disk_strict
end
end Disk
