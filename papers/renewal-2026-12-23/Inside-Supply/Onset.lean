import Mathlib
open Finset
namespace Onset

/-- Count fresh sites and whether there has been a step inside the old support.
A two-site commutator can introduce at most one fresh site. -/
inductive Growth : ℕ → ℕ → Bool → Prop where
  | start : Growth 0 0 false
  | fresh {n k : ℕ} {b : Bool} : Growth n k b → Growth (n+1) (k+1) b
  | inside {n k : ℕ} {b : Bool} : Growth n k b → Growth (n+1) k true

theorem count {n k : ℕ} {b : Bool} (path : Growth n k b) :
    k + b.toNat ≤ n := by
  induction path with
  | start => decide
  | fresh _ ih => omega
  | inside _ ih => simp; omega

theorem delay {n k h : ℕ} (path : Growth n k true) (needed : h < k) :
    h+2 ≤ n := by
  have a := count path
  simp at a
  omega

def bracket {R : Type} [Ring R] (x y : R) := x*y-y*x

/-- Tag couplings commute on a nondegenerate charge site. -/
theorem cancel {R : Type} [Ring R] (x y z : R) (h : x*y = y*x) :
    bracket x (bracket z y) - bracket y (bracket z x) = 0 := by
  unfold bracket
  calc
    _ = z*(x*y - y*x) - (x*y-y*x)*z := by noncomm_ring
    _ = 0 := by rw [h]; simp

/-- Count the contributing exchange histories after the j=1 cancellation. -/
theorem paths (h : ℕ) : 2 * (∑ j ∈ range h, (j+1)) = h*(h+1) := by
  induction h with
  | zero => simp
  | succ n ih => rw [sum_range_succ,mul_add,ih]; ring

theorem survives (h : ℕ) (hh : 2 ≤ h) :
    (0:ℕ) < (∑ j ∈ range h, (j+1)) - 1 := by
  have z := paths h
  have q : 6 ≤ h*(h+1) := by nlinarith
  omega

abbrev M := Matrix (Fin 4) (Fin 4) ℤ

/-- One excitation, ordered 01 then 10 with the tag varying fastest. -/
def H : M := !![1,0,1,0; 0,-1,0,1; 1,0,1,1; 0,1,1,-1]
def tag : M := !![1,0,0,0; 0,-1,0,0; 0,0,1,0; 0,0,0,-1]
def deriv : ℕ → M
  | 0 => tag
  | n+1 => bracket H (deriv n)

def off (n : ℕ) : ℤ := deriv n 2 0 + deriv n 3 1

set_option maxRecDepth 5000
set_option maxHeartbeats 2400000

theorem fourth : off 0 = 0 ∧ off 1 = 0 ∧ off 2 = 0 ∧ off 3 = 0 ∧ off 4 = 16 :=
  by decide +kernel

end Onset

#print axioms Onset.count
#print axioms Onset.delay
#print axioms Onset.cancel
#print axioms Onset.paths
#print axioms Onset.survives
#print axioms Onset.fourth
