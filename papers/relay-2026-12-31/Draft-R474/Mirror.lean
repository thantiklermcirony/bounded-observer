import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! Transfer words, a scalar consequence of the trace recurrence,
and the stability estimates used to certify finite recorded probabilities. -/
namespace Mirror474

section
variable {R : Type*} [Ring R]

theorem gap_sign (a : R) (h : a*a = -1) (x : R) :
    a*a*x*(a*a)=x := by rw [h]; noncomm_ring

theorem mirror_left (a p : R) (ha : a*a = -1) (hp : p*p*p = -1) :
    (p*p*a)*(a*p) = 1 := by
  calc
    _ = p*p*(a*a)*p := by noncomm_ring
    _ = _ := by rw [ha,mul_neg_one,neg_mul,hp,neg_neg]

theorem mirror_right (a p : R) (ha : a*a = -1) (hp : p*p*p = -1) :
    (a*p)*(p*p*a) = 1 := by
  calc
    _ = a*(p*p*p)*a := by noncomm_ring
    _ = _ := by rw [hp,mul_neg_one,neg_mul,ha,neg_neg]

theorem repeated_cancel (w y : R) (hy : y*w=1) (n : ℕ) :
    y^n*w^n=1 := by
  induction n with
  | zero => simp
  | succ n h =>
    rw [pow_succ,pow_succ',mul_assoc,← mul_assoc y w,hy,one_mul,h]

theorem matched (a p : R) (ha : a*a = -1) (hp : p*p*p = -1) (n : ℕ) :
    (p*p*a)^n*(p*p*(a*a*p*(a*a)))*(a*p)^n = -1 := by
  rw [gap_sign a ha,hp,mul_neg_one,neg_mul,repeated_cancel _ _ (mirror_left a p ha hp)]

theorem flip_first_hop (x p m : R) (h : p*x=x*m) (zero : m*p=0) :
    (x*p)*(x*p)=0 := by
  calc
    _ = x*(p*x)*p := by noncomm_ring
    _ = x*x*(m*p) := by rw [h]; noncomm_ring
    _ = 0 := by rw [zero,mul_zero]

theorem second_order (w z f : R) (unit : z*w=1) :
    (w+z)*(w*f) - f = w*(w*f) := by
  rw [add_mul,← mul_assoc z w,unit,one_mul,add_sub_cancel_right]

theorem conjugation (w v d : R) (n : ℕ) :
    (v^(n+1)*d*w^(n+1) - v^n*d*w^n) =
    v^n*(v*d*w-d)*w^n := by
  rw [pow_succ,pow_succ' w n]
  noncomm_ring

end

theorem growth (y : ℕ → ℝ) (t : ℝ) (h : 3 ≤ t)
    (i : y 0 = -t/4) (j : y 1 = -(25+21*t)/16)
    (r : ∀ n, 16*y (n+2) = 68*y (n+1) - 16*y n - 25)
    (n : ℕ) : y (n+1) ≤ 4*y n := by
  induction n with
  | zero => rw [i,show 0+1=1 by rfl,j]; linarith
  | succ n ih =>
    change y (n+2) ≤ 4*y (n+1)
    linarith [r n]

theorem gain (y : ℕ → ℝ) (j : y 1 ≤ -4)
    (h : ∀ n, y (n+1) ≤ 4*y n) (n : ℕ) :
    y (n+1) ≤ -(4:ℝ)^(n+1) := by
  induction n with
  | zero => simpa using j
  | succ n ih =>
    rw [pow_succ 4 (n+1)]
    linarith [h (n+1)]

theorem transmission (n : ℕ) (y : ℝ) (h : y ≤ -(4:ℝ)^n) :
    1/((13/8:ℝ)^2+y^2) < 1/(16:ℝ)^n := by
  have h' : (0:ℝ) ≤ 4^n := by positivity
  have h'' : (16:ℝ)^n=(4^n)^2 := by rw [← pow_mul,mul_comm,pow_mul];norm_num
  apply one_div_lt_one_div_of_lt (by positivity)
  rw [h'']
  nlinarith

theorem hilbert_budget (f g c : ℝ) (h : -(f^2+g^2)/2 ≤ c) :
    g^2 ≤ 2*(f^2+g^2+c) ∧ f^2+g^2 ≤ 2*(f^2+g^2+c) := by
  constructor <;> nlinarith [sq_nonneg f]

theorem next_budget (f g x : ℝ) (h : 2*x^2 ≤ (f+g)^2) :
    x^2 ≤ f^2+g^2 := by nlinarith [sq_nonneg (f-g)]

theorem drift (e : ℕ → ℝ) (δ : ℝ) (z : e 0 = 0)
    (step : ∀ i, e (i+1) ≤ e i + δ) (n : ℕ) : e n ≤ n*δ := by
  induction n with
  | zero => simp [z]
  | succ n ih =>
    rw [Nat.cast_succ,add_mul,one_mul]
    exact (step n).trans (add_le_add_left ih δ)

theorem guarded_mass (q l u err : ℝ) (eh : err ≤ l) (ql : l ≤ q+err)
    (pos : 0 < u) : (l-err)^2/u ≤ q^2/u := by
  apply div_le_div_of_nonneg_right _ pos.le
  nlinarith

theorem angular_error (q p t : ℝ) (pos : 0 < q) (posp : 0 < p)
    (one : p*p-5*q*q=1) (ht : t*t=5) (lower : 2 < t) :
    0 < p/q-t ∧ p/q-t < 1/(4*q*q) := by
  have i : t*q < p := by
    have a : t*q*(t*q) = 5*q*q := by linear_combination q*q*ht
    nlinarith
  have b : 4*q*q < q*(p+t*q) := by nlinarith [mul_lt_mul_of_pos_right lower pos]
  have c : (p/q-t)*(q*(p+t*q))=1 := by
    field_simp
    nlinarith [congrArg (fun x : ℝ => x*(q*q)) ht]
  have d : 0 < p/q-t := sub_pos.mpr ((lt_div_iff₀ pos).mpr i)
  refine ⟨d, (lt_div_iff₀ (by positivity)).mpr ?_⟩
  exact (mul_lt_mul_of_pos_left b d).trans_eq c

end Mirror474

#print axioms Mirror474.gap_sign
#print axioms Mirror474.mirror_left
#print axioms Mirror474.mirror_right
#print axioms Mirror474.repeated_cancel
#print axioms Mirror474.matched
#print axioms Mirror474.flip_first_hop
#print axioms Mirror474.second_order
#print axioms Mirror474.conjugation
#print axioms Mirror474.growth
#print axioms Mirror474.gain
#print axioms Mirror474.transmission
#print axioms Mirror474.hilbert_budget
#print axioms Mirror474.next_budget
#print axioms Mirror474.drift
#print axioms Mirror474.guarded_mass
#print axioms Mirror474.angular_error
