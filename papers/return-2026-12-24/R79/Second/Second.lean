import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
  R79. Two successive visibilities after reducing the instrument to a cone.
  The covariant-channel reduction and the implementation are written arguments.
  Here A₀=(a,0), A₁=(x,y), B₀=(z,w), B₁=(0,b), with both squared
  norms at site j equal to pⱼ. Allowed visibility pairs are downward closed.
-/
namespace Second
open Finset
noncomputable section

structure Pair (p₀ p₁ a b x y z w u v : ℝ) : Prop where
  a0 : 0 ≤ a
  b0 : 0 ≤ b
  x0 : 0 ≤ x
  y0 : 0 ≤ y
  z0 : 0 ≤ z
  w0 : 0 ≤ w
  mass : p₀ + p₁ = 1
  left : a^2 = p₀
  right : b^2 = p₁
  outA : x^2+y^2 = p₁
  outB : z^2+w^2 = p₀
  first : u ≤ x*z + y*w
  second : 2*v ≤ a*x + b*w

def feasible (u v : ℝ) : Prop :=
  0 ≤ u ∧ 0 ≤ v ∧ ∃ p₀ p₁ a b x y z w, Pair p₀ p₁ a b x y z w u v

def target := Real.sqrt 3 / 4

theorem target_sq : target^2 = 3/16 := by
  unfold target
  rw [div_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)]
  norm_num

theorem target_pos : 0 < target := by unfold target; positivity

-- An exact supporting plane with positive coefficients for both tasks.
theorem localSquare (r a x z : ℝ) (hr : r^2=3) :
    3*x^2+3*z^2+3*a^2/2-2*r*x*(a+z) =
      (r*x-a-z)^2+(a-2*z)^2/2 := by
  linear_combination -x^2*hr

theorem localBound (r a x z : ℝ) (hr : r^2=3) :
    2*r*x*(a+z) ≤ 3*x^2+3*z^2+3*a^2/2 := by
  linarith only [localSquare r a x z hr, sq_nonneg (r*x-a-z),sq_nonneg (a-2*z)]

variable {p₀ p₁ a b x y z w u v : ℝ}

theorem supportingPlane (h : Pair p₀ p₁ a b x y z w u v) :
    u+2*v ≤ 3*target := by
  let r := Real.sqrt 3
  have hr : r^2=3 := Real.sq_sqrt (by norm_num)
  have hp : 0 < 2*r := by unfold r; positivity
  have comb : u+2*v ≤ x*(a+z)+w*(b+y) := by linarith only [h.first,h.second]
  change u+2*v ≤ 3*(r/4)
  apply (mul_le_mul_iff_right₀ hp).mp
  linarith only [mul_le_mul_of_nonneg_left comb hp.le, localBound r a x z hr,
    localBound r b w y hr,h.mass,h.outA,h.outB,h.left,h.right,hr]

theorem minimumBound (h : Pair p₀ p₁ a b x y z w u v) :
    min u v ≤ target := by
  linarith only [min_le_left u v, min_le_right u v, supportingPlane h]

-- Equality forces the shorter two legs and both populations.
theorem forcedSplit (h : Pair p₀ p₁ a b x y z w u v)
    (hu : target ≤ u) (hv : target ≤ v) :
    p₀ = 1/2 ∧ p₁ = 1/2 ∧ 2*z=a ∧ 2*y=b ∧ u=target ∧ v=target := by
  let r := Real.sqrt 3
  have hr : r^2=3 := Real.sq_sqrt (by norm_num)
  have hp : 0 < 2*r := by unfold r; positivity
  have comb : 3*(r/4) ≤ x*(a+z)+w*(b+y) := by
    change r/4 ≤ u at hu
    change r/4 ≤ v at hv
    linarith only [h.first,h.second,hu,hv]
  have zero : (r*x-a-z)^2+(a-2*z)^2/2+(r*w-b-y)^2+(b-2*y)^2/2 ≤ 0 := by
    linarith only [mul_le_mul_of_nonneg_left comb hp.le, localSquare r a x z hr,
      localSquare r b w y hr,h.mass,h.outA,h.outB,h.left,h.right,hr]
  have hn := sq_nonneg (r*x-a-z)
  have hm := sq_nonneg (r*w-b-y)
  have hz : a-2*z=0 := by
    apply sq_eq_zero_iff.mp
    linarith only [zero,hn,hm,sq_nonneg (b-2*y),sq_nonneg (a-2*z)]
  have hy : b-2*y=0 := by
    apply sq_eq_zero_iff.mp
    linarith only [zero,hn,hm,sq_nonneg (b-2*y),sq_nonneg (a-2*z)]
  have hx : r*x-a-z=0 := by
    apply sq_eq_zero_iff.mp
    linarith only [zero,hn,hm,sq_nonneg (b-2*y),sq_nonneg (a-2*z)]
  have ex : r*x=3*z := by linarith only [hx,hz]
  have ha : a=2*z := by linarith only [hz]
  have hb : b=2*y := by linarith only [hy]
  have ex₂ := congrArg (fun t : ℝ => t^2) ex
  simp only [mul_pow,hr] at ex₂
  have left := h.left
  have right := h.right
  rw [ha] at left
  rw [hb] at right
  have m := supportingPlane h
  exact ⟨by linarith only [h.mass,h.outA,left,right,ex₂],
    by linarith only [h.mass,h.outA,left,right,ex₂],ha.symm,hb.symm,
    by linarith only [hu,hv,m],by linarith only [hu,hv,m]⟩

theorem attained : feasible target target := by
  let t := Real.sqrt (1/2)
  have ht : t^2=1/2 := Real.sq_sqrt (by norm_num)
  have hp := target_pos
  refine ⟨hp.le,hp.le,1/2,1/2,t,t,2*target*t,t/2,t/2,2*target*t,?_⟩
  have norm : (2*target*t)^2+(t/2)^2=1/2 := by
    rw [mul_pow,mul_pow,div_pow,ht,target_sq]
    norm_num
  have hn : 0≤t := Real.sqrt_nonneg _
  constructor
  · exact hn
  · exact hn
  · positivity
  · positivity
  · positivity
  · positivity
  · norm_num
  · exact ht
  · exact ht
  · exact norm
  · linarith only [norm]
  · linarith only [congrArg (fun s : ℝ => 2*target*s) ht]
  · linarith only [congrArg (fun s : ℝ => 4*target*s) ht]

theorem bestEqual : feasible target target ∧
    ∀ t : ℝ, feasible t t → t ≤ target := by
  refine ⟨attained,?_⟩
  rintro t ⟨_,_,_,_,_,_,_,_,_,_,h⟩
  linarith only [supportingPlane h]

-- Scalar cone certificates for arbitrary ladder sizes.
theorem coneIff (r x y : ℝ) (hr : 0≤r) (hx : 0≤x) (hy : 0≤y) :
    (2*r)^2+(x^2-y^2)^2 ≤ (x^2+y^2)^2 ↔ r≤x*y := by
  have h : (2*r)^2+(x^2-y^2)^2 ≤ (x^2+y^2)^2 ↔ r^2≤(x*y)^2 := by
    constructor <;> intro e <;> linarith only [e]
  exact h.trans (sq_le_sq₀ hr (mul_nonneg hx hy))

theorem weightedEdge (u v x y : ℝ) (hu : 0<u) (hv : 0<v) :
    2*x*y ≤ v/u*x^2 + u/v*y^2 := by
  field_simp
  linarith only [sq_nonneg (v*x-u*y)]

theorem dotSquare (x y z w : ℝ) :
    (x*z+y*w)^2+(x*w-y*z)^2 = (x^2+y^2)*(z^2+w^2) := by ring

-- Complete two-level frontier in squared coordinates.  No angle parameter needed.
theorem cap (h : Pair p₀ p₁ a b x y z w u v) (hu : 0≤u) (hv : 0≤v) :
    u^2 ≤ 1/4 ∧ 4*v^2 ≤ 1/2 + Real.sqrt (1/4-u^2) := by
  have hc : 0≤a*b := mul_nonneg h.a0 h.b0
  have hle : a*b ≤ 1/2 := by
    linarith only [h.mass,h.left,h.right,sq_nonneg (a-b)]
  have hsq : (a*b)^2 ≤ (1/2:ℝ)^2 := (sq_le_sq₀ hc (by norm_num)).mpr hle
  have hd := dotSquare x y z w
  rw [h.outA,h.outB,← h.right,← h.left] at hd
  have hx : u^2 ≤ (x*z+y*w)^2 := (sq_le_sq₀ hu (hu.trans h.first)).mpr h.first
  have det : (x*w-y*z)^2 ≤ 1/4-u^2 := by linarith only [hx,hd,hsq]
  have root : x*w-y*z ≤ Real.sqrt (1/4-u^2) :=
    (le_abs_self _).trans (by rw [← Real.sqrt_sq_eq_abs]; exact Real.sqrt_le_sqrt det)
  have hcross : 2*(a*b)*(x*w-y*z) ≤ Real.sqrt (1/4-u^2) :=
    calc
      _ ≤ 2*(a*b)*Real.sqrt (1/4-u^2) := by gcongr
      _ ≤ _ := by
        linarith only [mul_nonneg (sub_nonneg.mpr hle) (Real.sqrt_nonneg (1/4-u^2))]
  have e : 2*(a*b)^2 + 2*(a*b)*(x*w-y*z) - (a*x+b*w)^2 = (a*y-b*z)^2 := by
    linear_combination -a^2*h.outA - b^2*h.outB + a^2*h.right + b^2*h.left
  have hv₂ := (sq_le_sq₀ (by linarith only [hv] : 0≤2*v)
      (by linarith only [hv,h.second] : 0≤a*x+b*w)).mpr h.second
  exact ⟨by linarith only [det,sq_nonneg (x*w-y*z)],
    by linarith only [e,hcross,hv₂,hsq,sq_nonneg (a*y-b*z)]⟩

theorem frontier (hu : 0≤u) (hv : 0≤v) :
    feasible u v ↔ u^2 ≤ 1/4 ∧ 4*v^2 ≤ 1/2 + Real.sqrt (1/4-u^2) := by
  constructor
  · rintro ⟨_,_,_,_,_,_,_,_,_,_,h⟩
    exact cap h hu hv
  rintro ⟨U,V⟩
  let d := Real.sqrt (1/4-u^2)
  have dn : 0≤d := Real.sqrt_nonneg _
  have ds : d^2=1/4-u^2 := Real.sq_sqrt (sub_nonneg.mpr U)
  have dp : d≤1/2 := by nlinarith only [ds,sq_nonneg u,dn]
  let t := Real.sqrt (1/2)
  let x := Real.sqrt (1/4+d/2)
  let z := Real.sqrt (1/4-d/2)
  have tn : 0≤t := Real.sqrt_nonneg _
  have xn : 0≤x := Real.sqrt_nonneg _
  have zn : 0≤z := Real.sqrt_nonneg _
  have ts : t^2=1/2 := Real.sq_sqrt (by norm_num)
  have xs : x^2=1/4+d/2 := Real.sq_sqrt (by linarith only [dn])
  have zs : z^2=1/4-d/2 := Real.sq_sqrt (by linarith only [dp])
  refine ⟨hu,hv,1/2,1/2,t,t,x,z,z,x,tn,tn,xn,zn,zn,xn,by norm_num,ts,ts,
    by linarith only [xs,zs],by linarith only [xs,zs],?_,?_⟩
  · apply (sq_le_sq₀ hu (by positivity : 0 ≤ x*z+z*x)).mp
    rw [mul_comm z x, ← two_mul,mul_pow,mul_pow,xs,zs]
    linarith only [ds]
  · apply (sq_le_sq₀ (by positivity : 0 ≤ 2*v)
      (by positivity : 0 ≤ t*x+t*x)).mp
    rw [← two_mul,mul_pow,mul_pow,mul_pow,ts,xs]
    change 4*v^2 ≤ 1/2+d at V
    linarith only [V]

theorem coneSum {ι : Type*} (I : Finset ι) (r x y : ι → ℝ)
    (pos : ∀ i ∈ I, 0≤r i ∧ 0≤x i ∧ 0≤y i)
    (cone : ∀ i ∈ I, (2*r i)^2+((x i)^2-(y i)^2)^2 ≤ ((x i)^2+(y i)^2)^2) :
    ∑ i ∈ I, r i ≤ ∑ i ∈ I, x i*y i := by
  apply Finset.sum_le_sum
  intro i hi
  obtain ⟨hr,hx,hy⟩ := pos i hi
  exact (coneIff _ _ _ hr hx hy).mp (cone i hi)

-- Positive-vector upper certificate for a symmetric quadratic form.
-- The diagonal contribution d may have either sign.
theorem matrixCertificate {ι : Type*} (I : Finset ι) (M : ι → ι → ℝ)
    (x y diag : ι → ℝ) (R : ℝ)
    (sy : ∀ i ∈ I, ∀ j ∈ I, M i j = M j i)
    (nn : ∀ i ∈ I, ∀ j ∈ I, 0 ≤ M i j)
    (pos : ∀ i ∈ I, 0 < y i)
    (rows : ∀ i ∈ I, diag i*y i + ∑ j ∈ I, M i j*y j ≤ R*y i) :
    (∑ i ∈ I, diag i*(x i)^2) + (∑ i ∈ I, ∑ j ∈ I, M i j*x i*x j) ≤
      R*(∑ i ∈ I, (x i)^2) := by
  let P (i j : ι) := M i j * (y j/y i*(x i)^2)
  have symm : (∑ i ∈ I, ∑ j ∈ I, P j i) = ∑ i ∈ I, ∑ j ∈ I, P i j :=
    Finset.sum_comm
  have pairs : 2*(∑ i ∈ I, ∑ j ∈ I, M i j*x i*x j) ≤
      (∑ i ∈ I, ∑ j ∈ I, P i j) + (∑ i ∈ I, ∑ j ∈ I, P j i) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i hi
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro j hj
    unfold P
    rw [← sy i hi j hj]
    linarith only [mul_le_mul_of_nonneg_left
      (weightedEdge (y i) (y j) (x i) (x j) (pos i hi) (pos j hj)) (nn i hi j hj)]
  have total : (∑ i ∈ I, diag i*(x i)^2) + (∑ i ∈ I, ∑ j ∈ I, P i j) ≤
      R*(∑ i ∈ I, (x i)^2) := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i hi
    have hp := pos i hi
    have hp' : 0 ≤ (x i)^2/y i := by positivity
    have rwSum : (∑ j ∈ I, P i j) = (∑ j ∈ I, M i j*y j)*((x i)^2/y i) := by
      rw [Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro j _
      unfold P
      ring
    rw [rwSum]
    have e := mul_le_mul_of_nonneg_right (rows i hi) hp'
    have cancel : y i*((x i)^2/y i)=(x i)^2 := by field_simp
    rw [add_mul, mul_assoc (diag i), mul_assoc R, cancel] at e
    exact e
  linarith only [pairs,symm,total]

end
end Second

#print axioms Second.target_sq
#print axioms Second.target_pos
#print axioms Second.localSquare
#print axioms Second.localBound
#print axioms Second.supportingPlane
#print axioms Second.minimumBound
#print axioms Second.forcedSplit
#print axioms Second.attained
#print axioms Second.bestEqual
#print axioms Second.coneIff
#print axioms Second.weightedEdge
#print axioms Second.dotSquare
#print axioms Second.coneSum
#print axioms Second.cap
#print axioms Second.frontier
#print axioms Second.matrixCertificate
