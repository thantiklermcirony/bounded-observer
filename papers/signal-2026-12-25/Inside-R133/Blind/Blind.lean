import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Blind
noncomputable section

def diff (a b c d e : ℝ) : ℝ := a - 4*b + 6*c - 4*d + e

theorem chargeSplit (x y B : ℝ) : x + (B-y) - B = x-y := by ring

theorem eightPairs (a b c d e B : ℝ) :
    a+6*c+e+4*(B-b)+4*(B-d)-8*B=diff a b c d e := by
  unfold diff
  ring

theorem fourAgainstFour (a b c d e B : ℝ) :
    (a+3*c+4*(B-b))-(4*d+3*(B-c)+(B-e))=diff a b c d e := by
  unfold diff
  ring

theorem smallDigit (x y : ℤ) (lo : -127 ≤ x) (hi : x ≤ 127)
    (eq : x+128*y = 0) : x=0 ∧ y=0 := by omega

theorem radix (a b c d e t : ℤ) (s : a+b+c+d+e=0)
    (b0 : -8 ≤ b) (b1 : b ≤ 8) (c0 : -8 ≤ c) (c1 : c ≤ 8)
    (d0 : -8 ≤ d) (d1 : d ≤ 8)
    (t0 : -8 ≤ t) (t1 : t ≤ 8)
    (h : 128*b+16384*c+2097152*d+8290816*e+t=0) :
    a=e ∧ b= -4*e ∧ c=6*e ∧ d= -4*e ∧ t=0 := by
  obtain ⟨t2,r⟩ := smallDigit t (b+4*e+128*(c-6*e+128*(d+4*e)))
    (by omega) (by omega) (by omega)
  obtain ⟨b2,r'⟩ := smallDigit (b+4*e) (c-6*e+128*(d+4*e))
    (by omega) (by omega) r
  obtain ⟨_,_⟩ := smallDigit (c-6*e) (d+4*e) (by omega) (by omega) r'
  omega

theorem smallMass (a b c d e : ℤ)
    (r : a=e ∧ b= -4*e ∧ c=6*e ∧ d= -4*e)
    (lo : -7 ≤ a+c+e) (hi : a+c+e ≤ 7) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 ∧ e=0 := by omega

theorem perturbed (u : ℝ) : diff 0 128 16384 2097152 (8290816+u)=u := by
  unfold diff
  ring

theorem affineDiff (a b c d e u v : ℝ) :
    diff (u+v*a) (u+v*b) (u+v*c) (u+v*d) (u+v*e) = v*diff a b c d e := by
  unfold diff
  ring

theorem stepBound (x y d : ℝ) (h : |2*x-y| ≤ d) :
    2*|x| ≤ |y|+d := by
  have t := abs_add_le y (2*x-y)
  rw [show y+(2*x-y)=2*x by ring,abs_mul,abs_of_pos (show (0:ℝ)<2 by norm_num)] at t
  linarith

theorem chainBound (n : ℕ) (v : ℕ → ℝ) (d : ℝ)
    (h : ∀ i, i<n → |2*v i-v (i+1)| ≤ d) :
    2^n*|v 0| ≤ |v n| + (2^n-1)*d := by
  induction n with
  | zero => simp
  | succ n ih =>
    have t := ih (by intro i hi; exact h i (by omega))
    have b := stepBound _ _ _ (h n (by omega))
    rw [pow_succ]
    linarith

theorem globalBound (v : ℕ → ℝ) (d W : ℝ) (h : ∀ i, |2*v i-v (i+1)| ≤ d)
    (b : ∀ i, |v i| ≤ W) : |v 0| ≤ d := by
  by_contra! bad
  have pos := sub_pos.mpr bad
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt ((W-d)/(|v 0|-d)) (by norm_num : (1:ℝ)<2)
  have t := (div_lt_iff₀ pos).mp hn
  have r := chainBound n v d (by intro i _; exact h i)
  linarith [b n]

theorem residualStep (x y p q lo hi a b : ℝ)
    (model : 2*p-q=b) (cal : a=lo+(hi-lo)*b) :
    2*(x-(lo+(hi-lo)*p)) - (y-(lo+(hi-lo)*q)) = 2*x-y-a := by
  rw [cal, ← model]
  ring

theorem differenceError (a b c d e w : ℝ) (ha : |a| ≤ w) (hb : |b| ≤ w)
    (hc : |c| ≤ w) (hd : |d| ≤ w) (he : |e| ≤ w) :
    |diff a b c d e| ≤ 16*w := by
  unfold diff
  rw [abs_le] at *
  constructor <;> linarith [ha.1,ha.2,hb.1,hb.2,hc.1,hc.2,hd.1,hd.2,he.1,he.2]

theorem irrationalSplit (u : ℝ) (hu : Irrational u) (a b : ℤ) :
    (a:ℝ)+u*b=0 ↔ a=0 ∧ b=0 := by
  constructor
  · intro h
    by_cases hb : b=0
    · simp [hb] at h
      exact ⟨h,hb⟩
    · have b' : (b:ℝ) ≠ 0 := by exact_mod_cast hb
      exfalso
      apply hu
      refine ⟨-(a:ℚ)/(b:ℚ), ?_⟩
      push_cast
      apply (div_eq_iff b').mpr
      linarith
  · rintro ⟨rfl,rfl⟩
    simp

theorem widthRecovery (D x a b y : ℝ) (h : (D-x)*a+x*b=D*y) :
    D*(y-a)=x*(b-a) := by linarith

theorem zeroEquivalence (u : ℝ) (hu : Irrational u) (a b : ℤ) :
    (a:ℝ)+u*b=0 ↔ (a:ℝ)+(-u)*b=0 := by
  rw [irrationalSplit u hu,irrationalSplit (-u) hu.neg]

theorem midpointRoute (a b c d e x y : ℝ) :
    diff a b c d e = (a+e-2*x) + 2*(x+c-2*y) + 4*(y+c-b-d) := by
  unfold diff
  ring

theorem midpointError (a b c d e x y w : ℝ) (h : |a+e-2*x| ≤ w)
    (i : |x+c-2*y| ≤ w) (j : |y+c-b-d| ≤ w) :
    |diff a b c d e| ≤ 7*w := by
  rw [midpointRoute a b c d e x y]
  rw [abs_le] at *
  constructor <;> linarith [h.1,h.2,i.1,i.2,j.1,j.2]

theorem oneAuxiliary (a b c d e x : ℝ) :
    diff a b c d e = a+e-2*x+2*(x+3*c-2*b-2*d) := by
  unfold diff
  ring

theorem rowLimit (m n k : ℤ) (a : m ≤ 2) (b : -3 ≤ n)
    (c : 1 ≤ k) : 2*m-n ≠ 8*k := by omega

theorem residueOne (a b c d e p q r s t : ℤ)
    (ap : 0 ≤ p) (aq : 0 ≤ q) (ar : 0 ≤ r) (as' : 0 ≤ s) (at' : 0 ≤ t)
    (sum : p+q+r+s+t=3)
    (u : 3*a+p=1) (v : 3*b+q= -4) (w : 3*c+r=6)
    (x : 3*d+s= -4) (_y : 3*e+t=1) : False := by omega

theorem residueTwo (a b c d e p q r s t : ℤ)
    (ap : 0 ≤ p) (aq : 0 ≤ q) (ar : 0 ≤ r) (as' : 0 ≤ s) (at' : 0 ≤ t)
    (sum : p+q+r+s+t=3)
    (u : 3*a+2*p=1) (v : 3*b+2*q= -4) (w : 3*c+2*r=6)
    (x : 3*d+2*s= -4) (_y : 3*e+2*t=1) : False := by omega

theorem residueFlip (r p a b : ℤ) (h : 3*r+a*p= -b) :
    3*(-r-p)+(3-a)*p=b := by linarith

theorem boundedUniqueness (x y : ℕ → ℝ) (W : ℝ)
    (step : ∀ i, 2*x i-x (i+1)=2*y i-y (i+1))
    (w : ∀ i, |x i-y i| ≤ W) : x 0=y 0 := by
  let v (i : ℕ) := x i-y i
  have h (i : ℕ) : |2*v i-v (i+1)| ≤ (0:ℝ) := by
    have t : 2*v i-v (i+1)=0 := by unfold v; linarith [step i]
    simp [t]
  have p := globalBound v 0 W h w
  exact sub_eq_zero.mp (abs_nonpos_iff.mp p)

end
end Blind

#print axioms Blind.chargeSplit
#print axioms Blind.eightPairs
#print axioms Blind.fourAgainstFour
#print axioms Blind.smallDigit
#print axioms Blind.radix
#print axioms Blind.smallMass
#print axioms Blind.perturbed
#print axioms Blind.affineDiff
#print axioms Blind.stepBound
#print axioms Blind.chainBound
#print axioms Blind.globalBound
#print axioms Blind.residualStep
#print axioms Blind.differenceError
#print axioms Blind.irrationalSplit
#print axioms Blind.widthRecovery
#print axioms Blind.zeroEquivalence
#print axioms Blind.midpointRoute
#print axioms Blind.midpointError
#print axioms Blind.oneAuxiliary
#print axioms Blind.rowLimit
#print axioms Blind.residueOne
#print axioms Blind.residueTwo
#print axioms Blind.residueFlip
#print axioms Blind.boundedUniqueness
