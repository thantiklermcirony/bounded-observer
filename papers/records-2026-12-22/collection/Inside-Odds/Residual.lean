import TrigFit
import TrigCount
noncomputable section
open TrigFit Real
namespace Residual

variable {k : ℕ} (s : ℝ) (p : Table k)

def gap (x : ℝ) := exp (-s*x) - value p x
def speed (x : ℝ) := -s * exp (-s*x) - TrigFit.slope p x
def C (m : ℕ) := -s * co (im p) m - co (si (re p)) m
def S (m : ℕ) := -s * si (re p) m - si (co (im p)) m
def test (x : ℝ) :=
  exp (s*x) * TrigCount.wave k (-s * im p 0) (C s p) (S s p) x

theorem de (x : ℝ) : HasDerivAt (fun y => exp (s*y)) (s * exp (s*x)) x := by
  rw [mul_comm]
  simpa using ((hasDerivAt_id' x).const_mul s).exp

theorem dg (x : ℝ) : HasDerivAt (gap s p) (speed s p x) x :=
  (de (-s) x).fun_sub (first p x)

theorem eq (x : ℝ) :
    TrigCount.wave k (-s * im p 0) (C s p) (S s p) x =
    -s * TrigFit.slope p x - wave k (co (si (re p))) (si (co (im p))) x := by
  unfold TrigCount.wave TrigFit.slope wave
  rw [mul_add (-s),add_sub_assoc,Finset.mul_sum,← Finset.sum_sub_distrib]
  congr 1
  refine Finset.sum_congr rfl fun m _ => ?_
  unfold C S
  ring

theorem dd (x : ℝ) : HasDerivAt (fun y => exp (s*y)*speed s p y) (test s p x) x := by
  have b := (de s x).fun_mul (((de (-s) x).const_mul (-s)).fun_sub (second p x))
  unfold test speed
  rw [eq]
  convert b using 1
  ring

theorem cap (hs : 0 < s) (b : im p 0 ≠ 0) (a : ℝ)
    (T : Finset ℝ) (ok : ∀ x ∈ T, x ∈ Set.Ioo a (a+2*π) ∧ test s p x = 0) :
    T.card ≤ 2*k-2 := by
  apply TrigCount.constantBound (K:=k) (a := -s * im p 0) (C:=C s p) (S:=S s p) T
    (show a+2*π-a ≤ 2*π by linarith) (fun x hx => (ok x hx).1) _
    (mul_ne_zero (neg_ne_zero.mpr hs.ne') b)
  intro x hx
  exact (mul_eq_zero.mp (ok x hx).2).resolve_left (exp_pos _).ne'

theorem rise (hs : 0 < s) (a : ℝ) : speed s p a < speed s p (a+2*π) := by
  unfold speed TrigFit.slope
  rw [periodic]
  have z := Real.pi_pos
  have d : exp (-s*(a+2*π)) < exp (-s*a) := exp_lt_exp.mpr
    (mul_lt_mul_of_neg_left (by linarith) (by linarith))
  linarith [mul_lt_mul_of_neg_left d (show -s < 0 by linarith)]

theorem delta (hs : 0 < s) : StrictMono (fun x => gap s p (x+2*π) - gap s p x) := by
  intro x y h
  simp only [gap,value,periodic]
  rw [mul_add (-s) x,mul_add (-s) y,exp_add,exp_add]
  have a : exp (-s*y) < exp (-s*x) := exp_lt_exp.mpr
    (mul_lt_mul_of_neg_left h (by linarith))
  have b : exp (-s*(2*π)) < 1 := exp_lt_one_iff.mpr
    (mul_neg_of_neg_of_pos (by linarith) (by positivity))
  linarith [mul_pos (sub_pos.mpr a) (sub_pos.mpr b)]

end Residual

#print axioms Residual.de
#print axioms Residual.dg
#print axioms Residual.eq
#print axioms Residual.dd
#print axioms Residual.cap
#print axioms Residual.rise
#print axioms Residual.delta
