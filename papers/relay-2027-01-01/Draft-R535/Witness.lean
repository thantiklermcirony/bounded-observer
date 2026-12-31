import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace Inside535.Witness

abbrev Row := ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ

def one : Row := (1,1,1,0,0,0,0,0,0)

def plus (u v : Row) : Row :=
  let (a,b,c,x,y,z,s,t,r) := u
  let (d,e,f,g,h,i,j,k,m) := v
  (a+d,b+e,c+f,x+g,y+h,z+i,s+j,t+k,r+m)

def scale (n : ℤ) (u : Row) : Row :=
  let (a,b,c,x,y,z,s,t,r) := u
  (n*a,n*b,n*c,n*x,n*y,n*z,n*s,n*t,n*r)

/-- Twenty times the eight signed matrices, in cyclic order. -/
def frames : List Row := [
  (20, 0, -17, 10, 8, -3, -10, 10, -5),
  (0, 20, -17, 10, 3, -8, 10, 5, -10),
  (0, 0, 19, 0, 4, 11, 20, 10, -5),
  (0, 0, 19, 0, -11, -4, 20, -5, 10),
  (20, 0, -1, -10, 4, 1, 10, -10, 5),
  (0, 20, -1, -10, -1, -4, -10, -5, 10),
  (0, 0, 19, 0, 4, 11, -20, -10, 5),
  (0, 0, 19, 0, -11, -4, -20, 5, -10)]

/-- Edge endpoints and eighteen times the corresponding record projector. -/
def records : List (ℕ × ℕ × Row) := [
  (0, 4, (18, 0, 0, 0, 0, 0, 0, 0, 0)),
  (0, 1, (9, 9, 0, 9, 0, 0, 0, 0, 0)),
  (4, 5, (9, 9, 0, -9, 0, 0, 0, 0, 0)),
  (1, 5, (0, 18, 0, 0, 0, 0, 0, 0, 0)),
  (1, 2, (1, 13, 4, 2, 2, 4, 3, 0, -6)),
  (5, 6, (1, 13, 4, 2, 2, 4, -3, 0, 6)),
  (2, 6, (2, 8, 8, 4, 4, 8, 0, 0, 0)),
  (2, 3, (5, 5, 8, 4, -2, 2, 3, 6, 6)),
  (6, 7, (5, 5, 8, 4, -2, 2, -3, -6, -6)),
  (3, 7, (8, 2, 8, 4, -8, -4, 0, 0, 0)),
  (3, 4, (13, 1, 4, 2, -4, -2, 3, -6, 0)),
  (7, 0, (13, 1, 4, 2, -4, -2, -3, 6, 0))]

def minors (v : Row) : Bool :=
  let (a,b,c,x,y,z,s,t,u) := v
  let p := x*x+s*s
  let q := y*y+t*t
  let r := z*z+u*u
  let m := (x*z-s*u)*y+(x*u+s*z)*t
  decide (0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < a*b-p ∧ 0 < a*c-q ∧ 0 < b*c-r ∧
          0 < a*b*c+2*m-a*r-b*q-c*p)

/-- All matrices here use the common integer scale 2,812,500. -/
def cover (i : ℕ) (f : Row) (entry : ℕ × ℕ × Row) : Bool :=
  let (s,t,e) := entry
  let k : ℤ := if i = s ∨ i = t then 153760 else 156250
  let base := plus (scale 2813750 one) (scale (-2241) f)
  minors (plus base (scale (-k) e))

def test : Bool :=
  frames.zipIdx.all fun p => records.all (cover p.2 p.1)

theorem size : frames.length * records.length = 96 := by decide

theorem balance :
    frames.foldl plus (scale 0 one) = scale 40 one := by rfl

set_option maxHeartbeats 2000000 in
theorem certificate : test = true := by decide +kernel

theorem margin :
    ((29 + 7*(124/125:ℝ))/36)^2 - (1+1/2250-(1-(124/125)^2)/4) = 349/810000 := by
  norm_num

theorem merge (b : ℝ) (h : b < 1) :
    ((29+7*b)/36)^2 < (7+b^2)/8 := by
  have z : 0 < (1-b)*(293-113*b) := mul_pos (by linarith) (by linarith)
  linarith

end Inside535.Witness

#print axioms Inside535.Witness.size
#print axioms Inside535.Witness.balance
#print axioms Inside535.Witness.certificate
#print axioms Inside535.Witness.margin
#print axioms Inside535.Witness.merge
