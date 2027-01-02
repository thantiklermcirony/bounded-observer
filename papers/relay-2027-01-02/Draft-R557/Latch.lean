import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Choose
import Mathlib.Tactic.ByContra

namespace Inside557
open Finset
noncomputable section
variable {A B : Type} [Fintype A] [DecidableEq A] [DecidableEq B]

def bare (H : A → A → ℝ) : ℕ → A → A → ℝ
  | 0, x, y => if x = y then 1 else 0
  | n+1, x, y => ∑ u, H x u * bare H n u y

def liftWalk (H : A → A → ℝ) (g : A → A → B → B) :
    ℕ → A → A → B → B → ℝ
  | 0, x, y, i, j => if x = y ∧ i = j then 1 else 0
  | n+1, x, y, i, j => ∑ u, H x u * liftWalk H g n u y (g x u i) j

variable (H : A → A → ℝ) (g : A → A → B → B)

theorem erase [Fintype B] (n : ℕ) (x y : A) (i : B) :
    ∑ j, liftWalk H g n x y i j = bare H n x y := by
  induction n generalizing x i with
  | zero =>
    by_cases e : x = y <;> simp [liftWalk,bare,e]
  | succ n ih =>
    simp only [liftWalk,bare]
    rw [sum_comm]
    apply sum_congr rfl
    intro u _
    rw [← mul_sum,ih]

theorem passive (table : A → B)
    (rule : ∀ x y, H x y ≠ 0 → g x y (table x) = table y)
    (n : ℕ) (x y : A) (j : B) :
    liftWalk H g n x y (table x) j = if table y = j then bare H n x y else 0 := by
  induction n generalizing x with
  | zero =>
    by_cases e : x = y <;> simp [liftWalk,bare,e]
  | succ n ih =>
    by_cases e : table y = j
    · rw [ite_eq_left e,liftWalk,bare]
      apply sum_congr rfl
      intro u _
      by_cases h : H x u = 0
      · simp [h]
      · rw [rule x u h,ih,ite_eq_left e]
    · rw [ite_eq_right e,liftWalk]
      apply sum_eq_zero
      intro u _
      by_cases h : H x u = 0
      · simp [h]
      · rw [rule x u h,ih,ite_eq_right e,mul_zero]

theorem nonnegative (hp : ∀ x y, 0 ≤ H x y)
    (n : ℕ) (x y : A) (i j : B) : 0 ≤ liftWalk H g n x y i j := by
  induction n generalizing x i with
  | zero => simp [liftWalk]; split <;> simp
  | succ n ih =>
    rw [liftWalk]
    exact sum_nonneg (fun u _ => mul_nonneg (hp x u) (ih u _))

theorem beyond (level : A → B → ℕ)
    (budget : ∀ x y i, H x y ≠ 0 → level y (g x y i) ≤ level x i + 1)
    (n : ℕ) (x y : A) (i j : B) (far : level x i + n < level y j) :
    liftWalk H g n x y i j = 0 := by
  induction n generalizing x i with
  | zero =>
    rw [liftWalk,ite_eq_right]
    rintro ⟨rfl,rfl⟩
    omega
  | succ n ih =>
    rw [liftWalk]
    apply sum_eq_zero
    intro u _
    by_cases e : H x u = 0
    · simp [e]
    · have b := budget x u i e
      rw [ih u (g x u i) (by omega),mul_zero]

theorem extend (hp : ∀ x y, 0 ≤ H x y) (n : ℕ) (x u y : A) (i j : B)
    (edge : 0 < H x u) (tail : 0 < liftWalk H g n u y (g x u i) j) :
    0 < liftWalk H g (n+1) x y i j := by
  rw [liftWalk]
  apply lt_of_lt_of_le (mul_pos edge tail)
  apply single_le_sum (f := fun v => H x v * liftWalk H g n v y (g x v i) j)
  · exact fun v _ => mul_nonneg (hp x v) (nonnegative H g hp _ _ _ _ _)
  · exact mem_univ u

variable (gate : A → A → Bool → Bool)

theorem split_return (n : ℕ) (x : A) :
    bare H n x x = liftWalk H gate n x x false false +
      liftWalk H gate n x x false true := by
  rw [← erase H gate n x x false,Fintype.sum_bool,add_comm]

theorem echo (n : ℕ) (x : A) :
    liftWalk H gate n x x false false < bare H n x x ↔
      0 < liftWalk H gate n x x false true := by
  rw [split_return H gate n x, lt_add_iff_pos_right]

def mark (r : ℕ) (k : A → ℕ) (p : A → Bool) (x y : A) (b : Bool) : Bool :=
  b ^^ ((decide (k x = r) ^^ decide (k y = r)) && p x)

def dress (r : ℕ) (k : A → ℕ) (p : A → Bool) (x : A) (b : Bool) : Bool :=
  b ^^ (decide (k x = r) && p x)

variable (r : ℕ) (k : A → ℕ) (p : A → Bool)

omit [Fintype A] [DecidableEq A] in
theorem gauge (x y : A) (b : Bool) :
    dress r k p y (mark r k p x y b) =
      (dress r k p x b ^^ (decide (k y = r) && (p x ^^ p y))) := by
  unfold dress mark
  cases (decide (k x = r)) <;> cases (decide (k y = r)) <;>
    cases (p x) <;> cases (p y) <;> cases b <;> rfl

def level (r : ℕ) (k : A → ℕ) (p : A → Bool) (x : A) (b : Bool) : ℕ :=
  let a := k x + (if p x then 0 else 1)
  if dress r k p x b then 2*r+2-a else a

def legal (x y : A) : Prop :=
  k x ≤ r ∧ k y ≤ r ∧ k y ≤ k x + 1 ∧ k x ≤ k y + 1 ∧
  (k x = k y ∨ p x = p y)

omit [Fintype A] [DecidableEq A] in
theorem reversible (x y : A) (b : Bool) (e : legal r k p x y) :
    mark r k p y x (mark r k p x y b) = b := by
  unfold mark
  rcases e.2.2.2.2 with h | h
  · rw [h]
    cases (decide (k y = r)) <;> cases b <;> rfl
  · rw [h]
    cases (decide (k x = r)) <;> cases (decide (k y = r)) <;>
      cases (p y) <;> cases b <;> rfl

omit [Fintype A] [DecidableEq A] in
theorem lipschitz (x y : A) (b : Bool) (e : legal r k p x y) :
    level r k p y (mark r k p x y b) ≤ level r k p x b + 1 := by
  unfold level
  rw [gauge]
  unfold legal at e
  cases d : dress r k p x b <;> cases hx : p x <;> cases hy : p y <;>
    by_cases t : k y = r <;> simp [hx,hy,t] at e ⊢ <;> omega

theorem silent (good : ∀ x y, H x y ≠ 0 → legal r k p x y)
    (x : A) (a : k x = 0) (c : p x = true) (hr : 0 < r)
    (n : ℕ) (hn : n < 2*r+2) :
    liftWalk H (mark r k p) n x x false false = bare H n x x := by
  have ini : level r k p x false = 0 := by simp [level,dress,a,c,Ne.symm (Nat.ne_of_gt hr)]
  have fin : level r k p x true = 2*r+2 := by simp [level,dress,a,c,Ne.symm (Nat.ne_of_gt hr)]
  have d := beyond H (mark r k p) (level r k p)
    (fun u v b h => lipschitz r k p u v b (good u v h)) n x x false true
    (by rw [ini,fin]; omega)
  rw [split_return H (mark r k p),d,add_zero]

theorem prepend (hp : ∀ x y, 0 ≤ H x y) (v : ℕ → A) (b : ℕ → Bool) (n m : ℕ)
    (target : A) (j : Bool)
    (path : ∀ i < n, 0 < H (v i) (v (i+1)) ∧ gate (v i) (v (i+1)) (b i) = b (i+1))
    (tail : 0 < liftWalk H gate m (v n) target (b n) j) :
    0 < liftWalk H gate (n+m) (v 0) target (b 0) j := by
  induction n generalizing m with
  | zero => simpa using tail
  | succ n ih =>
    have e := path n (by omega)
    rw [show n+1+m = n+(m+1) by omega]
    apply ih (m+1) (fun i h => path i (by omega))
    apply extend H gate hp m (v n) (v (n+1)) _ _ _ e.1
    rw [e.2]
    exact tail

theorem witnessed (hp : ∀ x y, 0 ≤ H x y) (hr : 0 < r)
    (u v : ℕ → A)
    (information : ∀ i ≤ r, k (u i) = i ∧ k (v i) = i ∧ p (u i) = true ∧ p (v i) = false)
    (steps : ∀ i < r, 0 < H (u i) (u (i+1)) ∧ 0 < H (v (i+1)) (v i))
    (top : 0 < H (u r) (v r)) (bottom : 0 < H (v 0) (u 0)) :
    liftWalk H (mark r k p) (2*r+2) (u 0) (u 0) false false < bare H (2*r+2) (u 0) (u 0) := by
  rw [echo]
  have last : 0 < liftWalk H (mark r k p) 1 (v 0) (u 0) true true := by
    apply extend H _ hp 0 _ _ _ _ _ bottom
    simp [liftWalk,mark,(information 0 (by omega)).2.2.2]
  have back : 0 < liftWalk H (mark r k p) (r+1) (v r) (u 0) true true := by
    have route : ∀ i < r, 0 < H (v (r-i)) (v (r-(i+1))) ∧
        mark r k p (v (r-i)) (v (r-(i+1))) true = true := by
      intro i hi
      refine ⟨?_,?_⟩
      · have a := (steps (r-(i+1)) (by omega)).2
        rwa [show r-(i+1)+1 = r-i by omega] at a
      · simp [mark,(information (r-i) (by omega)).2.2.2]
    have w := prepend H (mark r k p) hp (fun i => v (r-i)) (fun _ => true) r 1 (u 0) true
      route (by simpa using last)
    simpa using w
  have mid : 0 < liftWalk H (mark r k p) (r+1+1) (u r) (u 0) true true := by
    apply extend H _ hp _ _ _ _ _ _ top
    simpa [mark,(information r le_rfl).1,(information r le_rfl).2.1] using back
  have route : ∀ i < r, 0 < H (u i) (u (i+1)) ∧
      mark r k p (u i) (u (i+1)) (decide (i = r)) = decide (i+1 = r) := by
    intro i hi
    refine ⟨(steps i hi).1,?_⟩
    simp [mark,(information i (by omega)).1,(information (i+1) (by omega)).1,
      (information i (by omega)).2.2.1,ne_of_lt hi]
  have w := prepend H (mark r k p) hp u (fun i => decide (i = r)) r (r+1+1) (u 0) true
    route (by simpa using mid)
  rw [show 2*r+2 = r+(r+1+1) by omega]
  simpa [ne_of_lt hr] using w

def fixedAt (origin x : A) (b : Bool) (budget : ℕ) : Prop :=
  ∀ n ≤ budget, ∀ j, 0 < liftWalk H gate n origin x false j → j = b

theorem next_move (hp : ∀ x y, 0 ≤ H x y) (n : ℕ) (x y : A) (i j : Bool)
    (w : 0 < liftWalk H gate (n+1) x y i j) :
    ∃ u, 0 < H x u ∧ 0 < liftWalk H gate n u y (gate x u i) j := by
  by_contra! bad
  rw [liftWalk] at w
  apply (not_le.mpr w)
  apply sum_nonpos
  intro u _
  rcases (hp x u).eq_or_lt with e | e
  · rw [← e,zero_mul]
  · exact mul_nonpos_of_nonneg_of_nonpos (hp x u) (bad u e)

theorem append_step (hp : ∀ x y, 0 ≤ H x y) (n : ℕ) (x y z : A) (i j : Bool)
    (path : 0 < liftWalk H gate n x y i j) (last : 0 < H y z) :
    0 < liftWalk H gate (n+1) x z i (gate y z j) := by
  induction n generalizing x i with
  | zero =>
    have e : x = y ∧ i = j := by
      by_contra h
      simp [liftWalk,h] at path
    rcases e with ⟨rfl,rfl⟩
    apply extend H gate hp 0 _ _ _ _ _ last
    simp [liftWalk]
  | succ n ih =>
    obtain ⟨u,a,b⟩ := next_move H gate hp n x y i j path
    exact extend H gate hp _ _ _ _ _ _ a (ih u _ b)

def inverseEdges : Prop :=
  ∀ x y, 0 < H x y → 0 < H y x ∧ ∀ j, gate x y (gate y x j) = j

theorem propagate (hp : ∀ x y, 0 ≤ H x y) (inv : inverseEdges H gate) (s : A)
    (n budget : ℕ) (x y : A) (i j : Bool) (path : 0 < liftWalk H gate n x y i j)
    (unique : fixedAt H gate s x i (n+budget)) :
    fixedAt H gate s y j budget := by
  induction n generalizing x i with
  | zero =>
    have e : x = y ∧ i = j := by
      by_contra h
      simp [liftWalk,h] at path
    rcases e with ⟨rfl,rfl⟩
    simpa using unique
  | succ n ih =>
    obtain ⟨u,a,b⟩ := next_move H gate hp n x y i j path
    apply ih u _ b
    intro l hl q seen
    obtain ⟨back,undo⟩ := inv x u a
    have h := unique (l+1) (by omega) _ (append_step H gate hp l s u x false q seen back)
    rw [← h, undo]

theorem finite_record (hp : ∀ x y, 0 ≤ H x y) (inv : inverseEdges H gate)
    (s : A) (radius : ℕ) (cover : ∀ x, ∃ n ≤ radius, 0 < bare H n s x) :
    (∀ n ≤ 2*radius+1, liftWalk H gate n s s false false = bare H n s s) ↔
    ∃ table : A → Bool, table s = false ∧
      ∀ x y, H x y ≠ 0 → gate x y (table x) = table y := by
  constructor
  · intro h
    have single : fixedAt H gate s s false (2*radius+1) := by
      intro n hn j possible
      cases j with
      | false => rfl
      | true =>
        have miss := (echo H gate n s).mpr possible
        exact absurd (h n hn) (ne_of_lt miss)
    have choosePath : ∀ x, ∃ j, ∃ n ≤ radius, 0 < liftWalk H gate n s x false j := by
      intro x
      obtain ⟨n,hn,w⟩ := cover x
      rw [← erase H gate n s x false,Fintype.sum_bool] at w
      by_cases y : 0 < liftWalk H gate n s x false true
      · exact ⟨true,n,hn,y⟩
      · refine ⟨false,n,hn,?_⟩
        by_contra! bad
        exact (not_le.mpr w) (add_nonpos (le_of_not_gt y) bad)
    choose table picks using choosePath
    have fixed : ∀ x, fixedAt H gate s x (table x) (radius+1) := by
      intro x
      obtain ⟨n,bnd,path⟩ := picks x
      exact propagate H gate hp inv s n (radius+1) s x false (table x) path
        (fun l hl => single l (by omega))
    refine ⟨table,?_,?_⟩
    · exact (fixed s 0 (by omega) false (by simp [liftWalk])).symm
    · intro x y a
      obtain ⟨n,bnd,path⟩ := picks x
      exact fixed y (n+1) (by omega) _ (append_step H gate hp n s x y false _ path
        (lt_of_le_of_ne (hp x y) (Ne.symm a)))
  · rintro ⟨table,base,rule⟩ n _
    have w := passive H gate table rule n s s false
    simpa [base] using w

end
end Inside557

#print axioms Inside557.erase
#print axioms Inside557.passive
#print axioms Inside557.nonnegative
#print axioms Inside557.beyond
#print axioms Inside557.extend
#print axioms Inside557.split_return
#print axioms Inside557.echo
#print axioms Inside557.gauge
#print axioms Inside557.reversible
#print axioms Inside557.lipschitz
#print axioms Inside557.silent
#print axioms Inside557.prepend
#print axioms Inside557.witnessed
#print axioms Inside557.next_move
#print axioms Inside557.append_step
#print axioms Inside557.propagate
#print axioms Inside557.finite_record
