import Mathlib.Data.Int.Basic
import Mathlib.Data.List.Basic
/-! Finite integer certificates for the square-root trace bound.
Each of the twelve signs at a box vertex is independently enumerated.
No floating point, external oracle or generated table of answers is used. -/
namespace Corner358
abbrev Row := ℤ × ℤ × ℤ

def rows : List Row :=
  [(-1:ℤ),1].flatMap fun a =>
  [(-1:ℤ),1].flatMap fun b =>
  [(-1:ℤ),1].flatMap fun c =>
  [(-1:ℤ),1].map fun d =>
    ((a+b-c-d)/2, (a-b+c-d)/2, (a-b-c+d)/2)

def certificate (u v w : Row) : Bool :=
  let a := 6 + 2*u.1
  let b := 6 + 2*v.2.1
  let c := 6 + 2*w.2.2
  let x := u.2.1 + v.1
  let y := u.2.2 + w.1
  let z := v.2.2 + w.2.1
  let t := a+b+c
  let e := a*b+a*c+b*c-x*x-y*y-z*z
  let d := a*b*c+2*x*y*z-a*z*z-b*y*y-c*x*x
  let h := (18-t)*(18-t)-4*e
  decide (0 ≤ t ∧ 0 ≤ e ∧ 0 ≤ d ∧ (18 < t ∨ h ≤ 0 ∨ h*h ≤ 1152*d))

theorem row_count : rows.length = 16 := by decide

set_option maxHeartbeats 3000000 in
set_option maxRecDepth 8000 in
theorem all_corners :
    (rows.all fun i => rows.all fun j => rows.all fun k => certificate i j k) = true := by
  decide +kernel

end Corner358

#print axioms Corner358.row_count
#print axioms Corner358.all_corners
