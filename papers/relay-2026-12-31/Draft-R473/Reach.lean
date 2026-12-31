import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! Each clock mark carries an orientation and an integer height.
Travel inequalities enter explicitly. See Local.md for their physical scope. -/
namespace Reach473

def area (n : ℕ) : ℕ := n*n / 4

theorem rectangle (a b n : ℕ) (h : a+b ≤ n) : a*b ≤ area n := by
  have h' := Nat.mul_le_mul h h
  have ab : 4*(a*b) ≤ (a+b)*(a+b) := by
    have z : 4*((a:ℤ)*b) ≤ (a+b:ℤ)*(a+b) := by
      nlinarith [sq_nonneg ((a:ℤ)-b)]
    exact_mod_cast z
  unfold area
  omega

theorem optimal (n : ℕ) : (n/2)*(n-n/2) = area n := by
  unfold area
  have h : n = 2*(n/2) ∨ n = 2*(n/2)+1 := by omega
  rcases h with a|a
  · rw [show n-n/2=n/2 by omega]
    have z : n*n = 4*(n/2*(n/2)) := by nlinarith [congrArg (fun t : ℕ => t*t) a]
    omega
  · rw [show n-n/2=n/2+1 by omega]
    have z : n*n = 4*(n/2*(n/2+1))+1 := by nlinarith [congrArg (fun t : ℕ => t*t) a]
    omega

structure Marks where
  up : List ℕ
  down : List ℕ

def below (a : List ℕ) (h : ℕ) : Prop := ∀ t ∈ a, t ≤ h

theorem sum_cap (a : List ℕ) (h : ℕ) (ha : below a h) :
    a.sum ≤ h*a.length := by
  induction a with
  | nil => simp
  | cons x xs ih =>
    have b := ha x (by simp)
    have c := ih (fun y hy => ha y (by simp [hy]))
    simp only [List.sum_cons,List.length_cons,Nat.mul_succ]
    omega

def freq (a : Marks) : ℤ := (a.up.sum : ℤ) - a.down.sum

theorem one_path (a : Marks) (h d q : ℕ)
    (p : below a.up h) (m : below a.down h)
    (budget : h=0 ∨ d+h+a.up.length+a.down.length ≤ q) :
    |freq a| ≤ (area (q-d) : ℤ) := by
  have ea := sum_cap _ _ p
  have eb := sum_cap _ _ m
  unfold freq
  rw [abs_le]
  rcases budget with zero|b
  · subst h
    simp only [zero_mul] at ea eb
    omega
  · have u := rectangle h a.up.length (q-d) (by omega)
    have v := rectangle h a.down.length (q-d) (by omega)
    omega

theorem calibrated (a b : Marks) (h k d q : ℕ)
    (u : below a.up h) (v : below a.down h)
    (w : below b.up k) (x : below b.down k)
    (y : h=0 ∨ d+h+a.up.length+a.down.length ≤ q)
    (z : k=0 ∨ d+k+b.up.length+b.down.length ≤ q) :
    |freq a - freq b| ≤ 2 * (area (q-d) : ℤ) := by
  have i := one_path a h d q u v y
  have j := one_path b k d q w x z
  rw [abs_le] at i j ⊢
  omega

theorem closed_pair (a : Marks) (h d q : ℕ)
    (p : below a.up h) (m : below a.down h)
    (balance : a.up.length = a.down.length)
    (budget : h=0 ∨ 2*(d+h)+a.up.length+a.down.length ≤ 2*q) :
    |freq a| ≤ (area (q-d) : ℤ) := by
  have ea := sum_cap _ _ p
  have eb := sum_cap _ _ m
  unfold freq
  rw [abs_le]
  rcases budget with zero|b
  · subst h
    simp only [zero_mul] at ea eb
    omega
  · have u := rectangle h a.up.length (q-d) (by omega)
    rw [← balance] at eb
    omega

def high (k : ℕ) := List.replicate (k-k/2) (k/2)
def low (k : ℕ) := List.replicate (k-k/2) (0 : ℕ)

theorem high_sum (k : ℕ) : (high k).sum = area k := by
  unfold high
  rw [List.sum_replicate,smul_eq_mul,mul_comm,optimal]

theorem opposite_orders (k : ℕ) :
    freq ⟨high k,low k⟩ = (area k : ℤ) ∧
    (high k).length = (low k).length ∧ k/2 + (high k).length = k := by
  simp [freq,high_sum,low,List.sum_replicate]
  simp [high]
  omega

theorem opposite_signs (k : ℕ) :
    freq ⟨high k,[]⟩ - freq ⟨[],high k⟩ = 2 * (area k : ℤ) := by
  simp [freq,high_sum]
  omega

theorem shortfall (k w : ℕ) : w ≤ area k ↔ 4*w ≤ k*k := by
  unfold area
  omega

theorem perfect_known (k t : ℕ) :
    4*t ≤ 4*area k ↔ 4*t ≤ k*k := by
  unfold area
  omega

theorem perfect_blind (k t : ℕ) :
    4*t ≤ 2*area k ↔ 8*t ≤ k*k := by
  unfold area
  omega

theorem before_reach (d q : ℕ) (e : q ≤ d+1) : area (q-d) = 0 := by
  have : q-d=0 ∨ q-d=1 := by omega
  rcases this with a|a <;> rw [a] <;> decide

theorem first_read (d : ℕ) : area (d+2-d) = 1 := by
  rw [show d+2-d=2 by omega]
  decide

theorem worked (q : ℕ) :
    (128 ≤ 4*area (q-40) ↔ 52 ≤ q) ∧
    (128 ≤ 2*area (q-40) ↔ 56 ≤ q) := by
  have a := perfect_known (q-40) 32
  have b := perfect_blind (q-40) 32
  by_cases c : q-40 ≤ 11
  · have v := Nat.mul_le_mul c c
    omega
  · have c' : 12 ≤ q-40 := by omega
    have v := Nat.mul_le_mul c' c'
    by_cases e : 16 ≤ q-40
    · have f := Nat.mul_le_mul e e
      omega
    · have h : q-40 ≤ 15 := by omega
      have f := Nat.mul_le_mul h h
      omega

end Reach473

#print axioms Reach473.rectangle
#print axioms Reach473.optimal
#print axioms Reach473.sum_cap
#print axioms Reach473.one_path
#print axioms Reach473.calibrated
#print axioms Reach473.closed_pair
#print axioms Reach473.high_sum
#print axioms Reach473.opposite_orders
#print axioms Reach473.opposite_signs
#print axioms Reach473.shortfall
#print axioms Reach473.perfect_known
#print axioms Reach473.perfect_blind
#print axioms Reach473.before_reach
#print axioms Reach473.first_read
#print axioms Reach473.worked
