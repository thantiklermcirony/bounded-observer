import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
R332. Algebraic selection and obstructions. All differential identities in
this file are hypotheses evaluated at one point. No regularity, continuation
from one point to another, or physical realization is inferred here.
-/

namespace Choice332

/-- Two expressions for the second derivative, together with the first
derivative equation, fix this invariant on the nonzero branch. -/
theorem invariant (s H Z q r p η : ℝ)
    (hs : 0 < s) (hh : 0 < H) (hz : Z = s*H) (hq : q ≠ 0)
    (hr : Z*r = q)
    (hp : p = q/Z^2 - (η+q)*r)
    (hp' : p = -(2*q+η)*r + q/s^2) :
    1 + q*Z = H^2 := by
  have hpos : 0 < Z := hz.symm ▸ mul_pos hs hh
  have h : q/Z^2 + q*r = q/s^2 := by
    linear_combination hp' - hp
  have he : q + q*r*Z^2 = q*H^2 := by
    calc
      q + q*r*Z^2 = (q/Z^2 + q*r)*Z^2 := by
        rw [add_mul, div_mul_cancel₀ _ (pow_ne_zero 2 hpos.ne')]
      _ = q*H^2 := by
        rw [h, hz, mul_pow, ← mul_assoc, div_mul_cancel₀ _ (pow_ne_zero 2 hs.ne')]
  apply mul_left_cancel₀ hq
  rw [← he]
  linear_combination -q*Z*hr

/-- A derivative of the invariant yields a linear law on that branch. -/
theorem linearLaw (s H Z q r η : ℝ)
    (hh : 0 < H) (hz : Z = s*H) (hq : q ≠ 0)
    (hr : Z*r = q) (hc : 1 + q*Z = H^2)
    (hd : r*Z + q*(η+q)*Z = 2*H^2*q) :
    H = s*η := by
  have he : η*Z = H^2 := by
    apply mul_left_cancel₀ hq
    linear_combination hd - hr - q*hc
  rw [hz] at he
  apply mul_left_cancel₀ hh.ne'
  linear_combination -he

/-- Combined pointwise selection. Positivity also forces η to be positive. -/
theorem selection (s H Z q r p η : ℝ)
    (hs : 0 < s) (hh : 0 < H) (hz : Z = s*H) (hq : q ≠ 0)
    (hr : Z*r = q)
    (hp : p = q/Z^2 - (η+q)*r)
    (hp' : p = -(2*q+η)*r + q/s^2)
    (hd : r*Z + q*(η+q)*Z = 2*H^2*q) :
    H = s*η ∧ 0 < η ∧ q = ((s*η)^2-1)/(s*(s*η)) := by
  have hc := invariant _ _ _ _ _ _ _ hs hh hz hq hr hp hp'
  have law := linearLaw _ _ _ _ _ _ hh hz hq hr hc hd
  refine ⟨law, ?_, ?_⟩
  · rw [law] at hh
    exact pos_of_mul_pos_right hh hs.le
  · rw [← law, ← hz]
    have hpos : 0 < Z := hz.symm ▸ mul_pos hs hh
    apply (eq_div_iff hpos.ne').mpr
    linear_combination hc

/-- At q = 0 the derivative equations by themselves do not select H. -/
theorem zeroBranch (s H η : ℝ) :
    s*H*0 = 0 ∧
    0 = 0/(s*H)^2 - (η+0)*0 ∧
    0 = -(2*0+η)*0 + 0/s^2 ∧
    0*(s*H) + 0*(η+0)*(s*H) = 2*H^2*0 := by
  simp

/-- A strict threshold is necessary at the smallest allowed arity. -/
theorem arity (n t : ℝ) (hn : 3 ≤ n) (ht : t < 2/n) : n*t < n-1 := by
  have h := (lt_div_iff₀ (by linarith : 0 < n)).mp ht
  linarith

/-- The corresponding sign obstruction for a finite number of inputs. -/
theorem aritySign (n : ℕ) (t : ℝ) (hn : 3 ≤ n) (ht : t < 2/(n : ℝ)) :
    (n : ℝ)*t - ((n : ℝ)-1) < 0 := by
  exact sub_neg.mpr (arity n t (by exact_mod_cast hn) ht)

/-- The two proposed reciprocal sums disagree at unequal old arguments.
The common term can be any real number. -/
theorem commonTerm (u x y w v : ℝ)
    (hx : 1/u = 1/(u-x+w) + v)
    (hy : 1/u = 1/(u-y+w) + v) : x = y := by
  have he := add_right_cancel (hx.symm.trans hy)
  rw [one_div, one_div, inv_inj] at he
  linarith

/-- A positive split can meet both equations only if x = y. -/
theorem splitNecessary (x y z u w : ℝ)
    (hx : 1/u = 1/(u-x+w) + 1/(u-z+w))
    (hy : 1/u = 1/(u-y+w) + 1/(u-z+w)) : x = y :=
  commonTerm _ _ _ _ _ hx hy

/-- When the two old arguments differ there is no common positive w. -/
theorem noSplit (x y z u : ℝ) (hne : x ≠ y) :
    ¬ ∃ w : ℝ, 0 < w ∧
      1/u = 1/(u-x+w) + 1/(u-z+w) ∧
      1/u = 1/(u-y+w) + 1/(u-z+w) := by
  rintro ⟨w,_,hx,hy⟩
  exact hne (splitNecessary _ _ _ _ _ hx hy)

/-- Reduce the mixed-gradient condition in three log readings. Here u, v, w
are q(y-z), q(x-z), q(x-y), and A, B, C are g(y,z), g(x,z), g(x,y). -/
theorem mixed (A B C u v w : ℝ) (ha : 0 < A) (hb : 0 < B) (hc : 0 < C)
    (h : A*(1/2+u)*(B+C) - A*(C*(1/2-w)) -
      B*(1/2+v)*(A+C) + B*(C*(1/2+w)) = 0) :
    (u-v)/C + (u+w)/B + (w-v)/A = 0 := by
  field_simp
  linear_combination h

/-- At (h,0,-t), solve the mixed condition for v = q(t+h).
The coefficients A, B, C now denote the positive reciprocals of the links. -/
theorem shift (A B C u v w : ℝ) (ha : 0 < A) (hc : 0 < C)
    (h : C*(u-v) + B*(u+w) + A*(w-v) = 0) :
    v = (C+B)/(C+A)*u + (B+A)/(C+A)*w := by
  field_simp
  linear_combination -h

/-- The three terms after differentiating at equal readings imply (2). -/
theorem atEquality (l q r k : ℝ) (hl : 0 < l)
    (h : -r + (-(1/2+q)*q+k)/l + (k-r)/l = 0) :
    (1+l)*r = 2*k-(1/2+q)*q := by
  field_simp at h
  linear_combination -h/2

/-- Apply (2) at opposite arguments and use the prescribed ratio l/Z. -/
theorem opposite (l m Z η q r k : ℝ)
    (hz : m-l = Z) (he : l = (η-1/2)*Z)
    (hp : (1+l)*r = 2*k-(1/2+q)*q)
    (hn : (1+m)*r = 2*k-(1/2-q)*(-q)) :
    Z*r = q ∧ r+q^2+η*q = 2*k := by
  have hr : Z*r = q := by linear_combination hn - hp - r*hz
  refine ⟨hr,?_⟩
  linear_combination hp - r*he - (η-1/2)*hr

#print axioms invariant
#print axioms linearLaw
#print axioms selection
#print axioms zeroBranch
#print axioms arity
#print axioms aritySign
#print axioms commonTerm
#print axioms splitNecessary
#print axioms noSplit
#print axioms mixed
#print axioms shift
#print axioms atEquality
#print axioms opposite

end Choice332
