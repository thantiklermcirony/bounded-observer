import Std
namespace Witnesses

def weights : List Nat := [3,3,2,2,1,1,1,1]
def pi : List (List (List Nat)) :=
  [[[3,0,0,0,0,0,0,0],[3,0,0,0,0,0,0,0],[2,0,0,0,0,0,0,0],[2,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0]],
   [[3,1,1,1,0,0,0,0],[3,1,1,1,0,0,0,0],[3,1,0,0,0,0,0,0],[3,1,0,0,0,0,0,0],[2,0,0,0,0,0,0,0],[2,0,0,0,0,0,0,0],[2,0,0,0,0,0,0,0],[2,0,0,0,0,0,0,0]],
   [[3,2,2,2,0,0,0,0],[3,2,1,1,1,1,0,0],[3,1,1,1,0,0,0,0],[3,1,1,1,0,0,0,0],[3,0,0,0,0,0,0,0],[3,0,0,0,0,0,0,0],[2,1,0,0,0,0,0,0],[2,1,0,0,0,0,0,0]],
   [[3,2,2,2,2,1,0,0],[3,2,2,2,2,1,0,0],[3,1,1,1,1,1,0,0],[3,1,1,1,1,1,0,0],[3,1,0,0,0,0,0,0],[3,1,0,0,0,0,0,0],[3,1,0,0,0,0,0,0],[3,1,0,0,0,0,0,0]],
   [[3,3,3,2,2,2,0,0],[3,2,2,2,2,2,2,0],[3,2,1,1,1,1,1,0],[3,1,1,1,1,1,1,1],[3,1,1,0,0,0,0,0],[3,1,1,0,0,0,0,0],[3,1,1,0,0,0,0,0],[3,1,1,0,0,0,0,0]],
   [[3,3,2,2,2,2,2,2],[3,3,2,2,2,2,2,2],[3,3,1,1,1,1,1,1],[3,3,1,1,1,1,1,1],[3,1,1,1,0,0,0,0],[3,1,1,1,0,0,0,0],[3,1,1,1,0,0,0,0],[3,1,1,1,0,0,0,0]],
   [[3,3,3,3,3,2,2,2],[3,3,3,3,3,2,2,2],[3,2,2,2,2,1,1,1],[3,2,2,2,2,1,1,1],[3,1,1,1,1,0,0,0],[3,1,1,1,1,0,0,0],[1,1,1,1,1,1,1,0],[1,1,1,1,1,1,1,0]],
   [[3,3,3,3,3,3,3,3],[3,3,3,3,3,3,3,3],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1]]]

def input (r : Nat) := weights.flatMap fun w =>
  (List.range 8).map (fun j => if j < r then w else 0)

def ok (r : Nat) (ls : List (List Nat)) (score : Nat) : Bool :=
  ls.length == 8 && ls.all (fun x => x.length == 8 && x.all (· ≤ 3)) &&
  (ls.map List.sum == weights.map (· * r)) &&
  ((List.range 4).all fun v => ls.flatten.count v == (input r).count v) &&
  (ls.map (fun row => row.headD 0)).sum == score

def scores : List Nat := [14,20,22,24,24,24,20,14]
set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

theorem allRanks : (List.range 8).all (fun j => ok (j+1) pi[j]! scores[j]!) = true := by decide

def work : List (List Nat) := [[2,1,1,0,0,0,0,0],[2,0,0,0,0,0,0,0]]

theorem workBit : work.map List.sum = [4,2] ∧
    work.flatten.count 2 = 2 ∧ work.flatten.count 1 = 2 ∧
    work.flatten.count 0 = 12 ∧ (work.map (fun row => row.headD 0)).sum = 4 := by decide

def peak := (weights.flatMap fun w => [2*w,w,2*w,w])
theorem topSixteen : peak.count 6 = 4 ∧ peak.count 4 = 4 ∧ peak.count 3 = 4 ∧
    peak.count 2 = 12 ∧ peak.count 1 = 8 ∧ peak.sum = 84 := by decide

theorem secondReversal : 55 * 64 - 27 * 128 = 64 := by decide

end Witnesses

#print axioms Witnesses.allRanks
#print axioms Witnesses.workBit
#print axioms Witnesses.topSixteen
#print axioms Witnesses.secondReversal
