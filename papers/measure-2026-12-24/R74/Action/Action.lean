import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Set
namespace CutAction

-- At fixed X the scale derivative determines the edge primitive up to a constant.
theorem scaleGap (L : ℝ → ℝ) (f a b : ℝ) (ha : 0 < a) (hb : a < b)
    (h : ∀ k ∈ Icc a b, DifferentiableAt ℝ L k ∧ k * deriv L k = k * f) :
    L b-b*f=L a-a*f := by
  obtain ⟨c,hc,e⟩ := exists_deriv_eq_slope L hb
    (fun t ht => (h t ht).1.continuousAt.continuousWithinAt)
    (fun t ht => (h t (Ioo_subset_Icc_self ht)).1.differentiableWithinAt)
  have hd := mul_left_cancel₀ (lt_trans ha hc.1).ne' (h c (Ioo_subset_Icc_self hc)).2
  rw [hd, eq_div_iff (sub_ne_zero.mpr hb.ne')] at e
  linarith

-- Secant equations for a perturbed diamond. dx=b-a and dy=c-d.
theorem secants (k l p r a b u v dx dy : ℝ)
    (hx : dx ≠ 0) (h : k*p*dx=l*r*dy) (w : a*dx*v+u*b*dy=0) :
    l*r*v*a+k*p*u*b=0 := by
  apply mul_left_cancel₀ hx
  linear_combination l*r*w + u*b*h

theorem signs (u v a b : ℝ) (hu : 0<u) (hv : 0<v) (h : u*a+v*b=0) :
    a*b≤0 := by
  apply nonpos_of_mul_nonpos_right _ hu
  have eq : u*(a*b) = -v*b^2 := by linear_combination b*h
  rw [eq]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hv.le) (sq_nonneg _)

theorem affineMiddle (i j k m n : ℝ) (hij : i<j) (hjk : j<k)
    (p : (i*m+n)*(j*m+n) ≤ 0) (q : (j*m+n)*(k*m+n) ≤ 0) :
    j*m+n=0 := by
  have s := add_nonpos (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hjk.le) p)
    (mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hij.le) q)
  have z : (k-i)*(j*m+n)^2 ≤ 0 := by linarith
  have neg := nonpos_of_mul_nonpos_right z (sub_pos.mpr (lt_trans hij hjk))
  exact sq_eq_zero_iff.mp (le_antisymm neg (sq_nonneg _))

theorem threeLevels (i j k m n u v w y : ℝ) (hij : i<j) (hjk : j<k)
    (hu : 0<u) (hv : 0<v) (hw : 0<w) (hy : 0<y)
    (p : u*(i*m+n)+v*(j*m+n)=0) (q : w*(j*m+n)+y*(k*m+n)=0) :
    m=0 ∧ n=0 := by
  have mid := affineMiddle i j k m n hij hjk (signs _ _ _ _ hu hv p)
    (signs _ _ _ _ hw hy q)
  rw [mid,mul_zero,add_zero] at p
  have side := (mul_eq_zero.mp p).resolve_left hu.ne'
  have hm : (j-i)*m=0 := by linear_combination mid-side
  have m0 := (mul_eq_zero.mp hm).resolve_left (sub_pos.mpr hij).ne'
  exact ⟨m0, by simpa [m0] using mid⟩

theorem removeTilt (k l m n x y : ℝ) (hkl : k<l) (hx : x≠0)
    (p : k*x=l*y) (q : (k*m+n)*x=(l*m+n)*y) : n=0 := by
  have t : (l-k)*x*n=0 := by
    linear_combination l*q-(l*m+n)*p
  exact (mul_eq_zero.mp t).resolve_left (mul_ne_zero (sub_pos.mpr hkl).ne' hx)

-- A generator acts on both middle vertices together.
theorem jointRotation (s t x y n m k l : ℝ) :
    k*(s*y-t*x)-l*(x*m-y*n) = (k*s+l*n)*y-(k*t+l*m)*x := by ring

theorem priceDerivative (A C k : ℝ) (hk : 0<k) :
    HasDerivAt (fun s => s*A + C*Real.log s) (A+C*k⁻¹) k := by
  simpa [Pi.add_def] using (((hasDerivAt_id' k).mul_const A).add
    ((Real.hasDerivAt_log hk.ne').const_mul C))

theorem priceValue (A C k : ℝ) (hk : 0<k) :
    k*(A+C*k⁻¹)=k*A+C := by field_simp

theorem clockDerivative (k f x : ℝ) :
    HasDerivAt (fun t => k*t^2/2+f*t) (k*x+f) x := by
  have t := hasDerivAt_id' x
  convert (((t.mul t).const_mul k).div_const 2).add (t.const_mul f) using 1
  · ext z
    simp [pow_two]
  · ring

theorem pairedClock (k l a b s t f g : ℝ) (hl : l≠0)
    (h : k*(a-s)+f+(k*(b-s)+f) = l*(t-a)+g+(l*(t-b)+g)) :
    t=(a+b)/2+(k/l)*((a+b)/2-s)+(f-g)/l := by
  field_simp
  linarith

theorem compensation (d f e : ℝ) :
    d*(1-f)^2/2+e=d/2 ↔ e=d*(f-f^2/2) := by
  constructor <;> intro h <;> linarith

theorem passCost (A B : ℝ → ℝ) (ha : A 0=0) (hb : B 0=0)
    (h : ∀ f g, A f+B g=A g+B f) (f : ℝ) : A f=B f := by
  simpa [ha,hb] using h f 0

theorem retuneFails (d e f : ℝ) (h : e<d) (hf : 0<f) (hu : f≤1/4) :
    e*(f-f^2/2) < d*(f-f^2/2) := by
  apply mul_lt_mul_of_pos_right h
  nlinarith [mul_nonneg hf.le (sub_nonneg.mpr hu)]

theorem vertexObstruction (x c y d a : ℝ) (h : a*x+c=y) (g : a*d+c=y)
    (e : x≠d) : a=0 := by
  have z : a*(x-d)=0 := by linear_combination h-g
  exact (mul_eq_zero.mp z).resolve_right (sub_ne_zero.mpr e)


-- Backward elimination at a free terminal vertex.
theorem eliminateClock (k t l r u : ℝ) (hk : 0<k)
    (h : k*(t-l-u)+k*(t-r-u)-(k*(t-l)+k*(t-r))=0) :
    u=0 := by
  have z : (-2*k)*u=0 := by linear_combination h
  exact (mul_eq_zero.mp z).resolve_left (mul_ne_zero (by norm_num) hk.ne')

theorem eliminateFrame (c b : ℝ) (hc : 0<c) (hb : 0<c+b)
    (norm : 1+2*c*b+b^2=1) : b=0 := by
  have z : b*(c+(c+b))=0 := by linear_combination norm
  exact (mul_eq_zero.mp z).resolve_right (add_pos hc hb).ne'

theorem triangularCut (P : ℕ → Prop) (N : ℕ) (last : P N)
    (step : ∀ i, i<N → P (i+1) → P i) : ∀ i, i≤N → P i := by
  induction N with
  | zero =>
    intro i hi
    simpa [Nat.eq_zero_of_le_zero hi] using last
  | succ n ih =>
    intro i hi
    rcases Nat.eq_or_lt_of_le hi with he | hl
    · exact he.symm ▸ last
    · exact ih (step n (Nat.lt_succ_self n) last)
        (fun j hj => step j (Nat.lt_succ_of_lt hj)) i (Nat.le_of_lt_succ hl)

theorem midpointEquation (k l s n w : ℝ) (hl : 0<l)
    (h : k*s+l*n=0) (hw : w=k/l) : n= -w*s := by
  rw [hw]
  field_simp
  linarith

theorem powerCounterexample (k l : ℝ) (hk : 0<k) (hl : k<l) :
    (k/l)^2 < k/l := by
  have a := div_pos hk (lt_trans hk hl)
  have b := (div_lt_one (lt_trans hk hl)).mpr hl
  nlinarith

theorem noTilt (k l m n : ℝ) (h : k<l) (p : 0<k*m+n) (q : 0<l*m+n)
    (eq : k/(l)=(k*m+n)/(l*m+n)) (hk : 0<k) : n=0 ∧ 0<m := by
  have e := (div_eq_div_iff (lt_trans hk h).ne' q.ne').mp eq
  have z : (l-k)*n=0 := by linear_combination -e
  have t := (mul_eq_zero.mp z).resolve_left (sub_pos.mpr h).ne'
  rw [t, add_zero] at p
  exact ⟨t,pos_of_mul_pos_right p hk.le⟩


theorem elasticity (k l a b p q x y : ℝ) (ha : 0<a) (hb : 0<b)
    (hx : x≠0) (current : a*x=b*y) (route : k*p*x=l*q*y) :
    k*p/a=l*q/b := by
  rw [div_eq_div_iff ha.ne' hb.ne']
  apply mul_right_cancel₀ hx
  linear_combination b*route-l*q*current

theorem logSlope (A : ℝ → ℝ) (k p : ℝ) (hk : 0<k) (ha : 0<A k)
    (hd : DifferentiableAt ℝ A k) (he : k*deriv A k/A k=p) :
    HasDerivAt (fun s => Real.log (A s)-p*Real.log s) 0 k := by
  have a := (Real.hasDerivAt_log ha.ne').comp k hd.hasDerivAt
  have b := (Real.hasDerivAt_log hk.ne').const_mul p
  have c : (A k)⁻¹*deriv A k-p*k⁻¹=0 := by
    rw [← he]
    field_simp
    ring
  simpa [Pi.sub_def, Function.comp_def, c] using a.sub b

theorem equalOrderImpossible (a b c d : ℝ) (ha : 0<a) (hc : 0<c)
    (ab : a<b) (dc : d<c) (eq : a*d=b*c) : False := by
  have f := mul_lt_mul_of_pos_left dc ha
  have g := mul_lt_mul_of_pos_right ab hc
  exact ne_of_lt (lt_trans f g) eq


theorem axisDerivative (i j d z : ℝ) (hd : 0<d)
    (h : i*(-d-d)=j*(d*z+d*z)) : j*z= -i := by
  apply mul_left_cancel₀ hd.ne'
  linear_combination -h/2

theorem singleExpansion (i j z a b : ℝ) (hij : i<j)
    (path : j*z= -i) (station : i*a+b+z*(j*a+b)=0) : b=0 := by
  have h : (j-i)*b=0 := by
    linear_combination j*station-(j*a+b)*path
  exact (mul_eq_zero.mp h).resolve_left (sub_pos.mpr hij).ne'

end CutAction

#print axioms CutAction.scaleGap
#print axioms CutAction.secants
#print axioms CutAction.signs
#print axioms CutAction.affineMiddle
#print axioms CutAction.threeLevels
#print axioms CutAction.removeTilt
#print axioms CutAction.jointRotation
#print axioms CutAction.priceDerivative
#print axioms CutAction.priceValue
#print axioms CutAction.clockDerivative
#print axioms CutAction.pairedClock
#print axioms CutAction.compensation
#print axioms CutAction.passCost
#print axioms CutAction.retuneFails
#print axioms CutAction.vertexObstruction
#print axioms CutAction.eliminateClock
#print axioms CutAction.eliminateFrame
#print axioms CutAction.triangularCut
#print axioms CutAction.midpointEquation
#print axioms CutAction.powerCounterexample
#print axioms CutAction.noTilt
#print axioms CutAction.elasticity
#print axioms CutAction.logSlope
#print axioms CutAction.equalOrderImpossible
#print axioms CutAction.axisDerivative
#print axioms CutAction.singleExpansion
