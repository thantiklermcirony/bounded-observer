import Std
namespace Buckets
-- Entries are total, weight, zero at one, squared Fourier numerators at 2 and 4.
structure S where
  t : Nat
  w : Nat
  z : Bool
  a : Nat
  b : Nat

def freq (ys : List Nat) (n j : Nat) :=
  (ys.filter (fun y => y%n == j)).length

def sq (ys : List Nat) (d j : Nat) :=
  let a := freq ys (2*d) j
  let b := freq ys (2*d) (j+d)
  ((a-b)+(b-a))^2

def atSum (xs : List Nat) (t : Nat) : S :=
  let ys := xs.filter fun y => y ≤ t && xs.contains (t-y)
  ⟨t,ys.length,(List.range 4).all (fun j => sq ys 4 j == 0),
    sq ys 2 0 + sq ys 2 1,sq ys 1 0⟩

def single (xs : List Nat) :=
  ((xs.flatMap (fun a => xs.map (a+·))).eraseDups).map (atSum xs)

def together (x y : S) : S :=
  ⟨x.t+y.t,x.w*y.w,x.z || y.z,x.a*y.a,x.b*y.b⟩

def rows (xs : List Nat) :=
  let l := single xs
  l.flatMap (fun a => l.map (together a))

def h (x : S) : Nat :=
  if !x.z then 1 else if x.a != 0 then 2 else if x.b != 0 then 4 else 8

def mass (xs : List S) :=
  [1,2,4,8].map fun r => ((xs.filter (fun x => h x == r)).map S.w).sum

def lefts : List Nat := [0,4,6,7,10,11,13,17]
def rights : List Nat := [0,4,6,9,10,13,15,19]

def special (l : List S) (t : Nat) :=
  let ys := (l.filter (fun x => x.t == t && h x == 8)).map S.w
  [ys.length,ys.count 8,ys.count 16,ys.count 24]

def check (allow : Bool) (l : List S) (t : Nat) :=
  let sy := l.filter (fun x => x.t == t && x.z)
  sy.all fun x => sy.all fun y =>
    x.w == y.w || (x.a*y.w^2 != y.a*x.w^2) || (x.b*y.w^2 != y.b*x.w^2) ||
      (allow && h x == 8 && h y == 8 && (t == 31 || t == 37))

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000
theorem sizes : (rows lefts).length = 625 ∧ (rows rights).length = 729 := by decide
theorem weights : mass (rows lefts) = [1024,896,512,1664] ∧
    mass (rows rights) = [1024,768,576,1728] := by decide
theorem specialRows : special (rows lefts) 31 = [8,4,2,2] ∧
    special (rows lefts) 37 = [8,4,2,2] := by decide
theorem sameWeights : (List.range 69).all (check true (rows lefts)) = true := by decide

theorem otherWeights : (List.range 77).all (check false (rows rights)) = true := by decide
theorem allTotals : (rows lefts).all (fun x => x.t < 69) = true ∧
    (rows rights).all (fun x => x.t < 77) = true := by decide

end Buckets

#print axioms Buckets.sizes
#print axioms Buckets.weights
#print axioms Buckets.specialRows
#print axioms Buckets.sameWeights
#print axioms Buckets.otherWeights
#print axioms Buckets.allTotals
