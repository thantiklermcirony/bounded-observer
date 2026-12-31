import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Clock relations from pairs of signed phase labels.
A row is a list of rates, one for each independent hidden counter. -/
namespace Rates478

variable {J H A : Type*} [Fintype J]

def Relation (r : J → H → ℤ) (d : J → ℤ) : Prop :=
  ∀ h, ∑ j, r j h * d j = 0

def Silent (r : J → H → ℤ) : Prop :=
  ∀ d, (∀ j, -1 ≤ d j ∧ d j ≤ 1) → Relation r d → ∀ j, d j = 0

def UniqueSums (r : J → H → ℤ) : Prop :=
  ∀ (a b : J → Bool),
    (∀ h, (∑ j, if a j then r j h else 0) =
          ∑ j, if b j then r j h else 0) → a=b

theorem subset_test (r : J → H → ℤ) : Silent r ↔ UniqueSums r := by
  constructor
  · intro m a b eq
    let d (j : J) : ℤ := (if a j then 1 else 0)-(if b j then 1 else 0)
    have t : ∀ j, -1 ≤ d j ∧ d j ≤ 1 := by
      intro j
      dsimp [d]
      split <;> split <;> omega
    have rel : Relation r d := by
      intro h
      have e : ∀ j, r j h * d j = (if a j then r j h else 0) -
          (if b j then r j h else 0) := by
        intro j
        dsimp [d]
        split <;> split <;> simp
      simp_rw [e]
      rw [Finset.sum_sub_distrib,eq h,sub_self]
    funext j
    have z := m d t rel j
    dsimp [d] at z
    cases ea : a j <;> cases eb : b j <;> simp_all
  · intro u d m rel
    let a (j : J) := decide (d j = 1)
    let b (j : J) := decide (d j = -1)
    have e : a=b := by
      apply u
      intro h
      have eq : ∀ j, (if a j then r j h else 0) - (if b j then r j h else 0)
          = r j h * d j := by
        intro j
        have w := m j
        have tr : d j = -1 ∨ d j = 0 ∨ d j = 1 := by omega
        rcases tr with l|l|l <;> simp [a,b,l]
      rw [← sub_eq_zero,← Finset.sum_sub_distrib]
      simp_rw [eq]
      exact rel h
    intro j
    have c := congrFun e j
    have w := m j
    simp [a,b] at c
    omega

def signed (x : A → ℤ) (p : A × Bool) : ℤ :=
  if p.2 then x p.1 else -(x p.1)

theorem unit (x : A → ℤ) (u : ∀ a, x a = 1 ∨ x a = -1) (p : A × Bool) :
    signed x p = 1 ∨ signed x p = -1 := by
  have h := u p.1
  unfold signed
  split <;> omega

theorem separates (p q : A × Bool)
    (same : ∀ x : A → ℤ, (∀ a, x a = 1 ∨ x a = -1) →
      signed x p = signed x q) : p=q := by
  classical
  have h := same (fun _ => 1) (by simp)
  have e : p.2=q.2 := by
    unfold signed at h
    cases a : p.2 <;> cases b : q.2 <;> simp_all
  have z := same (fun a => if a=p.1 then 1 else -1)
    (by intro a; split <;> omega)
  apply Prod.ext _ e
  by_contra bad
  simp [signed,e,Ne.symm bad] at z
  split at z <;> omega

theorem no_clock_mode (r : J → H → ℤ) (u : UniqueSums r)
    (p q : J → A × Bool)
    (vanish : ∀ x : A → ℤ, Relation r (fun j => signed x (p j)-signed x (q j))) :
    p=q := by
  funext j
  apply separates
  intro x hx
  let d (i : J) := (signed x (p i)-signed x (q i))/2
  have t : ∀ i, -1 ≤ d i ∧ d i ≤ 1 := by
    intro i
    have a := unit x hx (p i)
    have b := unit x hx (q i)
    dsimp [d]
    omega
  have e : ∀ i, signed x (p i)-signed x (q i)=2*d i := by
    intro i
    have a := unit x hx (p i)
    have b := unit x hx (q i)
    dsimp [d]
    omega
  have rel : Relation r d := by
    intro h
    have z := vanish x h
    have w : ∀ i, r i h * (signed x (p i)-signed x (q i)) =
        2 * (r i h * d i) := by
      intro i
      rw [e i]
      ring
    simp_rw [w] at z
    rw [← Finset.mul_sum] at z
    omega
  have ok := (subset_test r).mpr u d t rel j
  have c := e j
  omega

theorem mode_from_relation (r : J → H → ℤ) (d : J → ℤ) (a : Relation r d)
    (k : ℤ) : Relation r (fun i => d i*k) := by
  intro h
  simp_rw [← mul_assoc]
  rw [← Finset.sum_mul,a h,zero_mul]

theorem minimal_signs (x y : ℤ) (a : x = -1 ∨ x = 1) (b : y = -1 ∨ y = 1) :
    (x-y)/2 = 0 ∨ (x-y)/2 = x := by omega

theorem three_counters (t u a b c : ℤ) :
    t*a+u*b+(t+u)*c=t*(a+c)+u*(b+c) := by ring

theorem binary_rates (a b c d : ℤ) (ha : -1 ≤ a ∧ a ≤ 1) (hb : -1 ≤ b ∧ b ≤ 1)
    (hc : -1 ≤ c ∧ c ≤ 1)
    (eq : a+2*b+4*c+8*d=0) : a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by omega

theorem cubic : (846:ℕ)^3+6*172^3<866^3 := by decide

theorem dominant (n : ℕ) :
    (846:ℕ)^(3+n)+6*172^(3+n)<866^(3+n) := by
  induction n with
  | zero => exact cubic
  | succ n h =>
    rw [← Nat.add_assoc,pow_succ,pow_succ,pow_succ]
    omega

end Rates478

#print axioms Rates478.subset_test
#print axioms Rates478.unit
#print axioms Rates478.separates
#print axioms Rates478.no_clock_mode
#print axioms Rates478.mode_from_relation
#print axioms Rates478.minimal_signs
#print axioms Rates478.three_counters
#print axioms Rates478.binary_rates
#print axioms Rates478.cubic
#print axioms Rates478.dominant
