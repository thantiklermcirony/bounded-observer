import Wire
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Moving482
open Wire482
def u : P := [14,26,35,45,56,36]
def v : P := [12,56,34,14,26,24]
def full (p : P) := id6.all (fun i => applyAt p i != i)
def terms (w : P) : List Term :=
  ((expand w).eraseDups.filter full).map (fun p => (true,p,0))
def x : P := [18,32,16,9]
def y : P := [6,0,21,21]
def target : Diagram := ([1,2,0,4,5,3],0)
def allTerms :=
  trim (terms u) x ++ trim (terms v) y ++ trim (terms v) y ++
    List.replicate 4 (false,target)

theorem copies : uniform u 8 = true ∧ uniform v 8 = true := by decide +kernel
theorem sizes : (terms u).length=x.length ∧ (terms v).length=y.length := by decide +kernel
theorem exactList : radix 20 (part true allTerms) = radix 20 (part false allTerms) := by
  decide +kernel

theorem paired : (part true allTerms).Perm (part false allTerms) := by
  have e := radix_perm 20 (part true allTerms)
  rw [exactList] at e
  exact e.symm.trans (radix_perm _ _)

theorem cancellation (f : Diagram → ℝ) (h : Alternates f) :
    total f (terms u) + 2 * total f (terms v) = 4 * f target := by
  have z := apart f allTerms
  rw [(paired.map f).sum_eq,sub_self] at z
  have app (l r : List Term) : total f (l++r) = total f l + total f r := by
    simp [total]
  have rr : total f (List.replicate 4 (false,target)) = -4 * f target := by
    simp [total,value]
    linarith
  unfold allTerms at z
  simp only [app,rr,trim_ok f h (terms u) x sizes.1,trim_ok f h (terms v) y sizes.2] at z
  linarith

theorem reading (f : Diagram → ℝ) (h : Alternates f)
    (d k t p q : ℝ)
    (a : total f (terms u) = 8*d^6*p)
    (b : total f (terms v) = 8*d^6*q)
    (e : f target = (k-t)/2) :
    t-k = -4*d^6*(p+2*q) := by
  have c := cancellation f h
  rw [a,b,e] at c
  linear_combination (1/2)*c

theorem both (d k t p q h : ℝ)
    (e : t-k = -4*d^6*(p+2*q)) (r : t+k = 2*d^6*h) :
    k = d^6*(h+2*(p+2*q)) ∧ t = d^6*(h-2*(p+2*q)) := by
  constructor
  · linear_combination (r-e)/2
  · linear_combination (r+e)/2

end Moving482

#print axioms Moving482.copies
#print axioms Moving482.sizes
#print axioms Moving482.exactList
#print axioms Moving482.paired
#print axioms Moving482.cancellation
#print axioms Moving482.reading
#print axioms Moving482.both
