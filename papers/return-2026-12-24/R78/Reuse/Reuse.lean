import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FinCases
namespace Reuse
open Matrix
noncomputable section
abbrev M := Matrix (Fin 2) (Fin 2) ℝ

def pair : M := !![(1/4 : ℝ), 0; 0, -(1/4)]
def decay : M := !![(3/4 : ℝ), 0; 0, 1/4]

theorem observedPair : pair.det= -(1/16) := by
  norm_num [pair, Matrix.det_fin_two]

theorem observedTriple :
    pair * decay = !![(3/16 : ℝ), 0; 0, -(1/16)] := by
  norm_num [pair, decay, Matrix.mul_fin_two]

theorem reachable (B C : M) (p : B*C=pair) : IsUnit B ∧ IsUnit C := by
  have h : B.det*C.det≠0 := by
    rw [←Matrix.det_mul, p, observedPair]
    norm_num
  exact ⟨(Matrix.isUnit_iff_isUnit_det B).mpr
      (isUnit_iff_ne_zero.mpr (left_ne_zero_of_mul h)),
    (Matrix.isUnit_iff_isUnit_det C).mpr
      (isUnit_iff_ne_zero.mpr (right_ne_zero_of_mul h))⟩

-- The hypotheses are the seven measured blocks after the single D block vanishes.
theorem blockIdentification (B C V W G F : M)
    (p : B*C=pair) (left : V*C=0) (right : B*W=0)
    (odd : B*G*C=0) (middle : B*F*C=pair*decay) :
    V=0 ∧ W=0 ∧ G=0 ∧ F*C=C*decay := by
  obtain ⟨b,c⟩ := reachable B C p
  refine ⟨c.mul_right_cancel (by simpa using left),
          b.mul_left_cancel (by simpa using right),
          b.mul_left_cancel (c.mul_right_cancel (by simpa using odd)),
          b.mul_left_cancel ?_⟩
  rw [←mul_assoc, middle, ←mul_assoc, p]

theorem spectralData (B C F : M) (p : B*C=pair) (f : F*C=C*decay) :
    F.trace=1 ∧ F.det=3/16 := by
  have d := (Matrix.isUnit_iff_isUnit_det C).mp (reachable B C p).2
  have t : (F*C*C⁻¹).trace=(C*decay*C⁻¹).trace := by rw [f]
  rw [mul_assoc, Matrix.mul_nonsing_inv C d, mul_one, Matrix.trace_mul_cycle,
    Matrix.nonsing_inv_mul C d, one_mul] at t
  have k := congrArg Matrix.det f
  rw [Matrix.det_mul, Matrix.det_mul, mul_comm C.det] at k
  have m := d.mul_right_cancel k
  constructor
  · rw [t]; norm_num [decay, Matrix.trace_fin_two]
  · rw [m]; norm_num [decay, Matrix.det_fin_two]

-- The coherence block of a CP unsigned map with retention one half.
theorem cpSymmetry (F : M) (t : F.trace=1) (d : F.det=3/16)
    (minor : (F 0 0-F 1 1)^2+(F 0 1+F 1 0)^2≤1/4) :
    F 0 1=F 1 0 ∧ (F 0 0-F 1 1)^2+(F 0 1+F 1 0)^2=1/4 := by
  rw [Matrix.trace_fin_two] at t
  rw [Matrix.det_fin_two] at d
  have h := congrArg (fun r : ℝ => r^2) t
  have e : (F 0 1-F 1 0)^2=0 := by nlinarith [sq_nonneg (F 0 1-F 1 0)]
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp e), by linarith⟩

theorem axes (a b d u v w z : ℝ)
    (h : a*u+b*v=3/4*u) (i : b*u+d*v=3/4*v)
    (j : a*w+b*z=1/4*w) (k : b*w+d*z=1/4*z) :
    u*w+v*z=0 := by
  linear_combination 2*(u*j+v*k-w*h-z*i)

-- Positivity of both signed outcomes, restricted to the two relevant Bell states.
theorem nullForces (a b A B h : ℝ)
    (minor : (a-A)^2+(b-B)^2 ≤ h*0) : a=A ∧ b=B := by
  have u := sq_nonneg (a-A)
  have v := sq_nonneg (b-B)
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp (by linarith : (a-A)^2=0)),
    sub_eq_zero.mp (sq_eq_zero_iff.mp (by linarith : (b-B)^2=0))⟩

theorem balancedProducts (a b A B : ℝ)
    (left : a*A=1/4) (right : b*B=1/4) (matchA : a=A) (matchB : b=B) :
    (a=1/2 ∨ a= -(1/2)) ∧ (b=1/2 ∨ b= -(1/2)) := by
  rw [←matchA] at left
  rw [←matchB] at right
  constructor
  · rcases mul_eq_zero.mp (show (a-1/2)*(a+1/2)=0 by linarith) with h|h
    · left; linarith
    · right; linarith
  · rcases mul_eq_zero.mp (show (b-1/2)*(b+1/2)=0 by linarith) with h|h
    · left; linarith
    · right; linarith

theorem phaseScan (a b c s : ℝ) :
    (!![a,0;0,b] : M)*!![c,-s;s,c]*!![a,0;0,-b]=
    !![a^2*c,a*b*s;a*b*s,-b^2*c] := by
  simp only [Matrix.mul_fin_two]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

theorem fourthMemory (B C G : M) (inv : IsUnit B.det) (j : IsUnit C.det) :
    (B*G*C)*(C⁻¹*B⁻¹)*(B*G*C)=B*G*G*C := by
  simp only [mul_assoc]
  rw [←mul_assoc B⁻¹, Matrix.nonsing_inv_mul B inv, one_mul,
    ←mul_assoc C, Matrix.mul_nonsing_inv C j, one_mul]

theorem fourthExpansion (A B C G : M) :
    (A*B+B*G)*(C*A+G*C)=A*(B*C)*A+A*(B*G*C)+(B*G*C)*A+B*G*G*C := by
  noncomm_ring

theorem bellZeroSlot (diagE diagD : ℝ) (empty : diagE=0)
    (positive : 0≤diagE+diagD) (negative : 0≤diagE-diagD) :
    diagE+diagD=0 ∧ diagE-diagD=0 := by
  constructor <;> linarith

theorem quarterSign (a b : ℝ) (fixed : a=1/2) (turn : a*b=1/4) :
    b=1/2 := by
  rw [fixed] at turn
  linarith

theorem noiseBand :
    let e : ℝ := 1/100
    let r := 1/4+e+e^2
    let f := e+e^3+2*e*r
    e*(1/2+e)+e^2*r+2*e*f+f^2/(1/4-e-e^2)<64/10000 := by
  norm_num

-- For a fresh pointer, the only active branch goes to battery level one.
def fires (e n : ℕ) : Prop := (e=1 ∧ n=0) ∨ (e=0 ∧ n=2)

theorem spent (e n : ℕ) (active : fires e n) :
    (1-e)+1=e+n ∧ ¬fires (1-e) 1 := by
  unfold fires at *
  omega

theorem logicalSector (e k : ℕ) (signal : e≤1) (low : 1≤k) (high : k≤2) :
    k-e≤2 ∧ e+(k-e)=k := by omega

theorem hiddenLabel (k : ℕ) (low : 1≤k) : k-1≠k-0 := by omega

theorem parityPrediction (a b k l x : ℝ) :
    (!![a,0;0,b] : M)*!![k,0;0,l]*!![a,0;0,-b]*!![1,0;x,0]=
      !![a^2*k,0;-x*b^2*l,0] := by
  simp only [Matrix.mul_fin_two]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

theorem packetWeights (z : ℝ) :
    (1+2*z+z^2)^3=1+6*z+15*z^2+20*z^3+15*z^4+6*z^5+z^6 := by ring

-- A random phase flip before and after the interaction. The between-shot
-- attenuation is the only combination of p and q that reaches the next slot.
theorem noisyInsertion (p q c s : ℝ) :
    (!![p,0;0,p] : M)*!![c,-s;s,c]*!![q,0;0,q]=
    !![(p*q)*c,-(p*q)*s;(p*q)*s,(p*q)*c] := by
  simp only [Matrix.mul_fin_two]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

#print axioms observedPair
#print axioms observedTriple
#print axioms reachable
#print axioms blockIdentification
#print axioms spectralData
#print axioms cpSymmetry
#print axioms axes
#print axioms nullForces
#print axioms balancedProducts
#print axioms phaseScan
#print axioms fourthMemory
#print axioms fourthExpansion
#print axioms bellZeroSlot
#print axioms quarterSign
#print axioms noiseBand
#print axioms spent
#print axioms logicalSector
#print axioms hiddenLabel
#print axioms parityPrediction
#print axioms packetWeights
#print axioms noisyInsertion
end
end Reuse
