import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.NoncommRing

namespace Inside529.Two

open Finset

theorem triple {R : Type} [Ring R] (x y z : R) (hx : x*x=1) (hy : y*y=1) (hz : z*z=1) :
    (x+y)^2+(y+z)^2+(z+x)^2 = 3 + (x+y+z)^2 := by
  calc
    _ = x*x+y*y+z*z+(x+y+z)^2 := by noncomm_ring
    _ = _ := by rw [hx,hy,hz]; norm_num

theorem variance {R : Type} [Ring R] (x y z : R) :
    3*(x^2+y^2+z^2)-(x+y+z)^2 = (x-y)^2+(y-z)^2+(z-x)^2 := by
  noncomm_ring

theorem rootstep (a b l : ℝ) (hl : 0 < l) (hb : 0 ≤ b)
    (eq : a=l^2+2*l*b) (hn : a ≤ 0) : False := by
  nlinarith [mul_nonneg hl.le hb]

theorem circle (x y t : ℝ) (h : x^2+y^2=4) (t2 : t^2=2) (pt : 0 ≤ t) :
    x+y ≤ 2*t := by
  nlinarith [sq_nonneg (x-y)]

theorem weighted (u v p q t r : ℝ) (h : u^2+v^2=4)
    (hu : u ≤ 2) (hv : v ≤ r) (t2 : t^2=2) (pt : 0 ≤ t)
    (hp : 0 ≤ p) (hq : 0 ≤ q) :
    (6+3*r-6*t)*min p q ≤ p*(6-3*u)+q*(3*r-3*v) := by
  have hs := mul_le_mul_of_nonneg_right (circle u v t h t2 pt) (le_min hp hq)
  have h1 := mul_le_mul_of_nonneg_right (min_le_left p q) (show 0 ≤ 6-3*u by linarith)
  have h2 := mul_le_mul_of_nonneg_right (min_le_right p q) (show 0 ≤ 3*r-3*v by linarith)
  linarith only [hs,h1,h2]

theorem aggregate {I : Type} [Fintype I] (u v p q : I → ℝ) (t r e gap : ℝ)
    (h : ∀ i, (u i)^2+(v i)^2=4)
    (hu : ∀ i, u i ≤ 2) (hv : ∀ i, v i ≤ r)
    (t2 : t^2=2) (pt : 0 ≤ t) (pg : 0 ≤ 6+3*r-6*t)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (obs : e ≤ ∑ i, min (p i) (q i))
    (score : (∑ i, (p i*(6-3*u i)+q i*(3*r-3*v i))) ≤ gap) :
    (6+3*r-6*t)*e ≤ gap := by
  apply (mul_le_mul_of_nonneg_left obs pg).trans
  rw [mul_sum]
  apply LE.le.trans _ score
  exact sum_le_sum (fun i _ => weighted _ _ _ _ _ _ (h i) (hu i) (hv i) t2 pt (hp i) (hq i))

theorem both (x y z w a b r E F gap : ℝ) (pr : 1 ≤ r)
    (pb : 0 ≤ b) (pz : 0 ≤ z) (pw : 0 ≤ w)
    (left : E ≤ a*x+b*z) (right : F ≤ a*y+b*w)
    (score : 3/2*a*(x+y)+3*r/2*b*(z+w) ≤ gap) :
    3/2*(E+F) ≤ gap := by
  have h := mul_nonneg (sub_nonneg.mpr pr) (mul_nonneg pb (add_nonneg pz pw))
  linarith only [left,right,score,h]

theorem null (b gap g : ℝ) (h : g*min b (1-b) ≤ gap) :
    g*b ≤ gap ∨ g*(1-b) ≤ gap := by
  rcases le_total b (1-b) with h1|h1
  · rw [min_eq_left h1] at h
    exact Or.inl h
  · rw [min_eq_right h1] at h
    exact Or.inr h

end Inside529.Two

#print axioms Inside529.Two.triple
#print axioms Inside529.Two.variance
#print axioms Inside529.Two.rootstep
#print axioms Inside529.Two.circle
#print axioms Inside529.Two.weighted
#print axioms Inside529.Two.aggregate
#print axioms Inside529.Two.both
#print axioms Inside529.Two.null
