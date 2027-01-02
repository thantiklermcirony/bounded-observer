import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Inside556
noncomputable section
open Finset

abbrev Site := ℤ × ℤ

structure Model where
  a : ℝ
  m : ℝ
  U : ℤ → ℝ

def height (s : Site) : ℤ := s.2 - s.1

def step (s : Site) (i : Fin 7) : Site :=
  match i.val with
  | 0 => (s.1+1, s.2-1)
  | 1 => (s.1-1, s.2+1)
  | 2 => (s.1+1, s.2)
  | 3 => (s.1-1, s.2)
  | 4 => (s.1, s.2+1)
  | 5 => (s.1, s.2-1)
  | _ => s

def weight (p : Model) (closed : Bool) (s : Site) (i : Fin 7) : ℝ :=
  if s.1 < 1 then 0 else
  match i.val with
  | 0 => if closed = true ∧ s.2 < 2 then 0 else p.a
  | 1 => if s.1 < 2 then 0 else p.a
  | 2 => if s.1 = 1 then p.m else 0
  | 3 => if s.1 = 2 then p.m else 0
  | 4 => if closed = true ∧ s.2 = 1 then p.m else 0
  | 5 => if closed = true ∧ s.2 = 2 then p.m else 0
  | _ => if closed = true ∧ s.2 < s.1 then p.U s.2 else p.U s.1

def walk (p : Model) (closed : Bool) : ℕ → Site → Site → ℝ
  | 0, s, t => if s = t then 1 else 0
  | n+1, s, t =>
    ∑ i : Fin 7, weight p closed s i * walk p closed n (step s i) t

theorem bounds (s : Site) (i : Fin 7) :
    height s - 2 ≤ height (step s i) ∧ height (step s i) ≤ height s + 2 := by
  fin_cases i <;> simp [height,step] <;> omega

theorem strict (s : Site) (i : Fin 7) (e : i ≠ 0) :
    height s - 2 < height (step s i) := by
  fin_cases i <;> simp [height,step] at * <;> omega

theorem agreement (p : Model) (s : Site) (i : Fin 7)
    (h : 2 ≤ height s + height (step s i)) :
    weight p true s i = weight p false s i := by
  fin_cases i <;> simp [height,step,weight] at * <;> (try split_ifs) <;> first | rfl | omega

theorem too_far (p : Model) (c : Bool) (n : ℕ) (s t : Site)
    (h : height t + 2*(n : ℤ) < height s ∨ height s + 2*(n : ℤ) < height t) :
    walk p c n s t = 0 := by
  induction n generalizing s with
  | zero =>
    have ne : s ≠ t := by intro e; subst t; omega
    simp [walk,ne]
  | succ n ih =>
    rw [walk]
    apply sum_eq_zero
    intro i _
    have b := bounds s i
    rw [ih (step s i) (by omega), mul_zero]

theorem bulk (p : Model) (n : ℕ) (s t : Site)
    (h : 2*(n : ℤ) ≤ height s + height t) :
    walk p true n s t = walk p false n s t := by
  induction n generalizing s with
  | zero => rfl
  | succ n ih =>
    rw [walk,walk]
    apply sum_congr rfl
    intro i _
    have b := bounds s i
    rw [ih (step s i) (by omega)]
    by_cases e : 2 ≤ height s + height (step s i)
    · rw [agreement p s i e]
    · rw [too_far p false n (step s i) t (by omega),mul_zero,mul_zero]

theorem straight (p : Model) (n : ℕ) (s t : Site) (x : 1 ≤ s.1)
    (y : (n : ℤ)+1 ≤ s.2) (u : t.1 = s.1+(n : ℤ)) (v : t.2 = s.2-(n : ℤ)) :
    walk p true n s t = p.a ^ n := by
  induction n generalizing s with
  | zero =>
    have e : s = t := Prod.ext (by omega) (by omega)
    simp [walk,e]
  | succ n ih =>
    rw [walk, Finset.sum_eq_single (0 : Fin 7)]
    · have w : weight p true s 0 = p.a := by
        simp [weight,show ¬s.1 < 1 by omega,show ¬s.2 < 2 by omega]
      rw [w,ih (step s 0) (by simp [step]; omega) (by simp [step]; omega)
        (by simp [step]; omega) (by simp [step]; omega),pow_succ']
    · intro i _ e
      have b := strict s i e
      have z : height s - height t = 2*((n : ℤ)+1) := by unfold height; omega
      rw [too_far p true n (step s i) t (by omega), mul_zero]
    · simp

def shift (z : ℤ) (s : Site) : Site := (s.1,s.2+z)

theorem step_shift (z : ℤ) (s : Site) (i : Fin 7) :
    step (shift z s) i = shift z (step s i) := by
  fin_cases i <;> simp [step,shift] <;> omega

theorem weight_shift (p : Model) (z : ℤ) (s : Site) (i : Fin 7) :
    weight p false (shift z s) i = weight p false s i := by
  fin_cases i <;> simp [weight,shift] <;> rfl

theorem translate (p : Model) (z : ℤ) (n : ℕ) (s t : Site) :
    walk p false n (shift z s) (shift z t) = walk p false n s t := by
  induction n generalizing s with
  | zero =>
    have h : shift z s = shift z t ↔ s = t := by simp [shift,Prod.ext_iff]
    simp [walk,h]
  | succ n ih =>
    rw [walk,walk]
    apply sum_congr rfl
    intro i _
    rw [weight_shift,step_shift,ih]

def start (k : ℕ) : Site := (1,(k : ℤ)+1)
def other (k : ℕ) : Site := ((k : ℤ)+1,1)

def moment (p : Model) (k n : ℕ) : ℝ :=
  walk p true n (start k) (start k) + walk p true n (start k) (other k)

def line (p : Model) (n : ℕ) : ℝ := walk p false n (1,1) (1,1)

theorem direct (p : Model) (k n : ℕ) (h : n ≤ k) :
    walk p true n (start k) (start k) = line p n := by
  rw [bulk p n _ _ (by simp [height,start]; omega)]
  have e : start k = shift k (1,1) := by simp [start,shift,add_comm]
  rw [e, translate]
  rfl

theorem early (p : Model) (k n : ℕ) (h : n < k) :
    moment p k n = line p n := by
  unfold moment
  rw [direct p k n (by omega),too_far p true n (start k) (other k)
    (by simp [height,start,other]; omega),add_zero]

theorem arrival (p : Model) (k : ℕ) :
    moment p k k = line p k + p.a ^ k := by
  unfold moment
  rw [direct p k k le_rfl, straight p k (start k) (other k) (by simp [start])
    (by simp [start]) (by simp [start,other,add_comm]) (by simp [start,other])]

theorem first_difference (p : Model) (k l : ℕ) (hk : 0 < k) (hl : k < l)
    (ha : 0 < p.a) :
    (∀ n < k, moment p k n = moment p l n) ∧
    moment p k k - moment p l k = p.a ^ k ∧ moment p l k < moment p k k ∧
    moment p k 0 = 1 := by
  refine ⟨fun n hn => ?_,?_,?_,?_⟩
  · rw [early p k n hn,early p l n (by omega)]
  · rw [arrival,early p l k hl,add_sub_cancel_left]
  · rw [arrival,early p l k hl]
    exact lt_add_of_pos_right _ (pow_pos ha _)
  · rw [early p k 0 hk]
    simp [line,walk]

end
end Inside556

#print axioms Inside556.bounds
#print axioms Inside556.strict
#print axioms Inside556.agreement
#print axioms Inside556.too_far
#print axioms Inside556.bulk
#print axioms Inside556.straight
#print axioms Inside556.step_shift
#print axioms Inside556.weight_shift
#print axioms Inside556.translate
#print axioms Inside556.direct
#print axioms Inside556.early
#print axioms Inside556.arrival
#print axioms Inside556.first_difference
