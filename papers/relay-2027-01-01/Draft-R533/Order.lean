import Mathlib.Tactic.NoncommRing
import Mathlib.Data.List.Perm.Basic
import Mathlib.Algebra.Ring.Basic

namespace Inside533.Order

variable {R : Type*} [Ring R]

def ray (x y : R) : Prop := x = y ∨ x = -y

theorem chain {x y z : R} (a : ray x y) (b : ray y z) : ray x z := by
  unfold ray at *
  rcases a with e|e <;> rcases b with g|g <;> simp [e,g]

theorem times {x y v w : R} (h : ray x y) (g : ray v w) : ray (x*v) (y*w) := by
  unfold ray at *
  rcases h with e|e <;> rcases g with f|f <;> simp [e,f]

def sel (A : R) (s : Bool) : R := if s then 1-A else 1+A
def move (A B : R) (b : Bool) : R := if b then A-B else A+B

theorem next (A B : R) (ha : A*A = 1) (s b : Bool) :
    ray (sel B (xor s b)*sel A s) (move A B b*sel A s) := by
  have h : A*(1+A)=1+A := by rw [mul_add,mul_one,ha,add_comm]
  have g : A*(1-A)= -(1-A) := by rw [mul_sub,mul_one,ha,neg_sub]
  cases s
  · left
    cases b <;> simp [sel,move,add_mul,sub_mul,h]
  · right
    cases b <;> simp [sel,move,add_mul,sub_mul,g] <;> noncomm_ring

theorem swap (A B : R) (ha : A*A = 1) (hb : B*B = 1) (s t : Bool) :
    ray (move A B s*move A B t) (move A B t*move A B s) := by
  cases s <;> cases t <;> simp [ray,move,add_mul,sub_mul,mul_add,mul_sub,ha,hb] <;>
    right <;> noncomm_ring

def products (A B : R) : List Bool → R
  | [] => 1
  | b::bs => products A B bs * move A B b

theorem reversed (A B : R) (w : List Bool) :
    ray (products B A w) (products A B w) := by
  induction w with
  | nil => exact Or.inl rfl
  | cons b bs ih =>
    rw [products,products]
    exact times ih (by cases b <;> simp [ray,move,add_comm,neg_sub])

theorem rearrange (A B : R) (ha : A*A=1) (hb : B*B=1)
    {w v : List Bool} (p : List.Perm w v) :
    ray (products A B w) (products A B v) := by
  induction p with
  | nil => exact Or.inl rfl
  | cons b _ ih => exact times ih (Or.inl rfl)
  | swap a b l =>
    simp only [products,mul_assoc]
    exact times (Or.inl rfl) (swap A B ha hb a b)
  | trans _ _ i j => exact chain i j

def path (A B : R) (s : Bool) : List Bool → R
  | [] => sel A s
  | b::bs => path B A (xor s b) bs * sel A s

theorem factor (A B : R) (ha : A*A=1) (hb : B*B=1) (s : Bool) (w : List Bool) :
    ray (path A B s w) (products A B w * sel A s) := by
  induction w generalizing A B s with
  | nil => simp [ray,path,products]
  | cons b bs ih =>
    rw [path,products]
    have r := times (ih B A hb ha (xor s b)) (show ray (sel A s) (sel A s) from Or.inl rfl)
    apply chain r
    rw [mul_assoc,mul_assoc]
    exact times (reversed A B bs) (next A B ha s b)

theorem identical (A B : R) (ha : A*A=1) (hb : B*B=1) (s : Bool)
    {w v : List Bool} (p : List.Perm w v) : ray (path A B s w) (path A B s v) := by
  apply chain (factor A B ha hb s w)
  apply chain (times (rearrange A B ha hb p) (Or.inl rfl))
  rcases factor A B ha hb s v with e|e
  · exact Or.inl e.symm
  · exact Or.inr (by rw [e,neg_neg])

end Inside533.Order

#print axioms Inside533.Order.chain
#print axioms Inside533.Order.times
#print axioms Inside533.Order.next
#print axioms Inside533.Order.swap
#print axioms Inside533.Order.reversed
#print axioms Inside533.Order.rearrange
#print axioms Inside533.Order.factor
#print axioms Inside533.Order.identical
