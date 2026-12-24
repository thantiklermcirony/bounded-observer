import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Complex Real
namespace Current

-- Remove i and write the operator statement in an arbitrary ring.
theorem sector {R : Type} [Ring R] (A Z p n : R)
    (factor : Z=2*(p-n)) (conserved : A*n=n*A) :
    A*Z-Z*A=2*(A*p-p*A) := by
  rw [factor]
  calc
    _ = 2*(A*p-p*A) - 2*(A*n-n*A) := by noncomm_ring
    _ = _ := by rw [conserved, sub_self, mul_zero, sub_zero]

theorem total {R : Type} [Ring R] (H A p : R)
    (rest : (H-2*A)*p=p*(H-2*A)) :
    H*p-p*H=2*(A*p-p*A) := by
  calc
    _ = (H-2*A)*p-p*(H-2*A)+2*(A*p-p*A) := by noncomm_ring
    _ = _ := by rw [rest, sub_self, zero_add]

theorem ward {R : Type} [Ring R] (H A Z p n : R)
    (factor : Z=2*(p-n)) (conserved : A*n=n*A)
    (rest : (H-2*A)*p=p*(H-2*A)) : A*Z-Z*A=H*p-p*H := by
  rw [sector A Z p n factor conserved, total H A p rest]

theorem leftResponse (h g : ℂ) :
    -I*g*((1:ℂ)-(-1))*(h/2)/2= -I*g*h/2 := by ring

-- l and r are the differential responses of the two shares to the left dial.
theorem halfDerivative (l r t c : ℂ) (nc : c≠0)
    (period : c*l-c*r=0) (sum : l+r=t) : l=t/2 ∧ r=t/2 := by
  have h := mul_left_cancel₀ nc (sub_eq_zero.mp period)
  constructor <;> rw [←sum,h] <;> ring

theorem calibrated (l r h q c g : ℂ) (hc : c≠0) (hh : h≠0)
    (period : c*l-c*r=0) (sum : l+r= -I*q*h)
    (own : l= -I*g*h/2) : g=q := by
  have half := (halfDerivative l r _ c hc period sum).1
  apply mul_right_cancel₀ hh
  apply mul_left_cancel₀ (neg_ne_zero.mpr Complex.I_ne_zero)
  linear_combination 2*half-2*own

theorem localOnly (l h q g : ℂ) (hh : h≠0)
    (sum : l= -I*q*h) (own : l= -I*g*h/2) : g=2*q := by
  apply mul_right_cancel₀ hh
  apply mul_left_cancel₀ (neg_ne_zero.mpr Complex.I_ne_zero)
  linear_combination 2*sum-2*own

theorem invisibleShift (l r u : ℂ) : (l+u)+(r-u)=l+r := by ring

-- Rectangle difference excludes any sum of two independent functions of one dial.
theorem additiveRectangle (a b c d : ℂ) :
    (a+c)-(a+d)-(b+c)+(b+d)=0 := by ring

theorem forbiddenRectangle (h : ℂ) (nonzero : h≠0) :
    h-(-h)-(-h)+h≠0 := by
  intro eq
  apply nonzero
  linear_combination eq/4

theorem sumAndDifference (g r x y : ℝ) :
    g*x-r*y=((g+r)*(x-y)+(g-r)*(x+y))/2 ∧
    r*x-g*y=((g+r)*(x-y)-(g-r)*(x+y))/2 := by
  constructor <;> ring

theorem uniformUnique (g r q : ℝ) (first : g+r=2*q)
    (common : (g-r)^2=0) : g=q ∧ r=q := by
  have eq : g=r := sub_eq_zero.mp (sq_eq_zero_iff.mp common)
  constructor <;> linarith

-- k is the norm of the signed output for the balanced projector.
theorem balanced (g : ℂ) :
    ((-1:ℂ)/2)^2 + (I*g/2)*(-I*g/2)=(1+g^2)/4 := by
  calc
    _ = (1-I^2*g^2)/4 := by ring
    _ = _ := by rw [Complex.I_sq];ring

theorem rangeCut (g k : ℝ) (radius : 4*k^2=1+g^2)
    (bound : 4*k^2<5) : g^2<4 := by linarith

theorem winding (g : ℝ) (closed : Real.cos (g*(2*π))=1) :
    ∃ n : ℤ, (n:ℝ)=g := by
  obtain ⟨n,hn⟩ := (Real.cos_eq_one_iff _).mp closed
  exact ⟨n, mul_right_cancel₀ Real.two_pi_pos.ne' hn⟩

theorem compactSelection (g k : ℝ) (closed : Real.cos (g*(2*π))=1)
    (signal : g≠0) (radius : 4*k^2=1+g^2) (bound : 4*k^2<5) :
    g=1 ∨ g= -1 := by
  obtain ⟨n,hn⟩ := winding g closed
  have cut := rangeCut g k radius bound
  have a : (-2:ℝ)<n := by nlinarith
  have b : (n:ℝ)<2 := by nlinarith
  have c : (n:ℝ)≠0 := hn.symm ▸ signal
  norm_cast at a b c
  rw [←hn]
  norm_cast
  omega

theorem normalized (g k : ℝ) (closed : Real.cos (g*(2*π))=1)
    (positive : 0<g) (radius : 4*k^2=1+g^2) (bound : 4*k^2<5) :
    g=1 := by
  exact (compactSelection g k closed positive.ne' radius bound).resolve_right (by linarith)

theorem nearInteger (g n x : ℝ) (drift : |x-g| ≤ 1/200)
    (turn : |x-n| ≤ 1/200) : |g-n| ≤ 1/100 := by
  rw [abs_le] at drift turn ⊢
  constructor <;> linarith

theorem noisySelection (g k : ℝ) (n : ℤ)
    (turn : |g-(n:ℝ)| ≤ 1/100) (signal : 1/100 < |g|)
    (radius : 4*k^2=1+g^2) (bound : |k| ≤ 21/20) :
    |g-1| ≤ 1/100 ∨ |g+1| ≤ 1/100 := by
  have nz : n≠0 := by
    intro hn
    rw [hn,Int.cast_zero,sub_zero] at turn
    exact (not_lt_of_ge turn) signal
  have h : 4*k^2 ≤ 441/100 := by
    have b := (abs_le.mp bound)
    nlinarith [mul_nonneg (sub_nonneg.mpr b.2) (sub_nonneg.mpr b.1)]
  have u := abs_le.mp turn
  have a : (-2:ℝ)<n := by nlinarith
  have b : (n:ℝ)<2 := by nlinarith
  norm_cast at a b
  have step : n=1 ∨ n= -1 := by omega
  rcases step with eq | eq
  · left
    simpa [eq] using turn
  · right
    simpa [eq, sub_neg_eq_add] using turn

-- A two-quarter-turn calibration. u+i*v is the second hop's unit multiplier.
theorem interferometer (u v : ℝ) (unit : u^2+v^2=1) :
    (u^2+(v-1)^2)/4 = (1-v)/2 := by
  linear_combination unit/4

theorem minimalSeparation (x : ℝ) (s : x^2=1/2) (pos : 0<x) :
    (1+x)/2 + 14/100 < 1 ∧ 0 < (1-x)/2 - 14/100 := by
  constructor <;> nlinarith


-- Conservation of total momentum still allows a change of the local n sectors.
theorem kineticRival (p q : ℝ) (ph : p=1+(-1)/2) (qh : q= -1+1/2) :
    p+(-p)=q+(-q) ∧ p^2=q^2 ∧ q-p= -1 := by
  rw [ph,qh]
  norm_num

theorem groupDerivative (F : ℝ → ℂ) (w : ℂ)
    (add : ∀ x y, F (x+y)=F x*F y) (start : HasDerivAt F w 0) (x : ℝ) :
    HasDerivAt F (w*F x) x := by
  have h := HasDerivAt.comp_sub_const x x
    (show HasDerivAt F w (x-x) by simpa using start)
  have e : (fun y : ℝ => F (y-x)*F x)=F := by
    funext y
    rw [←add, sub_add_cancel]
  have t := h.mul_const (F x)
  rw [e] at t
  exact t

theorem character (F : ℝ → ℂ) (w : ℂ)
    (add : ∀ x y, F (x+y)=F x*F y) (one : F 0=1) (start : HasDerivAt F w 0)
    (t : ℝ) : F t=Complex.exp (w*t) := by
  let G := fun x : ℝ => F x * Complex.exp (-(w*x))
  have dz : ∀ x, HasDerivAt G 0 x := by
    intro x
    have aux := (((hasDerivAt_id' (x:ℂ)).const_mul w).neg.cexp).comp_ofReal
    have u := (groupDerivative F w add start x).mul aux
    convert u using 1
    ring
  have same := is_const_of_deriv_eq_zero (fun x => (dz x).differentiableAt)
    (fun x => (dz x).deriv) t 0
  dsimp [G] at same
  rw [mul_zero,neg_zero,Complex.exp_zero,one,mul_one,Complex.exp_neg] at same
  exact (mul_inv_eq_one₀ (Complex.exp_ne_zero _)).mp same

theorem dialSelection (F : ℝ → ℂ) (g k : ℝ)
    (add : ∀ x y, F (x+y)=F x*F y) (one : F 0=1)
    (start : HasDerivAt F (-I*g) 0) (reset : F (2*π)=1)
    (detect : ∃ t, F t ≠ 1) (radius : 4*k^2=1+g^2) (bound : 4*k^2<5) :
    g=1 ∨ g= -1 := by
  have exactForm := character F (-I*g) add one start
  have signal : g≠0 := by
    obtain ⟨t,ht⟩ := detect
    intro hg
    apply ht
    simp [exactForm,hg]
  have closed : Real.cos (g*(2*π))=1 := by
    rw [exactForm] at reset
    have r := congrArg Complex.re reset
    simpa [Complex.exp_re, Complex.mul_re, Complex.mul_im] using r
  exact compactSelection g k closed signal radius bound


-- Normalized full hopping response measured at one edge. The derivative is
-- assembled from the two local shares. No exponential form is assumed.
theorem chargedSelection (F : ℝ → ℂ) (l r c : ℂ) (g k : ℝ)
    (hc : c≠0) (period : c*l-c*r=0) (own : l= -I*g/2)
    (start : HasDerivAt F (l+r) 0)
    (add : ∀ x y, F (x+y)=F x*F y) (one : F 0=1)
    (reset : F (2*π)=1) (detect : ∃ t, F t ≠ 1)
    (radius : 4*k^2=1+g^2) (bound : 4*k^2<5) :
    (g=1 ∨ g= -1) ∧ (∀ t : ℝ, F t=Complex.exp (-I*g*t)) := by
  have same := mul_left_cancel₀ hc (sub_eq_zero.mp period)
  have full : l+r= -I*g := by rw [←same,own]; ring
  rw [full] at start
  exact ⟨dialSelection F g k add one start reset detect radius bound,
    character F _ add one start⟩

#print axioms sector
#print axioms total
#print axioms ward
#print axioms leftResponse
#print axioms halfDerivative
#print axioms calibrated
#print axioms localOnly
#print axioms invisibleShift
#print axioms additiveRectangle
#print axioms forbiddenRectangle
#print axioms sumAndDifference
#print axioms uniformUnique
#print axioms balanced
#print axioms rangeCut
#print axioms winding
#print axioms compactSelection
#print axioms normalized
#print axioms nearInteger
#print axioms noisySelection
#print axioms interferometer
#print axioms minimalSeparation
#print axioms kineticRival
#print axioms groupDerivative
#print axioms character
#print axioms dialSelection
#print axioms chargedSelection
end Current
