import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Inside533.Meter

theorem typeBlock (n m z : ℕ) (h : m*z ≤ n) :
    m*z ≤ m*(n/m) := by
  rcases Nat.eq_zero_or_pos m with e|e
  · simp [e]
  · exact Nat.mul_le_mul_left m ((Nat.le_div_iff_mul_le e).mpr (by rwa [Nat.mul_comm]))

theorem leftovers (a b m : ℕ) : (a%m+b%m)%m=(a+b)%m := by
  exact (Nat.add_mod a b m).symm

theorem ranked (a b m : ℕ) (ma : a<m) (mb : b<m) :
    (a+b)/m ≤ 1 := by
  have h : 0 < m := by omega
  have : (a+b)/m < 2 := (Nat.div_lt_iff_lt_mul h).mpr (by omega)
  omega

theorem cut (D w c : ℤ) (hc : 0 ≤ c) :
    max D (D+w-c) = D+max 0 (w-c) ∧
    max (D-c) (D+w) = D+max 0 (w-c)+max (-c) (min c w) := by
  omega

theorem echo54 (loss e : ℝ) (control : e ≤ 1/256)
    (cert : loss ≤ 5/65536+(2317/1000)*e) :
    99087/100000 < 1-loss := by linarith

theorem echo38 (loss e : ℝ) (control : e ≤ 1/256)
    (cert : loss ≤ 17/262144+(1801/1000)*e) :
    99289/100000 < 1-loss := by linarith

theorem charge (d c success fail g issued : ℝ)
    (cost : d*(1-g) ≤ c*fail) (pos : 0 ≤ success)
    (charge : success*fail ≤ issued) (cd : d ≤ c)
    (nonneg : 0 ≤ c) (mass : success ≤ 1) :
    d*(1-success*g) ≤ c*(issued+(1-success)) := by
  nlinarith [mul_le_mul_of_nonneg_left cost pos, mul_le_mul_of_nonneg_left charge nonneg,
    mul_le_mul_of_nonneg_right cd (sub_nonneg.mpr mass)]

theorem protocol (s loss g : ℝ)
    (cost : (11/32)*(1-s*g) ≤ 10*loss) (obs : loss ≤ 1/1000) :
    267/275 ≤ s*g := by linarith

theorem serial26 (u v x y : ℝ) (ny : 0 ≤ y)
    (b : u ≤ x+y) (hu : 0 ≤ u) (e : v = 2*u+y) :
    2*v^2 ≤ 26*(x^2+y^2) := by
  have h : v^2 ≤ (2*x+3*y)^2 := by
    apply pow_le_pow_left₀ <;> linarith
  nlinarith [sq_nonneg (3*x-2*y)]

theorem serial10 (u x y : ℝ) (ny : 0 ≤ y)
    (b : u ≤ x+y) (hu : 0 ≤ u) :
    2*(u+y)^2 ≤ 10*(x^2+y^2) := by
  have h : (u+y)^2 ≤ (x+2*y)^2 := by
    apply pow_le_pow_left₀ <;> linarith
  nlinarith [sq_nonneg (2*x-y)]

theorem firstbit (s d a : ℝ) (bd : a^2 ≤ d*(2*s-d)) (s0 : 0 ≤ s) :
    |a| ≤ s := by
  nlinarith [sq_abs a,abs_nonneg a,sq_nonneg (s-d)]

end Inside533.Meter

#print axioms Inside533.Meter.typeBlock
#print axioms Inside533.Meter.leftovers
#print axioms Inside533.Meter.ranked
#print axioms Inside533.Meter.cut
#print axioms Inside533.Meter.echo54
#print axioms Inside533.Meter.echo38
#print axioms Inside533.Meter.charge
#print axioms Inside533.Meter.protocol
#print axioms Inside533.Meter.serial26
#print axioms Inside533.Meter.serial10
#print axioms Inside533.Meter.firstbit
