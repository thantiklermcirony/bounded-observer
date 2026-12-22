import Mathlib
import Selection

namespace Counting
open Spacing Selection
abbrev Quad := ℕ → ℕ → ℕ → ℕ → ℤ
def box (m : ℕ) (f : Quad) :=
  ∑ i ∈ Finset.range m, ∑ l ∈ Finset.range m, ∑ j ∈ Finset.range m, ∑ k ∈ Finset.range m,
      f i l j k

def collision (a : ℕ → ℤ) (i l j k : ℕ) : ℤ :=
  if a i + a l = a j + a k then 1 else 0

def high (a : ℕ → ℤ) (i l j k : ℕ) : ℤ :=
  if i<j ∧ j<l ∧ i<k ∧ k<l ∧ a i+a l=a j+a k then 1 else 0

def same (i l j k : ℕ) : ℤ := if i=j ∧ l=k then 1 else 0
def allSame (i l j k : ℕ) : ℤ := if i=l ∧ i=j ∧ i=k then 1 else 0

theorem partition (a : ℕ → ℤ) (inc : StrictMono a) (i l j k : ℕ) :
    collision a i l j k =
      same i l j k + same i l k j - allSame i l j k +
      high a i l j k + high a l i j k + high a j k i l + high a k j i l := by
  have eq (x y : ℕ) : x=y ↔ a x=a y := inc.injective.eq_iff.symm
  have lt (x y : ℕ) : x<y ↔ a x<a y := inc.lt_iff_lt.symm
  simp only [collision, same, allSame, high, eq,lt]
  grind

theorem flip12 (m : ℕ) (f : Quad) :
    box m (fun i l j k => f l i j k) = box m f := by
  unfold box
  rw [Finset.sum_comm]

theorem flip34 (m : ℕ) (f : Quad) :
    box m (fun i l j k => f i l k j) = box m f := by
  unfold box
  apply Finset.sum_congr rfl; intro i _
  apply Finset.sum_congr rfl; intro l _
  rw [Finset.sum_comm]

theorem swap (m : ℕ) (f : Quad) :
    box m (fun i l j k => f j k i l) = box m f := by
  let p := (Finset.range m) ×ˢ (Finset.range m)
  have h := Finset.sum_comm (s:=p) (t:=p)
    (f:=fun a b => f b.1 b.2 a.1 a.2)
  simpa only [p,Finset.sum_product,box] using h

theorem diag (m : ℕ) : box m same = (m:ℤ)^2 := by
  unfold box same
  simp_rw [ite_and]
  have h : (Finset.range m).filter (fun x => x < m) = Finset.range m := by
    ext; simp
  simp [h,sq]
  calc
    _ = ∑ _ ∈ Finset.range m, (m:ℤ) := by
      exact Finset.sum_congr rfl (fun i hi => by simp [Finset.mem_range.mp hi])
    _ = _ := by simp

theorem diagonal (m : ℕ) : box m allSame = (m:ℤ) := by
  unfold box allSame
  simp_rw [ite_and]
  simp
  calc
    _ = ∑ _ ∈ Finset.range m, (1:ℤ) := by
      exact Finset.sum_congr rfl (fun i hi => by simp [Finset.mem_range.mp hi])
    _ = _ := by simp

theorem four (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) :
    box m (collision a) = 2*(m:ℤ)^2-m+4*box m (high a) := by
  have val : box m (collision a) =
      box m same + box m (fun i l j k => same i l k j) - box m allSame +
      box m (high a) + box m (fun i l j k => high a l i j k) +
      box m (fun i l j k => high a j k i l) + box m (fun i l j k => high a k j i l) := by
    simp only [box,partition a inc,Finset.sum_add_distrib,Finset.sum_sub_distrib]
  have t := swap m (fun a' b c d => high a b a' c d)
  rw [val,t,swap m (high a),flip12 m (high a),flip34 m same,diag,diagonal]
  ring

end Counting

#print axioms Counting.partition
#print axioms Counting.flip12
#print axioms Counting.flip34
#print axioms Counting.swap
#print axioms Counting.diag
#print axioms Counting.diagonal
#print axioms Counting.four
