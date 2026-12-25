import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Finset
namespace InsideClock
set_option maxHeartbeats 3200000
set_option maxRecDepth 8000
abbrev Pos := Fin 7
abbrev Vec := Pos → ℤ

def seven {α : Type} (a b c d e f g : α) (i : Pos) : α :=
  match i.val with
  | 0 => a
  | 1 => b
  | 2 => c
  | 3 => d
  | 4 => e
  | 5 => f
  | _ => g

/- M is 4X in the diagonally rescaled position basis. -/
def M (v : Vec) : Vec :=
  (seven (11*v 0 - v 1) (-21*v 0 + 11*v 1 - v 2) (-40*v 1 + 14*v 2 - v 3) (-96*v 2 + 20*v 3 - v 4) (-96*v 3 + 14*v 4 - v 5) (-40*v 4 + 11*v 5 - v 6) (-21*v 5 + 11*v 6))

def v : Pos → Vec := (seven
    ((seven (1) (11) (100) (960) (9600) (42240) (80640)))
    ((seven (1) (7) (28) (0) (-2688) (-26880) (-80640)))
    ((seven (1) (3) (-12) (-192) (-1152) (11520) (80640)))
    ((seven (1) (-1) (-20) (0) (1920) (3840) (-80640)))
    ((seven (1) (-5) (4) (192) (384) (-19200) (80640)))
    ((seven (1) (-9) (60) (0) (-5760) (34560) (-80640)))
    ((seven (1) (-21) (420) (-6720) (40320) (-80640) (80640))))

def grid : Vec := (seven (0) (1) (2) (3) (4) (5) (8))
def parity : Vec := (seven (1) (-1) (1) (-1) (1) (-1) (1))

def weighted (f : Pos → ℤ) : ℤ :=
  21*f 0+120*f 1+280*f 2+336*f 3+210*f 4+56*f 5+f 6

theorem eigen : ∀ i k : Pos, M (v i) k = 4*grid i*v i k := by decide +kernel

theorem spectrum : ∀ i j : Pos, grid i = grid j → i = j := by decide +kernel

theorem endpoint : ∀ i : Pos, v i 0 = 1 ∧ v i 6 = 80640*parity i ∧
    parity i = (-1:ℤ)^(grid i).toNat := by decide +kernel

theorem initial : ∀ k : Pos, weighted (fun i => v i k) = if k = 0 then 1024 else 0 := by
  decide +kernel

theorem arrival : ∀ k : Pos, weighted (fun i => parity i*v i k) =
    if k = 6 then 1024*80640 else 0 := by decide +kernel

def twicePlus (i : Pos) := 5+2*grid i
def twiceMinus (i : Pos) := 16-2*grid i
def moment (f : Pos → ℤ) (n : ℕ) := weighted (fun i => (f i)^n)

theorem energyClasses : ∀ i : Pos, twicePlus i % 2 = 1 ∧ twiceMinus i % 2 = 0 ∧
    0 ≤ twiceMinus i ∧ 0 ≤ twicePlus i := by decide +kernel

theorem blind : ∀ n : Fin 5, moment twicePlus n.val = moment twiceMinus n.val := by
  decide +kernel

theorem fifth : moment twicePlus 5 - moment twiceMinus 5 = 315*512 := by
  decide +kernel

theorem tail {K : Type*} [CommRing K] (z : K) :
    21-120*z+280*z^2-336*z^3+210*z^4-56*z^5+z^8 =
    (1-z)^6*(z^2+6*z+21) := by ring


/- Integrate a pointwise support inequality against a finite spectral law.
   c,s are the unshifted real and imaginary parts, r the shifted real part. -/
theorem priceCertificate {ι : Type*} (S : Finset ι) (p x c s r : ι → ℝ)
    (C B ε : ℝ) (prob : ∀ i ∈ S, 0 ≤ p i)
    (point : ∀ i ∈ S, C*(1-c i) + B*s i - ε ≤ x i*(1-r i))
    (total : ∑ i ∈ S, p i = 1)
    (real0 : ∑ i ∈ S, p i*c i = 0)
    (imag0 : ∑ i ∈ S, p i*s i = 0)
    (real1 : ∑ i ∈ S, p i*x i*r i = 0) :
    C-ε ≤ ∑ i ∈ S, p i*x i := by
  have h : ∑ i ∈ S, ((C-ε)*p i - C*(p i*c i) + B*(p i*s i))
      ≤ ∑ i ∈ S, (p i*x i - p i*x i*r i) := by
    apply sum_le_sum
    intro i hi
    linear_combination (mul_le_mul_of_nonneg_left (point i hi) (prob i hi))
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum,
      sum_sub_distrib, total, real0, imag0, real1] at h
  simpa using h

theorem finiteSpread {ι : Type*} (S : Finset ι) (mass x : ι → ℝ)
    (nonneg : ∀ i ∈ S, 0 ≤ mass i) :
    (∑ i ∈ S, mass i*x i)^2 ≤ (∑ i ∈ S, mass i)*(∑ i ∈ S, mass i*x i^2) := by
  let m := ∑ i ∈ S, mass i
  let u := ∑ i ∈ S, mass i*x i
  let w := ∑ i ∈ S, mass i*x i^2
  have hm : 0 ≤ m := sum_nonneg nonneg
  rcases hm.eq_or_lt with h|h
  · have z := (sum_eq_zero_iff_of_nonneg nonneg).mp h.symm
    have hu : u = 0 := sum_eq_zero (fun i hi => by rw [z i hi, zero_mul])
    change u^2 ≤ m*w
    rw [hu, ← h]
    simp
  have H : 0 ≤ ∑ i ∈ S, (m^2*(mass i*x i^2) - (2*m*u)*(mass i*x i) + u^2*mass i) := by
    apply sum_nonneg
    intro i hi
    linear_combination (mul_nonneg (nonneg i hi) (sq_nonneg (m*x i-u)))
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum] at H
  change 0 ≤ m^2*w - (2*m*u)*u + u^2*m at H
  change u^2 ≤ m*w
  apply le_of_mul_le_mul_left _ h
  linarith


theorem doublePenalty (p S u A e : ℝ) (a : 0 ≤ A) (s : 0 ≤ S)
    (cost : A*p ≤ e) (cs : (2*u)^2 ≤ 2*p*S) :
    2*A*u^2 ≤ e*S := by
  nlinarith [mul_le_mul_of_nonneg_left cs a, mul_le_mul_of_nonneg_right cost s]

theorem bandPenalty (p j A e B D : ℝ)
    (a : 0 ≤ A) (b : 0 ≤ B) (h : 0 ≤ A*p+j)
    (cost : A*p + j ≤ e) (moment : 2*D ≤ B*p*j) :
    8*A*D ≤ B*e^2 := by
  have h1 : 4*A*p*j ≤ e^2 := by nlinarith [sq_nonneg (A*p-j)]
  nlinarith [mul_le_mul_of_nonneg_left moment a, mul_le_mul_of_nonneg_left h1 b]

theorem fifthReadout (p : ℝ) :
    (1-p)*(385371/64) + p*(12033/2) = 385371/64 - (315/64)*p := by ring

theorem challengeOverlap (t e f r : ℝ)
    (lo : 0 ≤ t) (hi : t ≤ 1) (he : e ≤ r) (hf : f ≤ r) (hr : r ≤ 1) :
    (1-r)^2 ≤ (1-t*e-(1-t)*f)^2 := by
  have h : t*e+(1-t)*f ≤ r := by
    nlinarith [mul_le_mul_of_nonneg_left he lo, mul_le_mul_of_nonneg_left hf (sub_nonneg.mpr hi)]
  nlinarith

/- The two nonnegative terms of the limiting spectral certificate. -/
theorem dualCurve (N b a t n : ℝ) (ht : 1 < t)
    (label : 2*b*t = 2*(n-1)*t + (t^2+1))
    (dual : 8*a*b^2+(t^2-1)*N ≥ 8*a*b*(n-1+t)) :
    4*a*b ≤ t*N := by
  have pos : 0 < t^2-1 := by nlinarith
  apply le_of_mul_le_mul_left _ pos
  have h := mul_le_mul_of_nonneg_right dual (show 0 ≤ t by linarith)
  linear_combination h + 4*a*b*label

theorem tradeoffCost (J N t n : ℝ)
    (h : J+(t^2-1)*N = 2*(n-1+t)^2)
    (deriv : t*N = 2*(n-1+t)) :
    t*J = 2*(n-1+t)*((n-1)*t+1) := by
  linear_combination t*h - (t^2-1)*deriv

theorem ratioPenalty (m b A n t : ℝ)
    (e : 8*A^2*b^2+2*m^2*(n-1+t)^2 = m*8*A*b*(n-1+t)) :
    m*(n-1+t) = 2*A*b := by
  have sq : (m*(n-1+t)-2*A*b)^2 = 0 := by linear_combination e/2
  nlinarith

end InsideClock


#print axioms InsideClock.eigen
#print axioms InsideClock.spectrum
#print axioms InsideClock.endpoint
#print axioms InsideClock.initial
#print axioms InsideClock.arrival
#print axioms InsideClock.energyClasses
#print axioms InsideClock.blind
#print axioms InsideClock.fifth
#print axioms InsideClock.tail
#print axioms InsideClock.priceCertificate
#print axioms InsideClock.finiteSpread
#print axioms InsideClock.doublePenalty
#print axioms InsideClock.bandPenalty
#print axioms InsideClock.fifthReadout
#print axioms InsideClock.challengeOverlap
#print axioms InsideClock.dualCurve
#print axioms InsideClock.tradeoffCost
#print axioms InsideClock.ratioPenalty
