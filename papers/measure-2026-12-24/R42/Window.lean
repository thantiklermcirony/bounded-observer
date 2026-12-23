import Mathlib
namespace Window
-- Subtract the known phase. Within each (x,z) class the two y choices
-- realize both endpoints of an interval of length one half.
theorem diameter (a b r s lo hi : ℝ) (ar : 0 ≤ r) (bs : s ≤ 1/2)
    (upper : a + r + 1/4 ≤ hi) (lower : lo ≤ b + s - 1/4) :
    a-b ≤ hi-lo := by linarith
theorem line (a b : ℝ) (m : ℤ) (diff : a-b=2*m+1)
    (l : -3 < a-b) (h : a-b < 3) : a-b=1 ∨ a-b= -1 := by
  have u : (-2:ℤ) < m := by exact_mod_cast (by linarith : (-2:ℝ) < m)
  have v : m<(1:ℤ) := by exact_mod_cast (by linarith : (m:ℝ)<1)
  interval_cases m <;> norm_num at diff <;> simp [diff]
theorem active (k lo hi : ℝ) (h : k + 5/4 ≤ hi) (l : lo ≤ k - 3/4) :
    2 ≤ hi-lo := by linarith
theorem distinct (a b u : ℝ) (n : ℤ) (h : a-b=u*n) (l : -u < a-b)
    (r : a-b < u) : a=b := by
  have pos : 0 < u := by linarith
  have up : (n:ℝ)<1 := by nlinarith
  have low : (-1:ℝ)<n := by nlinarith
  have i : n=0 := by
    have j : n<1 := by exact_mod_cast up
    have k : (-1:ℤ)<n := by exact_mod_cast low
    omega
  simp [i] at h
  linarith

-- Ordered data words run from +++ to ---. Scores are scaled by 128.
def parity (n : ℕ) : Bool := [0,3,5,6].contains n
def sides (i j : ℕ) : ℤ × ℤ :=
  let f := fun n : ℕ => if n == i || n == j then (-1:ℤ) else 1
  let a := 3*f 0+3*f 6+f 2+f 4
  let b := -3*f 4-3*f 7+f 5+f 6
  let c := 3*f 0+3*f 3+f 2+f 1
  let d := -3*f 1-3*f 7+f 5+f 3
  (a*a+d*d,c*c+b*b)
def rule (v : ℕ) : Bool :=
  let i:=v/8
  let j:=v%8
  let (l,r):=sides i j
  j<=i || (l+r<=144 ||
      (parity i==parity j && ((i%2==1 && j%2==1 && l==128 && r==40) ||
       (4<=i && 4<=j && l==40 && r==128))))
set_option maxHeartbeats 1600000 in
theorem table : (List.range 64).all rule = true := by decide +kernel
theorem checked (v : ℕ) (h : v<64) : rule v = true := by
  exact List.all_eq_true.mp table v (List.mem_range.mpr h)
theorem achieved : sides 2 5=(72,72) ∧ sides 1 7=(128,40) ∧ sides 4 7=(40,128) := by
  decide +kernel

end Window
#print axioms Window.diameter
#print axioms Window.line
#print axioms Window.active
#print axioms Window.distinct
#print axioms Window.table
#print axioms Window.checked
#print axioms Window.achieved
