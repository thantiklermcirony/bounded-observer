import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Logic.Function.Iterate

namespace Balance222

-- A telescoping bound for the dyadic loss of a spectral component.
noncomputable def bank (x : ℝ) := 6*x/(1+x)

theorem one_loss (x : ℝ) (hx : 0 ≤ x) :
    min 1 (x^2) + bank (2*x)/2 ≤ bank x := by
  have bound : min 1 (x^2) * ((1+x)*(1+2*x)) ≤ 6*x^2 := by
    rcases le_total x 1 with h | h
    · rw [min_eq_right (by nlinarith : x^2 ≤ 1)]
      have p : (1+x)*(1+2*x) ≤ 6 := by nlinarith
      nlinarith [mul_le_mul_of_nonneg_left p (sq_nonneg x)]
    · rw [min_eq_left (by nlinarith : 1 ≤ x^2)]
      nlinarith
  have pos : 0 < 1+x := by positivity
  have pos' : 0 < 1+2*x := by positivity
  unfold bank
  field_simp
  nlinarith

noncomputable def cuts : ℕ → ℝ → ℝ
  | 0, _ => 0
  | n+1, x => min 1 (x^2) + cuts n (2*x)/2

theorem dyadic (n : ℕ) (x : ℝ) (hx : 0 ≤ x) :
    cuts n x ≤ bank x := by
  induction n generalizing x with
  | zero =>
    rw [cuts, bank]
    positivity
  | succ n ih =>
    rw [cuts]
    linarith [ih (2*x) (by positivity), one_loss x hx]

theorem loss_total (n : ℕ) (x : ℝ) (hx : 0 ≤ x) : cuts n x ≤ 6*x := by
  refine le_trans (dyadic n x hx) ?_
  unfold bank
  rw [div_le_iff₀ (by positivity : 0 < 1+x)]
  nlinarith

-- A projected path never pays cross terms between kept error and discarded state.
theorem accumulate (d z : ℕ → ℝ) (n : ℕ) (init : d 0 = 0)
    (step : ∀ j, d (j+1)^2 ≤ d j^2 + (z (j+1)-z j)) :
    d n^2 ≤ z n - z 0 := by
  induction n with
  | zero => simp [init]
  | succ n ih => linarith [step n]

theorem forced (a e : ℕ → ℝ) (n : ℕ)
    (init : a 0 = 0)
    (step : ∀ j, a (j+1) ≤ a j + 2*(e (j+1)-e j)) :
    a n ≤ 2*(e n-e 0) := by
  induction n with
  | zero => simp [init]
  | succ n ih => linarith [step n]

theorem decision (L t : ℝ) (hL : 0 ≤ L) (small : L ≤ 1)
    (cost : t ≤ 2*L*(2+2*L) + 4*L + 6*L) : t ≤ 18*L := by nlinarith

theorem resonance (u v : ℝ) (gain : u ≥ v/6-18*v/512) (hv : 0 ≤ v) :
    u/2 ≥ v/24 := by linarith

-- Different translations of a co-aged reference.
theorem cancel {α : Type} (J U : α → α) (x : α)
    (comm : ∀ v, U (J v) = J (U v)) (inv : ∀ v, J (J v) = v) :
    J (U (J x)) = U x := by rw [comm, inv]

theorem cost_scale (z : ℝ) (hz : 0 ≤ z) (ht : z ≤ 1) :
    z + (z + 6*z^2)*(1+z+z^2) ≤ 22*z := by
  have h : z + 6*z^2 ≤ 7*z := by nlinarith
  have h' : 1+z+z^2 ≤ 3 := by nlinarith
  nlinarith [mul_le_mul h h' (by positivity) (by positivity)]

-- Extract the pointwise parameters in the patch identity.
theorem tangent (F y u l c : ℝ) (sc : y = 1+l+c*F)
    (cross : y*u+l*F = 2*(1+l)*F + c*F^2) :
    (1+y)*F = y*u := by nlinarith [congrArg (fun r : ℝ => r*F) sc]

theorem recover (u h b : ℝ) :
    (h+u*b) - (2*b)*u/2 = h := by ring

theorem sign (a C J Q c : ℝ) (hq : Q ≠ 0)
    (third : C+3*a*Q = 0) (fourth : J+4*a*C+3*c*Q^2 = 0) :
    c = 4*C^2/(9*Q^3)-J/(3*Q^2) := by
  field_simp
  nlinarith [congrArg (fun t : ℝ => 4*C*t) third,
             congrArg (fun t : ℝ => 3*Q*t) fourth]

-- Two distinct nonzero settings, after fixing a third as origin.
theorem three (s a b v w : ℝ) (diff : v ≠ w)
    (hv : b-s*a = (1-s)*v/2) (hw : b-s*a = (1-s)*w/2) :
    s=1 ∧ b=a := by
  have h : (1-s)*(v-w) = 0 := by linarith
  have hs : s=1 := by
    have := (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr diff)
    linarith
  rw [hs] at hv
  exact ⟨hs,by linarith⟩

-- A pair of nonempty slices doubles the minimum support.
theorem corners (f : ℕ → ℕ) (n : ℕ) (base : 1 ≤ f 0)
    (step : ∀ j, 2*f j ≤ f (j+1)) : 2^n ≤ f n := by
  induction n with
  | zero => simpa using base
  | succ n ih =>
    rw [pow_succ, mul_comm]
    exact le_trans (Nat.mul_le_mul_left 2 ih) (step n)

-- Recoil book-keeping in an arbitrary coordinate.
theorem momentum (x a p q r u v w : ℝ) (sum : u+v+w=1) :
    (x+a)+(p-u*a)+(q-v*a)+(r-w*a)=x+p+q+r := by
  nlinarith [congrArg (fun t : ℝ => t*a) sum]

theorem two_recoils (u v : ℝ) (sum : u+v=1) :
    1/4 ≤ u^3 + v^3 := by
  rw [show v=1-u by linarith]
  nlinarith [sq_nonneg (u-1/2)]

theorem signed (t g : ℝ) (root : t^3=2) (scale : (2-t)*g=1) :
    g+g+(1-2*g)=1 ∧ g^3+g^3+(1-2*g)^3=0 := by
  constructor
  · ring
  · rw [show 1-2*g= -(t*g) by linarith, neg_pow, mul_pow, root]
    ring

theorem retained (A C a u v w : ℝ) (sum : u+v+w=1) :
    (A*a+C*a^3)-(A*(u*a)+C*(u*a)^3)-(A*(v*a)+C*(v*a)^3)
       -(A*(w*a)+C*(w*a)^3) = (1-(u^3+v^3+w^3))*C*a^3 := by
  nlinarith [congrArg (fun t : ℝ => A*a*t) sum]

theorem halves (A C a : ℝ) :
    (A*a+C*a^3)-2*(A*(a/2)+C*(a/2)^3) = (3/4)*C*a^3 := by ring

end Balance222

#print axioms Balance222.one_loss
#print axioms Balance222.dyadic
#print axioms Balance222.loss_total
#print axioms Balance222.accumulate
#print axioms Balance222.forced
#print axioms Balance222.decision
#print axioms Balance222.resonance
#print axioms Balance222.cancel
#print axioms Balance222.cost_scale
#print axioms Balance222.tangent
#print axioms Balance222.recover
#print axioms Balance222.sign
#print axioms Balance222.three
#print axioms Balance222.corners
#print axioms Balance222.momentum
#print axioms Balance222.two_recoils
#print axioms Balance222.signed
#print axioms Balance222.retained
#print axioms Balance222.halves
