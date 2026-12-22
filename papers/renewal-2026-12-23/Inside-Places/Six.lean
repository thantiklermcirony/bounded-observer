import Std
namespace Six

-- Bit positions are 01,02,03,12,13,23 from least to most significant.
def enc (x : Nat) : Nat :=
  let a := x%2
  let b := (x/2)%2
  let c := (x/4)%2
  a+2*b+4*c+8*(a^^^b)+16*(a^^^c)+32*(b^^^c)

def weight (m : Nat) : Nat :=
  m%2+(m/2)%2+(m/4)%2+(m/8)%2+(m/16)%2+(m/32)%2

def words := (List.range 8).map enc

def full (m : Nat) : Bool :=
  ((words.map fun x => x &&& m).eraseDups.length == 8)

def ok (m : Nat) : Bool :=
  weight m == 3 && full m && full (63-m)

def answers := (List.range 64).filter (fun m => m%2 == 1 && ok m)

set_option maxRecDepth 10000
set_option maxHeartbeats 1000000

theorem code : words = [0,25,42,51,52,45,30,7] := by decide

theorem separation : words.all (fun x => words.all
    (fun y => x == y || 3 ≤ weight (x^^^y))) = true := by decide

theorem count : answers.length = 6 := by decide

theorem oriented : ((List.range 64).filter ok).length = 12 := by decide

theorem switch : (ok 41 && ok 35) = true := by decide

end Six

#print axioms Six.code
#print axioms Six.separation
#print axioms Six.count
#print axioms Six.oriented
#print axioms Six.switch
