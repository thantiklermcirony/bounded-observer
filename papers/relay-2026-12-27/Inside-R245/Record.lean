import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record245
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/-- Integer code for sine at the three characters, after a common scaling. -/
def s3 (x : ℤ) : ℤ := (x+1)%3-1

def response (a b c d : ℤ) : ℤ :=
  s3 (a+b)+s3 (a+c)+s3 (a+d)+s3 (b+c)+s3 (b+d)+s3 (c+d)+
  s3 (a+b+c)+s3 (a+b+d)+s3 (a+c+d)+s3 (b+c+d)

def oneSide (a b c d : ℤ) : Prop :=
  (0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d) ∨ (a ≤ 0 ∧ b ≤ 0 ∧ c ≤ 0 ∧ d ≤ 0)
instance oneSideDec (a b c d : ℤ) : Decidable (oneSide a b c d) := by
  unfold oneSide
  infer_instance

def rep (a : Fin 3) : ℤ := (a.val:ℤ)-1

set_option maxRecDepth 16000 in
theorem exact_support : ∀ a b c d : Fin 3,
    response (rep a) (rep b) (rep c) (rep d) ≠ 0 ↔
    oneSide (rep a) (rep b) (rep c) (rep d) ∧
    (rep a ≠ 0 ∨ rep b ≠ 0 ∨ rep c ≠ 0 ∨ rep d ≠ 0) := by
  decide +kernel

def freq (p : ℤ → ℤ → ℤ → ℤ → ℤ) : Prop :=
  ∀ a b c d : ℤ, oneSide a b c d →
    (0 ≤ a → 0 ≤ b → 0 ≤ c → 0 ≤ d → 0 ≤ p a b c d) ∧
    (a ≤ 0 → b ≤ 0 → c ≤ 0 → d ≤ 0 → p a b c d ≤ 0)

theorem all_pairs (a b c d : ℤ) (hs : oneSide a b c d)
    (p q : ℤ → ℤ → ℤ → ℤ → ℤ) (hp : freq p) (hq : freq q) :
    0 ≤ p a b c d*q a b c d := by
  obtain ⟨pl,pr⟩ := hp a b c d hs
  obtain ⟨ql,qr⟩ := hq a b c d hs
  rcases hs with ⟨w,x,y,z⟩ | ⟨w,x,y,z⟩
  · exact mul_nonneg (pl w x y z) (ql w x y z)
  · exact mul_nonneg_of_nonpos_of_nonpos (pr w x y z) (qr w x y z)

theorem all_rectangles (a b c d u v w x : Fin 3)
    (f : response (rep a) (rep b) (rep c) (rep d) ≠ 0)
    (h : response (rep u) (rep v) (rep w) (rep x) ≠ 0)
    (p q : ℤ → ℤ → ℤ → ℤ → ℤ) (hp : freq p) (hq : freq q)
    (m n : ℤ) :
    0 ≤ (m*p (rep a) (rep b) (rep c) (rep d))*(n*q (rep a) (rep b) (rep c) (rep d))*
        (m*p (rep u) (rep v) (rep w) (rep x))*(n*q (rep u) (rep v) (rep w) (rep x)) := by
  have hx := all_pairs _ _ _ _ (((exact_support a b c d).mp f).1) p q hp hq
  have hz := all_pairs _ _ _ _ (((exact_support u v w x).mp h).1) p q hp hq
  convert mul_nonneg (sq_nonneg (m*n)) (mul_nonneg hx hz) using 1
  ring

theorem principal_fails :
    response 1 0 0 0 ≠ 0 ∧ response 1 1 0 0 ≠ 0 ∧
    s3 1*s3 1*s3 2*s3 1 = -1 := by decide

theorem no_real_period (a : ℝ) (wrap : 3*a=0) : a=0 := by linarith

theorem dot_monotone (s t u v : ℤ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (hu : 0 ≤ u) (hv : 0 ≤ v) :
    freq (fun a b c d => s*a+t*b+u*c+v*d) := by
  intro a b c d _
  constructor
  · intro ha hb hc hd
    positivity
  · intro ha hb hc hd
    have := mul_nonpos_of_nonneg_of_nonpos hs ha
    have := mul_nonpos_of_nonneg_of_nonpos ht hb
    have := mul_nonpos_of_nonneg_of_nonpos hu hc
    have := mul_nonpos_of_nonneg_of_nonpos hv hd
    linarith

theorem four_axes (a b c d : ℝ) (x : b+c+d=0) (y : a+c+d=0)
    (z : a+b+d=0) (w : a+b+c=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem additive_representatives (A : Type*) [AddCommGroup A] (p : A →+ ℝ)
    (x : A) (k : ℕ) (hk : 0 < k) (tor : k • x = 0) : p x = 0 := by
  have h := congrArg p tor
  rw [map_nsmul, map_zero, nsmul_eq_mul] at h
  exact (mul_eq_zero.mp h).resolve_left (by positivity)

theorem next_reading (x y a b : ℝ)
    (xa : x^2 = 4*x-2) (yb : y^2 = 4*y-2)
    (mass : a+b=1) (bar : a*x+b*y=1) :
    a*x^2+b*y^2=2 ∧ a*x^3+b*y^3=6 ∧ a*x^4+b*y^4=20 := by
  have two : a*x^2+b*y^2=2 := by
    linear_combination a*xa + b*yb + 4*bar - 2*mass
  have three : a*x^3+b*y^3=6 := by
    linear_combination a*x*xa + b*y*yb + 4*two - 2*bar
  refine ⟨two, three, ?_⟩
  linear_combination a*x^2*xa + b*y^2*yb + 4*three - 2*two

theorem moments (u : ℝ) (hu : u^2=2) :
    let x := 2-u
    let y := 2+u
    let a := y/4
    let b := x/4
    a*x^2+b*y^2=2 ∧ a*x^3+b*y^3=6 ∧ a*x^4+b*y^4=20 := by
  dsimp only
  apply next_reading <;> nlinarith

theorem separation (ε : ℝ) (h : ε < 2) : 20+ε < 22 ∧ 22 < 24-ε := by
  constructor <;> linarith

theorem cap_budget {ι : Type*} (s : Finset ι) (a M : ℝ) (target err paid : ι → ℝ)
    (p : ∀ i ∈ s, 0 ≤ paid i)
    (fit : ∀ i ∈ s, |target i| ≤ paid i + err i)
    (cost : ∑ i ∈ s, paid i ≤ 2*|a| * M) :
    ∑ i ∈ s, max (|target i| - err i) 0 ≤ 2*|a| * M := by
  apply le_trans _ cost
  apply Finset.sum_le_sum
  intro i hi
  exact max_le (by linarith [fit i hi]) (p i hi)

theorem mixed_test : ((1:ℝ)/2+1)*(1/2)*(1/2-1)*(1/2)= -3/16 := by norm_num

theorem no_phase_alias (x y r : ℝ) (k : ℤ)
    (hx : |x| < r) (hy : |y| < r)
    (same : x-y=2*r*k) : x=y := by
  have p := (abs_lt.mp hx)
  have q := (abs_lt.mp hy)
  have pr : 0 < r := lt_of_le_of_lt (abs_nonneg _) hx
  rcases lt_trichotomy k 0 with h|h|h
  · have hz : (k:ℝ) ≤ -1 := by exact_mod_cast (show k ≤ -1 by omega)
    nlinarith
  · subst k
    norm_num at same
    linarith
  · have hz : (1:ℝ) ≤ k := by exact_mod_cast (show 1 ≤ k by omega)
    nlinarith

/-- A finite exponential sum with nonzero bases cannot have a full block of zeros
    unless all earlier entries vanish. No distinctness of frequencies is needed. -/
theorem finite_window {ι : Type*} (s : Finset ι) (a z : ι → ℂ)
    (hz : ∀ i ∈ s, z i ≠ 0) (N : ℕ)
    (tail : ∀ n ≥ N, n < N+s.card → ∑ i ∈ s, a i*z i^n = 0) :
    ∀ n : ℕ, n ≤ N → ∑ i ∈ s, a i*z i^n = 0 := by
  classical
  induction s using Finset.induction_on generalizing a with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.card_insert_of_notMem hi] at tail
    have shift (n : ℕ) :
        (∑ j ∈ insert i s, a j*z j^(n+1)) -
        z i*(∑ j ∈ insert i s, a j*z j^n) =
        ∑ j ∈ s, (a j*(z j-z i))*z j^n := by
      rw [Finset.sum_insert hi, Finset.sum_insert hi, mul_add, pow_succ (z i)]
      rw [show z i*(a i*z i^n)=a i*(z i^n*z i) by ring,
        add_sub_add_left_eq_sub, Finset.mul_sum, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro j _
      rw [pow_succ]
      ring
    have vanished := ih (fun j => a j*(z j-z i))
      (fun j hj => hz j (Finset.mem_insert_of_mem hj)) (by
        intro n hn htop
        rw [← shift, tail (n+1) (by omega) (by omega), tail n hn (by omega), mul_zero, sub_zero])
    have nz := hz i (Finset.mem_insert_self i s)
    have step (n : ℕ) (hn : n ≤ N) (h : ∑ j ∈ insert i s, a j*z j^(n+1)=0) :
        ∑ j ∈ insert i s, a j*z j^n=0 := by
      have eq := shift n
      rw [h, vanished n hn, zero_sub, neg_eq_zero] at eq
      exact (mul_eq_zero.mp eq).resolve_left nz
    have back (k : ℕ) : ∀ n : ℕ, N = n+k → ∑ j ∈ insert i s, a j*z j^n = 0 := by
      induction k with
      | zero => intro n h; exact tail n (by omega) (by omega)
      | succ k hh => intro n h; exact step n (by omega) (hh (n+1) (by omega))
    intro n hn
    exact back (N-n) n (by omega)

/-- If two independent phase labels realize the two sign patterns along
    rays from an occupied point, finite spectra contradict the rectangle law. -/
theorem finite_break {ι : Type*} (s : Finset ι) (a u v : ι → ℂ)
    (hu : ∀ i ∈ s, u i ≠ 0) (hv : ∀ i ∈ s, v i ≠ 0)
    (alive : ∑ i ∈ s, a i ≠ 0)
    (P Q : ℝ)
    (rule : ∀ n m : ℕ, (∑ i ∈ s, a i*u i^n) ≠ 0 → (∑ i ∈ s, a i*v i^m) ≠ 0 →
      0 ≤ (P+n)*(Q+n)*(P+m)*(Q-m)) : False := by
  obtain ⟨N, hN⟩ := exists_nat_gt (|P|+|Q|)
  have far (n : ℕ) (h : N ≤ n) : 0 < P+n ∧ 0 < Q+n ∧ Q-n < 0 := by
    have hn : (N:ℝ) ≤ n := by exact_mod_cast h
    have p := abs_nonneg P
    have q := abs_nonneg Q
    refine ⟨?_,?_,?_⟩ <;> linarith [le_abs_self Q, neg_le_abs P, neg_le_abs Q]
  have found (w : ι → ℂ) (nz : ∀ i ∈ s, w i ≠ 0) :
      ∃ n ≥ N, n < N+s.card ∧ (∑ i ∈ s, a i*w i^n) ≠ 0 := by
    by_contra! h
    have eq := finite_window s a w nz N h 0 (Nat.zero_le N)
    exact alive (by simpa using eq)
  obtain ⟨n, hn, _, fn⟩ := found u hu
  obtain ⟨m, hm, _, fm⟩ := found v hv
  obtain ⟨e,f,_⟩ := far n hn
  obtain ⟨g,_,j⟩ := far m hm
  exact (not_lt.mpr (rule n m fn fm)) (mul_neg_of_pos_of_neg (mul_pos (mul_pos e f) g) j)

/-- Even for a non-Hermitian complex table, low rank forces a large reading. -/
theorem rank_leak {d : ℕ} (hd : 0 < d) (T : Matrix (Fin (d+1)) (Fin (d+1)) ℂ)
    (low : T.rank ≤ d) (b : ℝ) (base : ∀ i, b ≤ ‖T i i‖) :
    ∃ i j, i ≠ j ∧ b / d ≤ ‖T i j‖ := by
  by_contra! small
  have pos : 0 < (d:ℝ) := by exact_mod_cast hd
  have nz : T.det ≠ 0 := by
    apply det_ne_zero_of_sum_row_lt_diag
    intro i
    have card : (Finset.univ.erase i).card = d := by
      rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Fintype.card_fin]
      omega
    have many : (Finset.univ.erase i).Nonempty := Finset.card_pos.mp (by rwa [card])
    calc
      _ < ∑ _j ∈ Finset.univ.erase i, b / d := by
        apply Finset.sum_lt_sum_of_nonempty many
        intro j hj
        exact small i j (Ne.symm (Finset.mem_erase.mp hj).1)
      _ = b := by rw [Finset.sum_const, card, nsmul_eq_mul, mul_div_cancel₀ _ pos.ne']
      _ ≤ ‖T i i‖ := base i
  rw [Matrix.rank_of_det_ne_zero nz, Fintype.card_fin] at low
  omega

/-- Finite sums of nonzero exponential modes factor through the mode index. -/
theorem ray_leak {d : ℕ} (hd : 0 < d) (a z : Fin d → ℂ) (nz : ∀ k, z k ≠ 0) :
    ∃ n : ℤ, n ≠ 0 ∧ |n| ≤ (d:ℤ) ∧
      ‖∑ k, a k‖ / d ≤ ‖∑ k, a k * z k ^ n‖ := by
  let U : Matrix (Fin (d+1)) (Fin d) ℂ := fun i k => a k * z k ^ (i.val : ℤ)
  let V : Matrix (Fin d) (Fin (d+1)) ℂ := fun k j => z k ^ (-(j.val : ℤ))
  have form (i j) : (U * V) i j = ∑ k, a k * z k ^ ((i.val : ℤ) - j.val) := by
    rw [Matrix.mul_apply]
    apply Finset.sum_congr rfl
    intro k _
    dsimp [U,V]
    rw [mul_assoc, sub_eq_add_neg, zpow_add₀ (nz k)]
  have low := (Matrix.rank_mul_le_left U V).trans (Matrix.rank_le_width U)
  obtain ⟨i,j,hij,h⟩ := rank_leak hd (U*V) low ‖∑ k, a k‖ (by
    intro i
    simp [form])
  rw [form] at h
  refine ⟨(i.val : ℤ) - j.val, ?_, ?_, h⟩
  · intro same
    apply hij
    exact Fin.ext (by omega)
  · rw [abs_le]
    constructor <;> omega

theorem error_test (d ε b c : ℝ) (hd : 0 < d) (truth signal : ℝ)
    (low : b-ε ≤ truth) (witness : truth/d ≤ signal) (upper : signal ≤ c+ε) :
    b ≤ d*c + (d+1)*ε := by
  have := (div_le_iff₀ hd).mp witness
  nlinarith [mul_le_mul_of_nonneg_left upper hd.le]

end

#print axioms exact_support
#print axioms all_pairs
#print axioms all_rectangles
#print axioms principal_fails
#print axioms no_real_period
#print axioms dot_monotone
#print axioms four_axes
#print axioms additive_representatives
#print axioms next_reading
#print axioms moments
#print axioms separation
#print axioms cap_budget
#print axioms mixed_test
#print axioms no_phase_alias
#print axioms finite_window
#print axioms finite_break
#print axioms rank_leak
#print axioms ray_leak
#print axioms error_test
end Record245
