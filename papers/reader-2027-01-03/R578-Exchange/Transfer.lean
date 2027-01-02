import Mathlib
namespace RecordTransfer
open Matrix
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

theorem preserve (U W H P Q : Mat) (move : Q = U*P*W)
    (inv : W*U = 1) (comm : H*U = U*H) :
    trace (Q*(H*H)) = trace (P*(H*H)) := by
  have c : H*H*U = U*(H*H) := by
    rw [mul_assoc,comm,← mul_assoc H,comm,mul_assoc]
  calc
    _ = trace (U*(P*W*(H*H))) := by rw [move]; simp only [mul_assoc]
    _ = trace (P*W*(H*H)*U) := trace_mul_comm _ _
    _ = _ := by rw [mul_assoc (P*W), c, ← mul_assoc, mul_assoc P W U, inv,mul_one]

theorem three (a b c x y z : ℂ)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (h : a+b*x+c*x^2 = 0) (k : a+b*y+c*y^2 = 0)
    (l : a+b*z+c*z^2 = 0) : c = 0 := by
  have eq : c*((x-y)*(x-z)*(y-z)) = 0 := by
    linear_combination (y-z)*h - (x-z)*k + (x-y)*l
  exact (mul_eq_zero.mp eq).resolve_right
    (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr xy) (sub_ne_zero.mpr xz)) (sub_ne_zero.mpr yz))

theorem expand_moment (P A B : Mat) (s : ℂ) :
    trace (P*((A+s • B)*(A+s • B))) =
    trace (P*(A*A)) + trace (P*(A*B+B*A))*s + trace (P*(B*B))*s^2 := by
  simp only [mul_add,add_mul,mul_smul_comm,smul_mul_assoc,trace_add,trace_smul,smul_eq_mul]
  ring

theorem transfer (P Q A B : Mat) (x y z : ℂ)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (move : ∀ s : ℂ, s = x ∨ s = y ∨ s = z →
      ∃ U W : Mat, Q = U*P*W ∧ W*U = 1 ∧ (A+s • B)*U = U*(A+s • B)) :
    trace (P*(B*B)) = trace (Q*(B*B)) := by
  have h (s : ℂ) (hs : s = x ∨ s = y ∨ s = z) :
      trace (P*(A*A)) - trace (Q*(A*A)) +
      (trace (P*(A*B+B*A)) - trace (Q*(A*B+B*A)))*s +
      (trace (P*(B*B)) - trace (Q*(B*B)))*s^2 = 0 := by
    obtain ⟨U,W,hq,hi,hc⟩ := move s hs
    have he := preserve U W (A+s • B) P Q hq hi hc
    rw [expand_moment,expand_moment] at he
    linear_combination -he
  exact sub_eq_zero.mp (three _ _ _ x y z xy xz yz
    (h x (Or.inl rfl)) (h y (Or.inr (Or.inl rfl))) (h z (Or.inr (Or.inr rfl))))

end RecordTransfer
#print axioms RecordTransfer.preserve
#print axioms RecordTransfer.three
#print axioms RecordTransfer.expand_moment
#print axioms RecordTransfer.transfer
