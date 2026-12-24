import Mathlib.Data.List.Nodup
/- Exact small certificates for a five-sign majority interview.
Number the five binary digits from the least significant one. -/
namespace Interview

def count : Nat → Nat → Nat
  | 0, _ => 0
  | d+1, n => n%2 + count d (n/2)

def answer (x q : Nat) : Bool := decide (3 ≤ count 5 (x ^^^ q))
def first : List Nat := (List.range 32).filter (fun x => answer x 0)
def after (q : Nat) : Nat := (first.filter (fun x => answer x q)).length
def menu : List Nat := [0,1,2,5,10,12]
def record (x : Nat) : List Bool := menu.map (answer x)

theorem half : first.length = 16 := by decide +kernel

set_option maxHeartbeats 4000000 in
theorem second : ((List.range 32).map after) =
    [16,10,10,10,10,10,10,6,10,10,10,6,10,6,6,6,10,10,10,6,10,6,6,6,10,6,6,6,6,6,6,0] := by decide +kernel

set_option maxHeartbeats 4000000 in
theorem six : ((List.range 32).map record).Nodup := by decide +kernel

end Interview
#print axioms Interview.half
#print axioms Interview.second
#print axioms Interview.six
