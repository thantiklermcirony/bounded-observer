import Mathlib

/- R589. Algebraic part of the spin and pointer calculation.
   Basis |00>, |01>, |10>, |11>, target first. J = i times the pointer Y.
   No matrix exponential or physical assumptions are postulated. -/
namespace Pointer
open Matrix
abbrev M := Matrix (Fin 4) (Fin 4) ℝ

def H (a z B c : ℝ) : M :=
  !![z+B,c,a,0; c,z-B,0,a; a,0,-z-B,c; 0,a,c,-z+B]
def J : M := !![0,1,0,0; -1,0,0,0; 0,0,0,1; 0,0,-1,0]
def L (a z B c : ℝ) : ℝ := a^2 + z^2 + B^2 + c^2
def R (a z B c : ℝ) : ℝ := 4*(z^2 * (B^2+c^2) + c^2 * a^2)
def D (a z B c : ℝ) : M :=
  !![2*z*B,2*z*c,0,2*a*c; 2*z*c,-2*z*B,2*a*c,0;
     0,2*a*c,2*z*B,-2*z*c; 2*a*c,0,-2*z*c,-2*z*B]

theorem square (a z B c : ℝ) :
    H a z B c * H a z B c = L a z B c • (1 : M) + D a z B c := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [H,L,D,Matrix.mul_apply,Fin.sum_univ_succ] <;> ring

theorem split (a z B c : ℝ) :
    D a z B c * D a z B c = R a z B c • (1 : M) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [D,R,Matrix.mul_apply,Fin.sum_univ_succ] <;> ring

theorem anti (a z B c : ℝ) :
    D a z B c * J = -(J * D a z B c) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [D,J,Matrix.mul_apply,Fin.sum_univ_succ]

theorem flip (a z B c : ℝ) :
    D a z B c * J * D a z B c = - (R a z B c • J) := by
  rw [anti,neg_mul,mul_assoc,split,Matrix.mul_smul,mul_one]

theorem parameters (a d b B c x : ℝ)
    (ha : a^2=2*x/3) (hd : d^2=x/3) (hb : b^2+x=19/8)
    (hdb : d*b= -5/8) (hs : B^2+c^2=11/8) (hp : x*B^2=189/128) :
    L a (b+d) B c=5/2 ∧ R a (b+d) B c=9/4 ∧
    L (-a) (b-d) B c=5 ∧ R (-a) (b-d) B c=16 := by
  have aux : ∀ z : ℝ, R a z B c = 4*((a^2+z^2)*(11/8)- (2/3)*(189/128)) := by
    intro z
    unfold R
    calc
      _ = 4*((a^2+z^2)*(B^2+c^2) - a^2*B^2) := by ring
      _ = _ := by rw [hs,ha]; linear_combination -8/3*hp
  have hp1 : a^2+(b+d)^2 = 9/8 := by linear_combination ha + hd + hb + 2*hdb
  have hm1 : a^2+(b-d)^2 = 29/8 := by linear_combination ha + hd + hb - 2*hdb
  have ev : R (-a) (b-d) B c = R a (b-d) B c := by simp [R]
  rw [ev,aux,aux,hp1,hm1]
  unfold L
  constructor
  · linear_combination hp1+hs
  refine ⟨by norm_num, ?_, by norm_num⟩
  linear_combination hm1+hs

theorem plus_phase (y : ℝ) (h : (y^2-5/2)^2=9/4) :
    Real.sin (y*Real.pi)=0 ∧ Real.cos (y*Real.pi)=(y^2-5/2)/(3/2) := by
  have p : (y-2)*(y+2)*(y-1)*(y+1)=0 := by linear_combination h
  simp only [mul_eq_zero] at p
  rcases p with ((u|u)|u)|u
  all_goals first | rw [show y=2 by linarith] | rw [show y= -2 by linarith] |
                    rw [show y=1 by linarith] | rw [show y= -1 by linarith]
  all_goals norm_num [neg_mul,Real.sin_two_pi,Real.cos_two_pi]

theorem minus_phase (y : ℝ) (h : (y^2-5)^2=16) :
    Real.sin (y*Real.pi)=0 ∧ Real.cos (y*Real.pi)= -1 := by
  have p : (y-3)*(y+3)*(y-1)*(y+1)=0 := by linear_combination h
  have q : (3:ℝ)*Real.pi = 2*Real.pi + Real.pi := by ring
  simp only [mul_eq_zero] at p
  rcases p with ((u|u)|u)|u
  all_goals first | rw [show y=3 by linarith] | rw [show y= -3 by linarith] |
                    rw [show y=1 by linarith] | rw [show y= -1 by linarith]
  all_goals norm_num [neg_mul,q,Real.sin_add,Real.cos_add,Real.sin_two_pi,Real.cos_two_pi]
end Pointer

#print axioms Pointer.square
#print axioms Pointer.split
#print axioms Pointer.anti
#print axioms Pointer.flip
#print axioms Pointer.parameters
#print axioms Pointer.plus_phase
#print axioms Pointer.minus_phase
