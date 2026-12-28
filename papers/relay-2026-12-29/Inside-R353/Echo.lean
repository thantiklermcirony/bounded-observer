import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel
import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.Trace

/-! R353. A short trace test for an internal binary choice. No noise model. -/
open scoped ComplexOrder
open Matrix InsideKernel.Reconstruction

namespace Echo353
noncomputable section
variable {M : Type*} [Monoid M] [StarMul M] {F : M → ℂ} {d : ℕ}

abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

def defect (F : M → ℂ) (x y : M) :=
  (F (star x * x) - F (star y * x)) - (F (star x * y) - F (star y * y))

theorem difference (Q : QuantumWeb M d) (h : ∀ x, (Q.act x).trace = F x)
    (x y : M) :
    defect F x y = ((Q.act x - Q.act y)ᴴ * (Q.act x - Q.act y)).trace := by
  unfold defect
  simp only [← h, map_mul, Q.echo, conjTranspose_sub, mul_sub, sub_mul, trace_sub]

theorem detect (Q : QuantumWeb M d) (h : ∀ x, (Q.act x).trace = F x)
    (x y : M) : defect F x y = 0 ↔ Q.act x = Q.act y := by
  rw [difference Q h, Matrix.trace_conjTranspose_mul_self_eq_zero_iff, sub_eq_zero]

def side (P : Mat d) (a : Bool) := if a then P else 1 - P

def branch (P U : Mat d) (a b : Bool) :=
  side P (!a) * U * side P b * U * side P a

theorem together (P U : Mat d) (a : Bool) :
    branch P U a true + branch P U a false = side P (!a) * (U * U) * side P a := by
  unfold branch
  rw [← add_mul,← add_mul,← mul_add]
  simp [side, mul_assoc]

theorem both (P U : Mat d) (p : P * P = P) :
    (∀ a, side P (!a) * (U * U) * side P a = 0) ↔ P * (U * U) = (U * U) * P := by
  constructor
  · intro h
    have a := h true
    have b := h false
    simp only [side, Bool.not_true, Bool.not_false, Bool.false_eq_true, ite_false,
      ite_true, sub_mul, mul_sub, one_mul, mul_one, sub_eq_zero] at a b
    exact b.trans a.symm
  · intro h a
    cases a
    · change P * (U * U) * (1-P) = 0
      rw [h, mul_assoc, mul_sub, mul_one, p, sub_self, mul_zero]
    · change (1-P) * (U * U) * P = 0
      rw [mul_assoc, ← h, ← mul_assoc, sub_mul, one_mul, p, sub_self, zero_mul]

theorem flip (P U : Mat d) (p : P * P = P) (comm : P * (U * U) = (U * U) * P)
    (a : Bool) : branch P U a true = -branch P U a false := by
  exact eq_neg_of_add_eq_zero_left ((together P U a).trans ((both P U p).mpr comm a))

theorem state {X Y : Mat d} (h : X = -Y) (ρ : Mat d) :
    X * ρ * Xᴴ = Y * ρ * Yᴴ := by
  rw [h, conjTranspose_neg, neg_mul, neg_mul_neg]

theorem boundary {X Y : Mat d} (h : X = -Y) (W : Mat d) :
    Xᴴ * W * X = Yᴴ * W * Y := by
  rw [h, conjTranspose_neg, neg_mul, neg_mul_neg]

open scoped Kronecker
theorem pointer {m : ℕ} {X Y : Mat d} (h : X = -Y) (G : Mat m) :
    X ⊗ₖ (1 : Mat m) + Y ⊗ₖ (1 - (G + G)) = (X + X) ⊗ₖ G := by
  have hh : Y = -X := by rw [h, neg_neg]
  rw [hh]
  ext i j
  change X i.1 j.1 * (1 : Mat m) i.2 j.2 + (-X i.1 j.1) *
    ((1 : Mat m) i.2 j.2 - (G i.2 j.2 + G i.2 j.2)) =
      (X i.1 j.1 + X i.1 j.1) * G i.2 j.2
  ring


/-- Signed interruption D = U A U. The two path exclusions imply the exchanged pair. -/
theorem exchange {R : Type*} [Ring R] {A U V : R}
    (l : V * U = 1) (r : U * V = 1)
    (quiet : A * (U*U) = (U*U) * A)
    (cross : A * (U*A*U) = -(U*A*U) * A) :
    V * (V * A * U) * U = A ∧ A * (V * A * U) = -(V * A * U) * A := by
  have one : (V*V) * (U*U) = 1 := by
    rw [mul_assoc, ← mul_assoc V U U, l, one_mul, l]
  have eq : (U*U) * (V * A * U) = U*A*U := by
    rw [← mul_assoc, ← mul_assoc, mul_assoc U U V, r, mul_one]
  constructor
  · calc
      _ = (V*V) * (A * (U*U)) := by simp only [mul_assoc]
      _ = _ := by rw [quiet, ← mul_assoc (V*V), one, one_mul]
  · rw [← eq, ← mul_assoc A (U*U), quiet, mul_assoc (U*U) A, neg_mul,
      mul_assoc (U*U) (V*A*U)] at cross
    calc
      _ = (V*V) * ((U*U) * (A * (V * A * U))) := by rw [← mul_assoc (V*V), one, one_mul]
      _ = _ := by rw [cross, mul_neg, ← mul_assoc (V*V), one, one_mul, neg_mul]

theorem signedEcho {A U : Mat d} (unit : Uᴴ * U = 1)
    (quiet : A * (U*U) = (U*U) * A)
    (cross : A * (U*A*U) = -(U*A*U) * A) :
    Uᴴ * (Uᴴ * A * U) * U = A ∧ A * (Uᴴ * A * U) = -(Uᴴ * A * U) * A :=
  exchange unit (mul_eq_one_comm.mp unit) quiet cross


theorem stop {P D : Mat d}
    (h : P * D * P = 0) (k : (1-P) * D * (1-P) = 0) :
    (P+P-1) * D = -D * (P+P-1) := by
  rw [sub_mul,one_mul,mul_sub,mul_one,sub_mul,h,sub_zero,sub_eq_zero] at k
  rw [sub_mul,add_mul,one_mul,neg_mul,mul_sub,mul_add,mul_one]
  have ke : P*D = D-D*P := by rw [← k]; abel
  rw [ke]
  abel

theorem factor {A U : Mat d} (invol : A * A = 1) (unit : Uᴴ * U = 1)
    (quiet : A * (U*U) = (U*U) * A)
    (cross : A * (U*A*U) = -(U*A*U) * A) :
    let B := Uᴴ * A * U
    let L := U * (A+B)
    B*B = 1 ∧ (A+B)*(A+B) = 1+1 ∧
    A*L = L*A ∧ B*L = L*B ∧ L*(A+B) = U+U := by
  let B := Uᴴ * A * U
  have rev : U * Uᴴ = 1 := mul_eq_one_comm.mp unit
  obtain ⟨h1,h2⟩ := signedEcho unit quiet cross
  have h3 : U * B = A * U := by
    unfold B
    rw [← mul_assoc,← mul_assoc,rev,one_mul]
  have h4 : U * A = B * U := by
    calc
      _ = U * (Uᴴ * B * U) := congrArg (U * ·) h1.symm
      _ = _ := by rw [← mul_assoc,← mul_assoc,rev,one_mul]
  have h5 : B * B = 1 := by
    change Uᴴ * A * U * B = 1
    rw [mul_assoc,h3,← mul_assoc, mul_assoc Uᴴ A A, invol, mul_one,unit]
  have h6 : (A+B) * (A+B) = 1+1 := by
    change A * B = -B * A at h2
    rw [add_mul,mul_add,mul_add,invol,h5,h2,neg_mul]
    abel
  refine ⟨h5,h6,?_,?_,?_⟩
  · change A * (U*(A+B)) = U*(A+B)*A
    rw [← mul_assoc,← h3,mul_assoc,mul_assoc U (A+B),mul_add,add_mul,h5,invol,add_comm]
  · change B * (U*(A+B)) = U*(A+B)*B
    rw [← mul_assoc,← h4,mul_assoc,mul_assoc U (A+B),mul_add,add_mul,h5,invol,add_comm]
  · change U*(A+B)*(A+B) = U+U
    rw [mul_assoc,h6,mul_add,mul_one]

theorem from_blocks {P U : Mat d} (idem : P * P = P) (unit : Uᴴ * U = 1)
    (unread : ∀ a, side P (!a) * (U * U) * side P a = 0)
    (signed : ∀ a, side P a * (U * (P+P-1) * U) * side P a = 0) :
    let A := P+P-1
    let B := Uᴴ * A * U
    let L := U * (A+B)
    B*B = 1 ∧ (A+B)*(A+B) = 1+1 ∧
    A*L = L*A ∧ B*L = L*B ∧ L*(A+B) = U+U := by
  apply factor (A := P+P-1) _ unit _ (stop (P:=P) (signed true) (signed false))
  · rw [sub_mul,one_mul,add_mul,mul_sub,mul_add,idem,mul_one]
    abel
  · rw [sub_mul,add_mul,one_mul,mul_sub,mul_add,mul_one,(both P U idem).mp unread]

theorem actual (law : Law F) (p u : M)
    (sharp : star p = p) (idem : p * p = p)
    (iso : defect F (star u * u) 1 = 0)
    (quiet : defect F (p * (u * u)) ((u * u) * p) = 0) :
    ∃ n : ℕ, ∃ Q : QuantumWeb M n, (∀ x, (Q.act x).trace = F x) ∧
    (Q.act p)ᴴ = Q.act p ∧ Q.act p * Q.act p = Q.act p ∧
    (Q.act u)ᴴ * Q.act u = 1 ∧
    Q.act p * (Q.act u * Q.act u) = (Q.act u * Q.act u) * Q.act p ∧
    ∀ a, branch (Q.act p) (Q.act u) a true = -branch (Q.act p) (Q.act u) a false ∧
      ∀ ρ, branch (Q.act p) (Q.act u) a true * ρ * (branch (Q.act p) (Q.act u) a true)ᴴ =
        branch (Q.act p) (Q.act u) a false * ρ * (branch (Q.act p) (Q.act u) a false)ᴴ := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum F).mp law
  have hi := (detect Q h _ _).mp iso
  have hc := (detect Q h _ _).mp quiet
  have hp : Q.act p * Q.act p = Q.act p := by rw [← map_mul, idem]
  rw [map_mul,Q.echo,map_one] at hi
  simp only [map_mul] at hc
  exact ⟨n,Q,h,by rw [← Q.echo,sharp],hp,hi,hc,fun a =>
    ⟨flip _ _ hp hc a,state (flip _ _ hp hc a)⟩⟩

end
end Echo353
#print axioms Echo353.difference
#print axioms Echo353.detect
#print axioms Echo353.together
#print axioms Echo353.both
#print axioms Echo353.flip
#print axioms Echo353.state
#print axioms Echo353.boundary
#print axioms Echo353.pointer
#print axioms Echo353.exchange
#print axioms Echo353.signedEcho
#print axioms Echo353.stop
#print axioms Echo353.factor
#print axioms Echo353.from_blocks
#print axioms Echo353.actual
