import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.NormNum
import Mathlib.LinearAlgebra.Span.Basic

namespace Web223

open Polynomial

-- A degree-positive factor of a monomial has a zero at the origin.
theorem mono_factor {K : Type*} [Field K] (p : K[X])
    (nz : p.coeff 0 ≠ 0) (n : ℕ) (q : K[X]) (h : p*q = X^n) :
    p.natDegree = 0 := by
  induction n generalizing q with
  | zero =>
    rw [pow_zero] at h
    have hp : p ≠ 0 := by
      intro e
      rw [e,zero_mul] at h
      exact zero_ne_one h
    have hq : q ≠ 0 := by
      intro e
      rw [e,mul_zero] at h
      exact zero_ne_one h
    have d := congrArg Polynomial.natDegree h
    rw [natDegree_mul hp hq, natDegree_one] at d
    omega
  | succ n ih =>
    have hdiv : X ∣ p*q := by rw [h,pow_succ]; exact dvd_mul_left _ _
    have hq : X ∣ q := ((prime_X.dvd_or_dvd hdiv)).resolve_left
      (fun e => nz (X_dvd_iff.mp e))
    obtain ⟨r,hr⟩ := hq
    rw [hr, ← mul_assoc, mul_comm p X, mul_assoc, pow_succ'] at h
    exact ih r (mul_left_cancel₀ X_ne_zero h)

-- p is a single nonconstant coordinate multiplied by z. q collects the other three.
theorem no_product {K : Type*} [Field K] {ι : Type*} [Fintype ι]
    (nodes : ι → K) (sep : Function.Injective nodes)
    (count : 8 < Fintype.card ι)
    (p q : K[X]) (hp : p.natDegree ≤ 2) (hq : q.natDegree ≤ 6)
    (first : p.coeff 0 ≠ 0) (last : p.coeff 2 ≠ 0)
    (rows : ∀ i, p.eval (nodes i) * q.eval (nodes i) = (nodes i)^4) : False := by
  have bound : (p*q).natDegree ≤ 8 := natDegree_mul_le_of_le hp hq
  have iden : p*q = X^4 := by
    apply eq_of_natDegree_lt_card_of_eval_eq _ _ sep
    · intro i
      simpa only [eval_mul, eval_pow, eval_X] using rows i
    · rw [natDegree_X_pow]
      omega
  apply last
  exact coeff_eq_zero_of_natDegree_lt (by rw [mono_factor p first 4 q iden]; decide)

-- Seven two-particle totals imply the needed recurrence in any scalar ledger.
theorem triangle_add (a b c d e f g h i u v w : ℝ)
    (ab : a-b=u) (bc : b-c=v) (de : d-e=a-c) (ef : e-f=u)
    (gh : g-h=d-f) (hi : h-i=v) (gi : g-i=w) :
    2*u+2*v=w := by linarith

theorem angular_rank (a b c d : ℝ)
    (xy : -2*a+4*b=0) (xz : a-c=0) (yz : -b+c=0) (last : d=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  refine ⟨?_,?_,?_,last⟩ <;> linarith

theorem error_bound :
    10 * ((2/(1/2))^4 * (3/2) * 4 * (2+3*(6/1000000))^3 * (6/1000000))^2
      < (((1:ℝ)-(3/5)^2)^2)^2 := by norm_num

theorem disjoint :
    (21/5:ℝ)^4 * (1011/989)^2 < (1764/5) * (989/1011)^2 := by norm_num

theorem determinant_gap (x y d : ℝ) (hx : 0 < x) (hd : 0 < d)
    (h1 : y=d*x) (h2 : x=d*y) : d=1 := by
  have e : (d-1)*((d+1)*x) = 0 := by rw [h1] at h2; nlinarith
  have nz : (d+1)*x ≠ 0 := ne_of_gt (mul_pos (by linarith) hx)
  linarith [(mul_eq_zero.mp e).resolve_right nz]

theorem unequal_count (m n shift : ℝ) (diff : m ≠ n)
    (h : m*shift=n*shift) : shift=0 := by
  exact (mul_eq_zero.mp (show (m-n)*shift=0 by linarith)).resolve_left (sub_ne_zero.mpr diff)

-- Equality on a single transfer under all comparison words propagates to the full span.
theorem linked {G V : Type*} [Mul G] [AddCommGroup V] [Module ℝ V]
    (L M : G → (V →ₗ[ℝ] V)) (w : V)
    (lawL : ∀ a b, L (a*b) w = L a (L b w))
    (lawM : ∀ a b, M (a*b) w = M a (M b w))
    (transfer : ∀ g, L g w = M g w)
    (full : Submodule.span ℝ (Set.range (fun g => L g w)) = ⊤)
    (a : G) : L a = M a := by
  apply LinearMap.ext
  intro x
  have hx : x ∈ Submodule.span ℝ (Set.range (fun g => L g w)) := by rw [full]; trivial
  induction hx using Submodule.span_induction with
  | mem x he =>
    obtain ⟨b,rfl⟩ := he
    change L a (L b w) = M a (L b w)
    rw [← lawL, transfer (a*b), lawM, transfer b]
  | zero => simp
  | add x y _ _ h k => simp only [map_add,h,k]
  | smul r x _ h => simp only [map_smul,h]

theorem orbit_width (a b c : ℝ) (unit : a^2+b^2+c^2=1) :
    (a+b)^2 - 1 - (a^2*b^2+b^2*c^2+c^2*a^2) =
    (a*b-c^2)*(2-a*b-c^2) := by
  nlinarith [congrArg (fun t : ℝ => t*c^2) unit]

theorem case_width (w q r : ℝ) (g : 1 ≤ w) (hi : w ≤ r)
    (gap : q ≤ w^2-1) : q ≤ (w-1)*(1+r) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr g) (sub_nonneg.mpr hi)]

theorem signed_amount (x y z : ℝ) :
    (x+y+z)^3 + (x-y-z)^3 + (-x+y-z)^3 + (-x-y+z)^3 = 24*x*y*z := by
  ring

theorem tangency (ab ba ap bp pa pb : ℝ) (hn : ab ≠ 0) (hm : ba ≠ 0)
    (loop : ab*bp*pa = ba*ap*pb) : (bp/ba)*pa = (ap/ab)*pb := by
  field_simp
  linarith

theorem support (h : ℝ → ℝ)
    (hs : ∀ r s, 1 ≤ r → 1 ≤ s → h (r*s)-h r=r*(h s-h 1))
    (x : ℝ) (hx : 1 ≤ x) : h x=h 1+(x-1)*(h 2-h 1) := by
  have p := hs 2 x (by norm_num) hx
  rw [mul_comm] at p
  linarith [hs x 2 hx (by norm_num)]

end Web223

#print axioms Web223.mono_factor
#print axioms Web223.no_product
#print axioms Web223.triangle_add
#print axioms Web223.angular_rank
#print axioms Web223.error_bound
#print axioms Web223.disjoint
#print axioms Web223.determinant_gap
#print axioms Web223.unequal_count
#print axioms Web223.linked
#print axioms Web223.orbit_width
#print axioms Web223.case_width
#print axioms Web223.signed_amount
#print axioms Web223.tangency
#print axioms Web223.support
