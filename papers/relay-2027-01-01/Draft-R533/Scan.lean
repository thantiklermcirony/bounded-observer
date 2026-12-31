import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Basic
import Mathlib.Data.List.Basic

namespace Inside533.Scan

variable {V : Type*} [AddCommGroup V]

structure Mark (V : Type*) [AddCommGroup V] where
  bit : Bool → V →+ V
  split : ∀ x, bit false x + bit true x = x
  sharp : ∀ a x, bit a (bit a x) = bit a x

def Closed (F : V → Prop) : Prop := F 0 ∧ ∀ x y, F x → F y → F (x+y)

def Known (P : Mark V) (x : V) : Prop := ∃ a, P.bit a x = x

def HasTable (ps : List (Mark V)) (x : V) : Prop :=
  ∀ F : V → Prop, Closed F → (∀ y, (∀ p ∈ ps, Known p y) → F y) → F x

def block : List (Mark V) → Mark V → (V → Prop) → V → Prop
  | [], q, F, x => ∀ b, F (q.bit b x)
  | p::ps, q, F, x => ∀ a b,
      p.bit a (q.bit b (p.bit a x)) = q.bit b (p.bit a x) ∧
      block ps q F (q.bit b (p.bit a x))

def run : List (Mark V) → (V → Prop) → V → Prop
  | [], F, x => F x
  | p::ps, F, x => run ps (block ps p F) x

theorem both (P : Mark V) (F : V → Prop) (cl : Closed F) (x : V)
    (h : ∀ a, F (P.bit a x)) : F x := by
  simpa only [P.split] using cl.2 _ _ (h false) (h true)

theorem blockClosed (ps : List (Mark V)) (q : Mark V) {F : V → Prop}
    (cl : Closed F) : Closed (block ps q F) := by
  induction ps with
  | nil =>
    constructor
    · intro b
      simpa using cl.1
    · intro x y hx hy b
      rw [map_add]
      exact cl.2 _ _ (hx b) (hy b)
  | cons p ps ih =>
    constructor
    · intro a b
      simp only [map_zero]
      exact ⟨trivial, ih.1⟩
    · intro x y hx hy a b
      obtain ⟨e,u⟩ := hx a b
      obtain ⟨d,v⟩ := hy a b
      simp only [map_add,e,d]
      exact ⟨trivial, ih.2 _ _ u v⟩

theorem shorter {ps : List (Mark V)} {q p : Mark V} {F : V → Prop}
    (cl : Closed F) {x : V} (h : block (p::ps) q F x) : block ps q F x := by
  have hc := blockClosed ps q cl
  exact both p _ hc x (fun a => both q _ hc _ (fun b => (h a b).2))

theorem pass {ps : List (Mark V)} {q : Mark V} {F : V → Prop}
    (cl : Closed F) {x : V} (h : block ps q F x) (b : Bool) :
    F (q.bit b x) := by
  induction ps with
  | nil => exact h b
  | cons p ps ih => exact ih (shorter cl h)

theorem carry {ps : List (Mark V)} {q : Mark V} {F : V → Prop}
    (cl : Closed F) {x : V} (h : block ps q F x)
    (known : ∀ p ∈ ps, Known p x) (b : Bool) :
    ∀ p ∈ ps, Known p (q.bit b x) := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    intro r hr
    rcases List.mem_cons.mp hr with rfl|hr
    · obtain ⟨a,e⟩ := known r (by simp)
      have eq := (h a b).1
      rw [e] at eq
      exact ⟨a,eq⟩
    · exact ih (shorter cl h) (fun v hv => known v (by simp [hv])) r hr

theorem enough (ps : List (Mark V)) (x : V) (F T : V → Prop) (cf : Closed F)
    (ct : Closed T) (h : run ps F x)
    (base : ∀ y, (∀ p ∈ ps, Known p y) → F y → T y) : T x := by
  induction ps generalizing F with
  | nil => exact base x (by simp) h
  | cons q ps ih =>
    apply ih _ (blockClosed ps q cf) h
    intro y known ok
    apply both q T ct y
    intro b
    apply base _ _ (pass cf ok b)
    intro p hp
    rcases List.mem_cons.mp hp with rfl|hp
    · exact ⟨b,p.sharp b y⟩
    · exact carry cf ok known b p hp

theorem fixed (p : Mark V) {x : V} (k : Known p x) (a : Bool) :
    p.bit a x = x ∨ p.bit a x = 0 := by
  obtain ⟨b,e⟩ := k
  have s := p.split x
  cases a <;> cases b
  · exact Or.inl e
  · rw [e] at s
    exact Or.inr (add_right_cancel (s.trans (zero_add x).symm))
  · rw [e] at s
    exact Or.inr (add_left_cancel (s.trans (add_zero x).symm))
  · exact Or.inl e

theorem still (ps : List (Mark V)) (q : Mark V) (x : V) (F : V → Prop)
    (cf : Closed F) (kq : Known q x) (kp : ∀ p ∈ ps, Known p x) (hx : F x) :
    block ps q F x := by
  induction ps with
  | nil =>
    intro b
    rcases fixed q kq b with e|e
    · rw [e]; exact hx
    · rw [e]; exact cf.1
  | cons p ps ih =>
    intro a b
    rcases fixed p (kp p (by simp)) a with e | e
    · rw [e]
      rcases fixed q kq b with d|d
      · rw [d]
        exact ⟨e,ih (fun r hr => kp r (by simp [hr]))⟩
      · rw [d,map_zero]
        exact ⟨rfl,(blockClosed ps q cf).1⟩
    · rw [e,map_zero,map_zero]
      exact ⟨rfl,(blockClosed ps q cf).1⟩

theorem stable (ps : List (Mark V)) (x : V) (F : V → Prop) (cf : Closed F)
    (known : ∀ p ∈ ps, Known p x) (hx : F x) : run ps F x := by
  induction ps generalizing F with
  | nil => exact hx
  | cons q ps ih =>
    have h : ∀ p ∈ ps, Known p x := fun p hp => known p (by simp [hp])
    exact ih _ (blockClosed ps q cf) h (still ps q x F cf (known q (by simp)) h hx)

theorem runClosed (ps : List (Mark V)) {F : V → Prop} (cf : Closed F) :
    Closed (run ps F) := by
  induction ps generalizing F with
  | nil => exact cf
  | cons p ps ih => exact ih (blockClosed ps p cf)

theorem dichotomy (ps : List (Mark V)) (x : V) :
    run ps (fun _ => True) x ↔ HasTable ps x := by
  have cl : Closed (fun _ : V => True) := ⟨trivial,fun _ _ _ _ => trivial⟩
  constructor
  · intro h T ct ht
    exact enough ps x _ T cl ct h (fun y hy _ => ht y hy)
  · intro h
    exact h _ (runClosed ps cl) (fun y hy => stable ps y _ cl hy trivial)

end Inside533.Scan

#print axioms Inside533.Scan.both
#print axioms Inside533.Scan.blockClosed
#print axioms Inside533.Scan.shorter
#print axioms Inside533.Scan.pass
#print axioms Inside533.Scan.carry
#print axioms Inside533.Scan.enough
#print axioms Inside533.Scan.fixed
#print axioms Inside533.Scan.still
#print axioms Inside533.Scan.stable
#print axioms Inside533.Scan.runClosed
#print axioms Inside533.Scan.dichotomy
