import Wire
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Relay483
open Wire482

set_option maxHeartbeats 7500000
set_option maxRecDepth 32768
def id7 : P := List.range 7
def addSwap (e : Nat) (p : P) : List P :=
  let t := shift (e/10-1) (e%10-1)
  [p.map t, id7.map fun i => applyAt p (t i)]
def paths (w : P) := w.foldl (fun l e => l.flatMap (addSwap e)) [id7]
def eight (w : P) :=
  let l := paths w
  l.eraseDups.all (fun p => l.count p == 8)
def row (w : P) (n : Nat) : List Term :=
  (paths w).eraseDups.map fun p =>
    let q := erasePin (p,n) 6
    (true,q.1.take 6,q.2)
def a : P := [16,23,45,36,25]
def b : P := [57,46,12,67,24,27]
def c : P := [45,36,12,26,57,46,14,47]
def x : P := [20,18,17,7]
def y : P := [39,6,54,8,33,54,9,39]
def z : P := [20,18,30,30,32,33,41,40,40,21,34,34,35,33,21,39,39,0,16,0,1,1,1,40,40,41,17,12,5,5,5,5]
def ledger :=
  trim (row a 0) x ++ trim (row b 1) y ++ trim (row c 1) z ++
    List.replicate 2 (false,ref)

theorem counts : eight a = true ∧ eight b = true ∧ eight c = true := by decide +kernel
theorem sizes :
    (row a 0).length=x.length ∧ (row b 1).length=y.length ∧ (row c 1).length=z.length := by
  decide +kernel
theorem terms : radix 22 (part true ledger) = radix 22 (part false ledger) := by
  decide +kernel

theorem paired : (part true ledger).Perm (part false ledger) := by
  have e := radix_perm 22 (part true ledger)
  rw [terms] at e
  exact e.symm.trans (radix_perm _ _)

theorem cancellation (f : Diagram → ℝ) (h : Alternates f) :
    total f (row a 0) + total f (row b 1) + total f (row c 1) = 2*f ref := by
  have t := apart f ledger
  rw [(paired.map f).sum_eq,sub_self] at t
  have app (l r : List Term) : total f (l++r) = total f l + total f r := by
    simp [total]
  have rr : total f (List.replicate 2 (false,ref)) = -2*f ref := by
    simp [total,value]
    linarith
  unfold ledger at t
  simp only [app,rr,trim_ok f h (row a 0) x sizes.1,trim_ok f h (row b 1) y sizes.2.1,
    trim_ok f h (row c 1) z sizes.2.2] at t
  linarith

theorem signedTest (f : Diagram → ℝ) (h : Alternates f)
    (D p q r v : ℝ) (hd : D ≠ 0)
    (a₁ : total f (row a 0) = 4*D*p)
    (a₂ : total f (row b 1) = 8*D^2*q)
    (a₃ : total f (row c 1) = 32*D^2*r)
    (e : 4*f ref = D^2*v) :
    v*D = 8*p+16*D*q+64*D*r := by
  have t := cancellation f h
  rw [a₁,a₂,a₃] at t
  apply mul_left_cancel₀ hd
  linear_combination -2*t-e

end Relay483

#print axioms Relay483.counts
#print axioms Relay483.sizes
#print axioms Relay483.terms
#print axioms Relay483.paired
#print axioms Relay483.cancellation
#print axioms Relay483.signedTest
