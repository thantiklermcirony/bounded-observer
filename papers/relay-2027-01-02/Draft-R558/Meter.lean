import Latch
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Abel

namespace Inside558
noncomputable section
open Inside557 Finset
variable {A B : Type} [Fintype A] [DecidableEq A] [DecidableEq B]

section Odometer
variable [AddCommGroup B] (H : A → A → ℝ) (f : A → B)

def write (x y : A) (b : B) : B := b + (f x - f y)

omit [Fintype A] [DecidableEq A] [DecidableEq B] in
theorem undo (x y : A) (b : B) : write f y x (write f x y b) = b := by
  unfold write
  abel

omit [Fintype A] [DecidableEq A] [DecidableEq B] in
theorem compose (x y z : A) (b : B) : write f y z (write f x y b) = write f x z b := by
  unfold write
  abel

theorem transport (n : ℕ) (s x : A) (b j : B) :
    liftWalk H (write f) n s x b j = if b + (f s - f x) = j then bare H n s x else 0 := by
  have h := passive H (write f) (fun y => write f s y b)
    (fun y z _ => compose f s y z b) n s x j
  rw [show write f s s b = b by simp [write]] at h
  exact h

theorem receiver (n : ℕ) (s x : A) (j : B) (port : f x = 0) :
    liftWalk H (write f) n s x 0 j = if f s = j then bare H n s x else 0 := by
  rw [transport]
  simp [port]

end Odometer

section Record
variable (H : A → A → ℝ) (gate : A → A → B → B)

theorem begin_step (hp : ∀ x y, 0 ≤ H x y) (n : ℕ) (x y : A) (i j : B)
    (p : 0 < liftWalk H gate (n+1) x y i j) :
    ∃ u, 0 < H x u ∧ 0 < liftWalk H gate n u y (gate x u i) j := by
  by_contra! bad
  rw [liftWalk] at p
  apply (not_le.mpr p)
  apply sum_nonpos
  intro u _
  rcases (hp x u).eq_or_lt with e | e
  · rw [← e,zero_mul]
  · exact mul_nonpos_of_nonneg_of_nonpos (hp x u) (bad u e)

theorem concatenate (hp : ∀ x y, 0 ≤ H x y) (n m : ℕ) (x y z : A) (i j k : B)
    (p : 0 < liftWalk H gate n x y i j) (q : 0 < liftWalk H gate m y z j k) :
    0 < liftWalk H gate (n+m) x z i k := by
  induction n generalizing x i with
  | zero =>
    have e : x = y ∧ i = j := by
      by_contra h
      simp [liftWalk,h] at p
    rcases e with ⟨rfl,rfl⟩
    simpa using q
  | succ n ih =>
    obtain ⟨u,a,b⟩ := begin_step H gate hp n x y i j p
    rw [show n+1+m=n+m+1 by omega]
    exact extend H gate hp _ _ _ _ _ _ a (ih u _ b)

def cover (r : ℕ) : Prop := ∀ x y, ∃ n ≤ r, 0 < bare H n x y

variable [Fintype B]
theorem arrival (r : ℕ) (reach : cover H r) (x y : A) (b : B) :
    ∃ j, ∃ n ≤ r, 0 < liftWalk H gate n x y b j := by
  obtain ⟨n,hn,a⟩ := reach x y
  rw [← erase H gate n x y b] at a
  by_contra! no
  exact (not_le.mpr a) (sum_nonpos (fun j _ => no j n hn))

variable {I : Type} (s : I → A) (o : A) (b : B) (r : ℕ) (read : B → I)
def exactPort : Prop :=
  ∀ i n j, n ≤ 2*r+1 → 0 < liftWalk H gate n (s i) o b j → read j = i

def seen (x : A) (i : I) (j : B) : Prop :=
  ∃ n ≤ r+1, 0 < liftWalk H gate n (s i) x b j

theorem disjoint (hp : ∀ x y, 0 ≤ H x y) (reach : cover H r)
    (ok : exactPort H gate s o b r read) (x : A) (i l : I) (j : B)
    (p : seen H gate s b r x i j) (q : seen H gate s b r x l j) : i = l := by
  obtain ⟨n,hn,u⟩ := p
  obtain ⟨m,hm,v⟩ := q
  obtain ⟨k,t,ht,w⟩ := arrival H gate r reach x o j
  have a := ok i (n+t) k (by omega) (concatenate H gate hp n t _ _ _ _ _ _ u w)
  have c := ok l (m+t) k (by omega) (concatenate H gate hp m t _ _ _ _ _ _ v w)
  exact a.symm.trans c

theorem alphabet [Fintype I] (hp : ∀ x y, 0 ≤ H x y) (reach : cover H r)
    (ok : exactPort H gate s o b r read) : Fintype.card I ≤ Fintype.card B := by
  choose e he using (fun i => arrival H gate r reach (s i) o b)
  apply Fintype.card_le_of_injective e
  intro i j h
  obtain ⟨m,hm,u⟩ := he i
  obtain ⟨n,hn,v⟩ := he j
  apply disjoint H gate s o b r read hp reach ok o i j (e j)
  · rw [← h]
    exact ⟨m,by omega,u⟩
  · exact ⟨n,by omega,v⟩

theorem rigid [Fintype I] (hp : ∀ x y, 0 ≤ H x y) (reach : cover H r)
    (equal : Fintype.card I = Fintype.card B)
    (ok : exactPort H gate s o b r read) :
    ∃ E : A → I → B, (∀ x, Function.Bijective (E x)) ∧
      (∀ i, E (s i) i = b) ∧ (∀ i, read (E o i) = i) ∧
      ∀ x y i, H x y ≠ 0 → gate x y (E x i) = E y i := by
  choose E pick using (fun x i => arrival H gate r reach (s i) x b)
  have prior : ∀ x i, seen H gate s b r x i (E x i) := by
    intro x i
    obtain ⟨n,c,a⟩ := pick x i
    exact ⟨n,by omega,a⟩
  have bij : ∀ x, Function.Bijective (E x) := by
    intro x
    apply (Fintype.bijective_iff_injective_and_card _).mpr
    refine ⟨?_,equal⟩
    intro i l h
    apply disjoint H gate s o b r read hp reach ok x i l _ (prior x i)
    rw [h]
    exact prior x l
  have forced : ∀ x i j, seen H gate s b r x i j → E x i = j := by
    intro x i j h
    obtain ⟨l,rfl⟩ := (bij x).2 j
    rw [disjoint H gate s o b r read hp reach ok x i l _ h (prior x l)]
  refine ⟨E,bij,?_,?_,?_⟩
  · intro i
    exact forced (s i) i b ⟨0,by omega,by simp [liftWalk]⟩
  · intro i
    obtain ⟨n,c,a⟩ := pick o i
    exact ok i n _ (by omega) a
  · intro x y i w
    obtain ⟨n,c,a⟩ := pick x i
    have one : 0 < liftWalk H gate 1 x y (E x i) (gate x y (E x i)) := by
      apply extend H gate hp 0 _ _ _ _ _ (lt_of_le_of_ne (hp x y) (Ne.symm w))
      simp [liftWalk]
    exact (forced y i _ ⟨n+1, by omega, concatenate H gate hp n 1 _ _ _ _ _ _ a one⟩).symm

theorem all_orders [Fintype I] (hp : ∀ x y, 0 ≤ H x y) (reach : cover H r)
    (equal : Fintype.card I = Fintype.card B) (ok : exactPort H gate s o b r read)
    (i : I) (n : ℕ) (j : B) (bad : read j ≠ i) :
    liftWalk H gate n (s i) o b j = 0 := by
  obtain ⟨E,_,init,last,rules⟩ := rigid H gate s o b r read hp reach equal ok
  have h := passive H gate (fun x => E x i) (fun x y => rules x y i) n (s i) o j
  have ne : E o i ≠ j := by intro eq; exact bad (eq ▸ last i)
  simpa [init,ne] using h

end Record

section Rows
variable (C : ℕ) (a m : ℝ) (d f : ℕ → ℕ → ℝ)

/-- The cut triangle with zero ghost values. The diagonal d can absorb the eigenvalue. -/
def equations : Prop :=
  ∀ x y, 1 ≤ x → 1 ≤ y → x+y ≤ C →
    d x y * f x y =
    a * (f (x-1) (y+1) + f (x+1) (y-1)) +
    m * ((if x = 1 then f 2 y else if x = 2 then f 1 y else 0) +
      (if y = 1 then f x 2 else if y = 2 then f x 1 else 0))

def ghosts : Prop := ∀ x y, x=0 ∨ y=0 ∨ C<x+y → f x y = 0

theorem second (h : equations C a m d f) (g : ghosts C f) (hop : a ≠ 0)
    (blank : ∀ x, f x 1 = 0) (i : ℕ) : f i 2 = 0 := by
  suffices ∀ n j : ℕ, C < j+2+n → f j 2 = 0 from this C i (by omega)
  intro n
  induction n with
  | zero =>
    intro j hj
    exact g _ _ (by omega)
  | succ n ih =>
    intro j hj
    by_cases edge : j = 0 ∨ C < j+2
    · exact g _ _ (by omega)
    have t := h (j+1) 1 (by omega) (by omega) (by omega)
    have prev := ih (j+1) (by omega)
    have b := g (j+1+1) 0 (by omega)
    simp [blank,prev,b] at t
    exact t.resolve_left hop

theorem no_dark (h : equations C a m d f) (g : ghosts C f) (hop : a ≠ 0)
    (blank : ∀ x, f x 1 = 0) (x y : ℕ) : f x y = 0 := by
  induction y using Nat.strong_induction_on generalizing x with
  | ind y ih =>
    by_cases edge : x=0 ∨ y=0 ∨ C<x+y
    · exact g _ _ edge
    by_cases low : y=1
    · rw [low,blank]
    by_cases two : y=2
    · rw [two]
      exact second C a m d f h g hop blank x
    have t := h (x+1) (y-1) (by omega) (by omega) (by omega)
    have prev := ih (y-1) (by omega)
    have prev2 := ih (y-1-1) (by omega)
    rw [show y-1+1=y by omega] at t
    simp [prev,prev2,blank,show y-1 ≠ 1 by omega] at t
    exact t.resolve_left hop

end Rows

end
end Inside558

#print axioms Inside558.undo
#print axioms Inside558.compose
#print axioms Inside558.transport
#print axioms Inside558.receiver
#print axioms Inside558.begin_step
#print axioms Inside558.concatenate
#print axioms Inside558.arrival
#print axioms Inside558.disjoint
#print axioms Inside558.alphabet
#print axioms Inside558.rigid
#print axioms Inside558.all_orders
#print axioms Inside558.second
#print axioms Inside558.no_dark
