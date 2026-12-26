import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.NormNum

namespace Rulers226
open Polynomial

-- Evaluate an ordinary quartic. The zero polynomial is allowed.
noncomputable def q4 (a b c d e : ℝ) : ℝ[X] :=
  C a + C b * X + C c * X^2 + C d * X^3 + C e * X^4

theorem eval4 (a b c d e x : ℝ) :
    (q4 a b c d e).eval x = a+b*x+c*x^2+d*x^3+e*x^4 := by
  simp [q4]

theorem degree4 (a b c d e : ℝ) : (q4 a b c d e).natDegree ≤ 4 := by
  unfold q4
  compute_degree

theorem five {ι : Type*} [Fintype ι] (v : ι → ℝ)
    (hv : Function.Injective v) (hc : 4 < Fintype.card ι)
    (a b c d e : ℝ)
    (h : ∀ j, a+b*v j+c*(v j)^2+d*(v j)^3+e*(v j)^4 = 0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 ∧ e=0 := by
  have p : q4 a b c d e = 0 := by
    apply eq_of_natDegree_lt_card_of_eval_eq _ _ hv
    · intro j
      rw [eval4,h,eval_zero]
    · have bound := degree4 a b c d e
      rw [natDegree_zero]; omega
  have hz (x : ℝ) : a+b*x+c*x^2+d*x^3+e*x^4 = 0 := by
    rw [← eval4,p,eval_zero]
  have e0 := hz 0
  have e1 := hz 1
  have e2 := hz (-1)
  have e3 := hz 2
  have e4 := hz (-2)
  norm_num at e0 e1 e2 e3 e4
  refine ⟨e0, ?_, ?_, ?_, ?_⟩ <;> linarith only [e0,e1,e2,e3,e4]

-- Joint §2 after clearing the warped-scale transformation.
theorem warped_obstruction {ι : Type*} [Fintype ι] (z : ι → ℝ)
    (hz : Function.Injective z) (hc : 4 < Fintype.card ι)
    (p q l c m : ℝ) (hp : p ≠ 0) (hq : q ≠ 0)
    (constantRate : ∀ j, p*z j*(l*p*(z j)^2+3*l*q*z j+2*q*c) =
      m*(p*z j+q)^3) : m=0 ∧ l=0 ∧ c=0 := by
  have h := five z hz hc (-(m*q^3)) (2*p*q*c-3*m*p*q^2)
    (3*l*p*q-3*m*p^2*q) (l*p^2-m*p^3) 0 (by
      intro j
      linarith only [constantRate j])
  obtain ⟨ha,hb,_,hd,_⟩ := h
  have hm := (mul_eq_zero.mp (neg_eq_zero.mp ha)).resolve_right (pow_ne_zero 3 hq)
  subst m
  simp only [zero_mul,mul_zero,sub_zero] at hb hd
  exact ⟨rfl, (mul_eq_zero.mp hd).resolve_right (pow_ne_zero 2 hp),
    (mul_eq_zero.mp hb).resolve_left (by exact mul_ne_zero (mul_ne_zero (by norm_num) hp) hq)⟩

-- Joint §3. D = L - 4 * Lambda. The nonzero hypotheses use rank two.
theorem parallel_null_reduction {ι : Type*} [Fintype ι] (u : ι → ℝ)
    (hu : Function.Injective u) (hc : 4 < Fintype.card ι)
    (k d c z l : ℝ) (hk : k ≠ 0) (hd : d ≠ 0)
    (contracted : ∀ j, k*(c*u j+z) = d*(-l*u j/3+c)*(u j)^3) :
    c=0 ∧ z=0 ∧ l=0 := by
  obtain ⟨ha,hb,_,_,he⟩ := five u hu hc (k*z) (k*c) 0 (-(d*c)) (d*l/3)
    (by intro j; linarith only [contracted j])
  exact ⟨(mul_eq_zero.mp hb).resolve_left hk, (mul_eq_zero.mp ha).resolve_left hk,
    (mul_eq_zero.mp (show d*l=0 by linarith only [he])).resolve_left hd⟩

-- Scale §4. Differentiating a square factor at its annihilating ray.
theorem square_factor (A B C₁ D : ℝ) :
    let a := A^2*C₁
    let b := A^2*D + 2*A*B*C₁
    let c := B^2*C₁ + 2*A*B*D
    let d := B^2*D
    3*a*B^2 - 2*b*A*B + c*A^2=0 ∧ b*B^2 - 2*c*A*B + 3*d*A^2=0 := by
  dsimp
  constructor <;> ring

-- In a true metric chart the constant coefficients are (0,1,0,0).
-- The two quartic derivative conditions pin every other coefficient.
theorem quartic_rigidity {ι : Type*} [Fintype ι] (t : ι → ℝ)
    (ht : Function.Injective t) (hc : 4 < Fintype.card ι)
    (a b c d e f g h : ℝ)
    (derivatives : ∀ i,
      let z := t i
      let A := a*z+b*z^2
      let B := 1+c*z+d*z^2
      let C₁ := e*z+f*z^2
      let D := g*z+h*z^2
      3*A*z^2-2*B*z+C₁=0 ∧ B*z^2-2*C₁*z+3*D=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 ∧ e=2 ∧ f=0 ∧ g=0 ∧ h=1 := by
  obtain ⟨_,p,q,r,s⟩ := five t ht hc 0 (e-2) (f-2*c) (3*a-2*d) (3*b)
    (by intro i; have hx := (derivatives i).1; linarith only [hx])
  obtain ⟨_,u,v,w,y⟩ := five t ht hc 0 (3*g) (1-2*e+3*h) (c-2*f) d
    (by intro i; have hy := (derivatives i).2; linarith only [hy])
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith only [p,q,r,s,u,v,w,y]

theorem flat_invariants (R L Z : ℝ)
    (h : ∀ t : ℝ, R*(1+t*R)^2-3*t*(1+t*R)*L+3*t^2*Z/2=R*(1+t*R)^2) :
    L=0 ∧ Z=0 := by
  have hl : L = 0 := by linarith only [h 1,h (-1)]
  subst L
  exact ⟨rfl,by linarith only [h 1]⟩

theorem four_example (x i j k : ℝ) (hx : x-i ≠ 0) :
    let z := (x-i)*(x-j)*(x-k)/6
    let l := ((x-j)*(x-k)+(x-i)*(x-k)+(x-i)*(x-j))/12
    x-3*l/(x-i)+3*z/(2*(x-i)^2)=x/2+(j+k)/4 := by
  dsimp
  field_simp
  ring

theorem refit (x i t m b : ℝ) (hi : -i/2-t ≠ 0) :
    let n := (m/2-t*b)/(-i/2-t)
    n*(x-i)+2*(b-n)*(x/2+t)=m+b*x := by
  dsimp
  have hn := div_mul_cancel₀ (m/2-t*b) hi
  linarith only [hn]

theorem two_wave_refits (m b s : ℝ) :
    let r := 1-8*s
    m+b*r=8*m*s+(b+m)*r ∧ m+b*r=(8*m/9)*(1+s)+(b+m/9)*r := by
  dsimp
  constructor <;> ring

theorem mixed_rejected (u : ℝ) :
    -6/(1+u^2)^2 < 0 := by
  have h : 0 < 1+u^2 := by linarith [sq_nonneg u]
  exact div_neg_of_neg_of_pos (by norm_num) (pow_pos h 2)


-- Two row values plus a measured directional log derivative.
theorem one_event (u v du dv a b x y beta : ℝ)
    (h : u*dv-v*du ≠ 0)
    (s : a*u+b*v=1) (ds : a*du+b*dv=2*beta)
    (t : x*u+y*v=1) (dt : x*du+y*dv=2*beta) : a=x ∧ b=y := by
  have d1 : (a-x)*(u*dv-v*du)=0 := by
    linarith only [congrArg (fun z => z*dv) (s.trans t.symm),
      congrArg (fun z => z*v) (ds.trans dt.symm)]
  have d2 : (b-y)*(u*dv-v*du)=0 := by
    linarith only [congrArg (fun z => z*du) (s.trans t.symm),
      congrArg (fun z => z*u) (ds.trans dt.symm)]
  exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp d1).resolve_right h),
         sub_eq_zero.mp ((mul_eq_zero.mp d2).resolve_right h)⟩

theorem common_force (j l b d : ℝ) (hj : j ≠ 0)
    (h : l=b*j) (h' : l=d*j) : b=d :=
  mul_right_cancel₀ hj (h.symm.trans h')

theorem critical_degree (n k : ℕ) (hn : 3 ≤ n) (hk : 2 ≤ k)
    (h : (n-2)*(k-1)=4) :
    (n=3 ∧ k=5) ∨ (n=4 ∧ k=3) ∨ (n=6 ∧ k=2) := by
  have upper : n-2 ≤ 4 := calc
    n-2 = (n-2)*1 := by simp
    _ ≤ (n-2)*(k-1) := Nat.mul_le_mul_left _ (by omega)
    _ = 4 := h
  have w : n-2=1 ∨ n-2=2 ∨ n-2=3 ∨ n-2=4 := by omega
  rcases w with a|a|a|a <;> rw [a] at h <;> omega

theorem opposite_cancel (f b z p q : ℝ) (hz : z ≠ 0)
    (e1 : p=f+z*b) (e2 : q=f-z*b) : (p-q)/(2*z)=b := by
  rw [e1,e2]
  field_simp
  ring

-- Carrier §§4–5. Any nonzero odd-degree factor defeats the square.
theorem odd_times_square (s f h : ℝ[X]) (hs : s ≠ 0) (hh : h ≠ 0)
    (odd : ∃ k : ℕ, s.natDegree=2*k+1) : s * f^2 ≠ h^2 := by
  rintro eqn
  have hf : f ≠ 0 := by
    intro zero
    rw [zero,zero_pow (by decide : 2 ≠ 0),mul_zero] at eqn
    exact (pow_ne_zero 2 hh) eqn.symm
  obtain ⟨k,hk⟩ := odd
  have hdeg := congrArg natDegree eqn
  rw [natDegree_mul hs (pow_ne_zero 2 hf),natDegree_pow,natDegree_pow,hk] at hdeg
  omega

theorem cubic_stream (s f h : ℝ[X]) (hs : s.natDegree=3) (hh : h ≠ 0) :
    s * f^2 ≠ h^2 := by
  apply odd_times_square _ _ _ _ hh ⟨1,hs⟩
  intro e
  simp [e] at hs

theorem affine_stream (s f h : ℝ[X]) (hs : s.natDegree=1) (hh : h ≠ 0) :
    s * f^2 ≠ h^2 := by
  apply odd_times_square _ _ _ _ hh ⟨0,hs⟩
  intro e
  simp [e] at hs

theorem dust_refit (m b s : ℝ) :
    m+b*(3-s)=m/3*s+(b+m/3)*(3-s) := by ring

theorem derivative_cancellation (s y : ℝ) (hs : s ≠ 0) :
    -3*(3*y^2/2)/s+3*(3*s*y^2)/(2*s^2)=0 := by
  field_simp
  ring

theorem three_event_gap (l c : ℝ) :
    let r₁ := 11/4 - (l - 5*c/2)
    let r₂ := 2 - (4*l - 2*c)
    let r₃ := -1 - (16*l - 5*c/2);
    -44*r₁+75*r₂-16*r₃=45 := by
  dsimp
  ring

theorem residual_bound (r s t e : ℝ)
    (h : -44*r+75*s-16*t=45)
    (hr : |r| ≤ e) (hs : |s| ≤ e) (ht : |t| ≤ e) :
    1/3 ≤ e := by
  linarith only [h,(abs_le.mp hr).1,(abs_le.mp hs).2,(abs_le.mp ht).1]

theorem attained_bound :
    let l : ℝ := -1/4
    let c : ℝ := -4/3
    11/4 - (l - 5*c/2) = -1/3 ∧ 2-(4*l-2*c)=1/3 ∧
      -1-(16*l-5*c/2)=-1/3 := by
  norm_num


-- Dimension §3. The cap on the exponent holds over arbitrary real
-- polynomials of the specified degree after deriving the stream identity.
theorem dimension_cap (s f h : ℝ[X]) (n : ℕ) (hn : 4 ≤ n)
    (hs : s.natDegree=n-1) (hh : h.natDegree=n-1)
    (idn : s^(n-3)*f^2=h^2) : n=5 ∧ f.natDegree=0 := by
  have sn : s ≠ 0 := by
    intro e
    rw [e,natDegree_zero] at hs
    omega
  have gn : h ≠ 0 := by
    intro e
    rw [e,natDegree_zero] at hh
    omega
  have fn : f ≠ 0 := by
    intro e
    rw [e,zero_pow (by decide : 2 ≠ 0),mul_zero] at idn
    exact (pow_ne_zero 2 gn) idn.symm
  have hd := congrArg natDegree idn
  rw [natDegree_mul (pow_ne_zero _ sn) (pow_ne_zero _ fn),
    natDegree_pow,natDegree_pow,natDegree_pow,hs,hh] at hd
  have bound : n ≤ 5 := by
    by_contra! h
    have heavy : 3*(n-1) ≤ (n-3)*(n-1) := Nat.mul_le_mul_right _ (by omega)
    omega
  have cases : n=4 ∨ n=5 := by omega
  rcases cases with e | e <;> subst n <;> norm_num at hd <;> omega

theorem five_refit (m b s : ℝ) :
    m+b*(-20-4*s)=(96*b-5*m)*s+(5*b-m/4)*(-20*s-4) := by ring

theorem five_exchange (a h : ℝ) (ha : 0<a) (hh : 0<h)
    (law : h^2=1+1/a^4) :
    -a^2*h < 0 ∧ (-a^2*h)^2=1+a^4 := by
  constructor
  · exact mul_neg_of_neg_of_pos (neg_neg_of_pos (pow_pos ha 2)) hh
  · rw [mul_pow,law]
    field_simp
    ring

end Rulers226

#print axioms Rulers226.eval4
#print axioms Rulers226.degree4
#print axioms Rulers226.five
#print axioms Rulers226.warped_obstruction
#print axioms Rulers226.parallel_null_reduction
#print axioms Rulers226.square_factor
#print axioms Rulers226.quartic_rigidity
#print axioms Rulers226.flat_invariants
#print axioms Rulers226.four_example
#print axioms Rulers226.refit
#print axioms Rulers226.two_wave_refits
#print axioms Rulers226.mixed_rejected
#print axioms Rulers226.one_event
#print axioms Rulers226.common_force
#print axioms Rulers226.critical_degree
#print axioms Rulers226.opposite_cancel
#print axioms Rulers226.odd_times_square
#print axioms Rulers226.cubic_stream
#print axioms Rulers226.affine_stream
#print axioms Rulers226.dust_refit
#print axioms Rulers226.derivative_cancellation
#print axioms Rulers226.three_event_gap
#print axioms Rulers226.residual_bound
#print axioms Rulers226.attained_bound
#print axioms Rulers226.dimension_cap
#print axioms Rulers226.five_refit
#print axioms Rulers226.five_exchange
