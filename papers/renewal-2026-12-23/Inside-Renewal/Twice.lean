import Std

namespace Twice

def levels : List Nat := [0,4,6,7,10,11,13,17]
def clean : List Nat := [0,1,6,7,20,21,26,27]
def totals (xs : List Nat) := xs.flatMap (fun a => xs.map (a+·))
def sector (xs : List Nat) (s : Nat) :=
  xs.filter fun a => a ≤ s && xs.contains (s-a)
def residueCount (ys : List Nat) (n j : Nat) :=
  (ys.filter (fun a => a%n == j)).length
def balanced (ys : List Nat) (d : Nat) :=
  (List.range d).all fun j => residueCount ys (2*d) j == residueCount ys (2*d) (j+d)
def code (ys : List Nat) :=
  (if balanced ys 4 then 1 else 0) +
  (if balanced ys 2 then 2 else 0) +
  (if balanced ys 1 then 4 else 0)
def weights (xs : List Nat) :=
  let all := (totals xs).map fun s => code (sector xs s)
  (List.range 8).map fun m => all.count m
def h (m : Nat) :=
  if m%2==0 then 1 else if m%4==1 then 2 else if m==3 then 4 else 8
def joint (w : List Nat) (f : Nat → Nat → Nat) :=
  ((List.range 8).map fun i =>
    ((List.range 8).map fun j => w[i]! * w[j]! * f i j).sum).sum

set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

theorem counts : weights levels = [12,8,4,8,8,8,8,8] := by decide
theorem uniform : weights clean = [8,8,8,8,8,8,8,8] := by decide
theorem ordinary : joint (weights levels) (fun i _ => h i) * 16 = 5 * 8 * 64^2 := by
  rw [counts]; decide
theorem separate : joint (weights levels) (fun i j => max (h i) (h j)) * 128 =
    57 * 8 * 64^2 := by rw [counts]; decide
theorem combined : joint (weights levels) (fun i j => h (i ||| j)) * 128 =
    71 * 8 * 64^2 := by rw [counts]; decide
theorem lifted : joint (weights clean) (fun i j => h (i ||| j)) * 128 =
    73 * 8 * 64^2 := by rw [uniform]; decide

end Twice

#print axioms Twice.counts
#print axioms Twice.uniform
#print axioms Twice.ordinary
#print axioms Twice.separate
#print axioms Twice.combined
#print axioms Twice.lifted
