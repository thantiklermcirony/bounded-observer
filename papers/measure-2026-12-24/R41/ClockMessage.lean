import Mathlib
namespace ClockMessage
-- Fix the common sign by taking the first word positive.
def sig (k r : Nat) : Int := if k / r % 2 = 0 then 1 else -1
def table (k : Nat) : Int × Int × Int × Int × Int × Int × Int :=
  let b := sig k 1
  let c := sig k 2
  let d := sig k 4
  let e := sig k 8
  let f := sig k 16
  let g := sig k 32
  let h := sig k 64
  (3+3*g+c+e, -3*e-3*h+f+g, 3+3*d+c+b, -3*b-3*h+f+d,
    -3*b-3*g*h+c*d+e*f, -3*e-3*d*h+c*g+b*f, b*c*d*e*f*g*h)
def score (k : Nat) : Int :=
  let (a,b,c,d,_,_,_) := table k
  a*a+b*b+c*c+d*d
def property (k : Nat) : Bool :=
  let (a,b,c,d,x,y,z) := table k
  let v := score k
  let both := x*x==36 && y*y==36 && a*a+d*d==100 && c*c+b*b==100
  let right := x*x==64 && y==0 && a*a+d*d==128 && c*c+b*b==40
  let left := y*y==64 && x==0 && c*c+b*b==128 && a*a+d*d==40
  (v < 200 || (v == 200 && both && (k==16 || k==73))) &&
  (z != 1 || v < 168 || (v == 168 && (left || right) &&
    (k==48 || k==72 || k==20 || k==65)))

set_option maxRecDepth 4096 in
set_option maxHeartbeats 3200000 in
theorem complete : (List.range 128).all property = true := by decide +kernel

theorem checked (k : Nat) (h : k < 128) : property k = true := by
  exact List.all_eq_true.mp complete k (List.mem_range.mpr h)

theorem full : table 16 = (8,-6,8,-6,-6,-6,-1) := by decide
theorem pair : score 20 = 168 ∧ score 48 = 168 := by decide
end ClockMessage
#print axioms ClockMessage.complete
#print axioms ClockMessage.checked
#print axioms ClockMessage.full
#print axioms ClockMessage.pair
