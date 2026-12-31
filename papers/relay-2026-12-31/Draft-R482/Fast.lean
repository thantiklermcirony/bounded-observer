import Wire
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
namespace Fast482
open Wire482
set_option maxHeartbeats 7500000
set_option maxRecDepth 32768

def l1 : P := [12,45,14]
def r1 : P := [12,14,35,15]
def l2 : P := [12,45,14]
def r2 : P := [12,45,14]
def l3 : P := [12,34,56,15]
def r3 : P := [12,34,13,56,16]
def l4 : P := [12,34,13,56,45,15]
def r4 : P := [12,34,56,15,35,36]
def a1 := label true 1 (unique l1 r1)
def a2 := label false 0 (unique l2 r2)
def a3 := label true 1 (unique l3 r3)
def a4 := label true 2 (unique l4 r4)
def target (n : Nat) : Diagram := ([1,2,0,4,5,3],n)

def v1 : P := [60, 9, 41, 10, 31, 41, 31, 60]
def v2 : P := [40, 10, 30, 40]
def v3 : P := [6, 60, 3, 60, 60, 28, 60, 29]
def v4 : P := [40, 0, 40, 0, 3, 40, 3, 3, 13, 54, 12, 13, 4, 4, 3, 16, 1, 0, 40, 1, 4, 4, 3, 5, 54, 54, 0, 1, 54, 40, 54, 40, 40, 54, 40, 54, 22, 22, 54, 54, 30, 18, 30, 31, 34, 40, 21, 34, 19, 18, 18, 31, 22, 22, 54, 32, 18, 18, 40, 18, 21, 40, 21, 40]

def proofList :=
  trim a1 v1 ++ trim a2 v2 ++ trim a3 v3 ++ trim a4 v4 ++
   [(true,target 3),(true,target 3),(true,target 5),(true,target 5)]

theorem counts :
    (uniform l1 4 && uniform r1 4 && uniform l2 4 && uniform r2 4 &&
     uniform l3 8 && uniform r3 8 && uniform l4 8 && uniform r4 8) = true := by
  decide +kernel
theorem sizes :
    a1.length = v1.length ∧ a2.length = v2.length ∧
    a3.length = v3.length ∧ a4.length = v4.length := by decide +kernel
theorem matchTerms :
    radix 23 (part true proofList) = radix 23 (part false proofList) := by decide +kernel

theorem paired : (part true proofList).Perm (part false proofList) := by
  have e := radix_perm 23 (part true proofList)
  rw [matchTerms] at e
  exact e.symm.trans (radix_perm _ _)

theorem cancellation (f : Diagram → ℝ) (h : Alternates f) :
    total f a1 + total f a2 + total f a3 + total f a4 =
      -2 * (f (target 3)+f (target 5)) := by
  have z := apart f proofList
  rw [(paired.map f).sum_eq,sub_self] at z
  have app (l r : List Term) : total f (l++r) = total f l + total f r := by
    simp [total]
  have rr : total f [(true,target 3),(true,target 3),(true,target 5),(true,target 5)] =
      2*(f (target 3) + f (target 5)) := by
    simp [total,value]
    linarith
  unfold proofList at z
  simp only [app,rr,trim_ok f h a1 v1 sizes.1,trim_ok f h a2 v2 sizes.2.1,
    trim_ok f h a3 v3 sizes.2.2.1,trim_ok f h a4 v4 sizes.2.2.2] at z
  linarith

theorem first (f : Diagram → ℝ) (h : Alternates f)
    (d k t p q r : ℝ) (hd : d ≠ 0)
    (x : total f t1 = 64*d^6*p) (y : total f t2 = -64*d^6*q)
    (z : total f t3 = 128*d^7*r) (u : f ref = d^2*(k-t)/2) :
    t-k=32*d^4*(p-2*q+4*d*r) := by
  have c := Wire482.cancellation f h
  rw [x,y,z,u] at c
  apply mul_left_cancel₀ (pow_ne_zero 2 hd)
  linear_combination (-1/2)*c

theorem four (f : Diagram → ℝ) (h : Alternates f)
    (d k t p q r s : ℝ) (hd : d ≠ 0)
    (x : total f a1 = 8*d^7*p) (y : total f a2 = -4*d^6*q)
    (z : total f a3 = 8*d^7*r) (w : total f a4 = 64*d^8*s)
    (u : f (target 3) = d^3*(k-t)/2) (v : f (target 5) = d^5*(k-t)/2) :
    (d^2+1)*(t-k)=d^3*(8*d*p-4*q+8*d*r+64*d^2*s) := by
  have c := cancellation f h
  rw [x,y,z,w,u,v] at c
  apply mul_left_cancel₀ (pow_ne_zero 3 hd)
  linear_combination -c

end Fast482

#print axioms Fast482.counts
#print axioms Fast482.sizes
#print axioms Fast482.matchTerms
#print axioms Fast482.paired
#print axioms Fast482.cancellation
#print axioms Fast482.first
#print axioms Fast482.four
