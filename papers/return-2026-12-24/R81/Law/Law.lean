import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The arrow test. The finite sums below use the scalar reductions in the paper.
   The expression for eadd is the one in R76, repeated to keep the build standalone. -/
namespace Law
noncomputable section

def eadd (x y : ℝ) := (x+y)/(1+x*y)

theorem split (p q : ℝ) :
    p*(1-q)-(1-p)*q=p-q ∧ p*(1-q)+(1-p)*q=p+q-2*p*q := by
  constructor <;> ring

theorem arrow (p q : ℝ) (den : 0<p+q-2*p*q) :
    (p-q)/(p+q-2*p*q) = eadd (2*p-1) (-(2*q-1)) := by
  have h : 0<1+(2*p-1)*(-(2*q-1)) := by linarith
  unfold eadd
  apply (div_eq_div_iff den.ne' h.ne').mpr
  ring

theorem exchange (x y aa bb ab : ℝ)
    (a : 2*aa=x^2) (b : 2*bb=y^2) (c : 2*ab=x*y) :
    2*(aa+bb-2*ab)=(x-y)^2 := by
  linarith only [a,b,c]

theorem magnitude (x y aa bb ab : ℝ)
    (a : 2*aa=x^2) (b : 2*bb=y^2) (c : 2*ab=x*y) :
    2*(aa+bb-2*ab)/(1-2*ab)^2=(eadd x (-y))^2 := by
  rw [exchange x y aa bb ab a b c,c]
  unfold eadd
  rw [div_pow,mul_neg,← sub_eq_add_neg,← sub_eq_add_neg]

theorem sameGain (p q g : ℝ) (hg : g≠0) :
    ((p-q)*g)/g=p-q := mul_div_cancel_right₀ _ hg

theorem threeFifths : eadd (2*(2/3)-1) (-(2*(1/3)-1))=3/5 := by
  norm_num [eadd]

theorem pooled (a b c d : ℝ) :
    |(a+c)-(b+d)| ≤ |a-b|+|c-d| := by
  rw [show a+c-(b+d)=(a-b)+(c-d) by ring]
  exact abs_add_le _ _

theorem eventBudget (u v e C m M : ℝ)
    (pos : 0<m) (non : 0≤M) (ratio : M=C*m)
    (cap : u ≤ M*e) (base : m*e ≤ v) : u ≤ C*v := by
  have hc : 0≤C := nonneg_of_mul_nonneg_left (ratio ▸ non) pos
  calc
    u ≤ M*e := cap
    _ = C*(m*e) := by rw [ratio,mul_assoc]
    _ ≤ C*v := mul_le_mul_of_nonneg_left base hc

theorem tvBound (a b u v C eps : ℝ) (hc : 0≤C)
    (h : u≤C*v) (x : a-u≤eps) (y : v-b≤eps) :
    a-C*b ≤ (1+C)*eps := by
  linarith only [h,x,mul_le_mul_of_nonneg_left y hc]

theorem redistribute (a b C : ℝ) (hc : 1≤C)
    (h : C*b<a) : let t := (a-C*b)/(1+C)
    0<t ∧ a-t=C*(b+t) ∧ a-t+(b+t)=a+b := by
  have den : 0<1+C := by linarith
  dsimp
  refine ⟨div_pos (sub_pos.mpr h) den, ?_, ?_⟩
  · have eq := div_mul_cancel₀ (a-C*b) den.ne'
    linarith only [eq]
  · ring

theorem tangent (x y t : ℝ) (ht : 0<t) :
    2*x*y ≤ x^2/t+t*y^2 := by
  field_simp
  nlinarith only [sq_nonneg (x-t*y)]

variable {ι : Type*} (J : Finset ι)

theorem dual (x y t : ι → ℝ) (u : ℝ) (ht : ∀ i ∈ J, 0<t i)
    (bound : ∑ i ∈ J, ((x i)^2/t i+t i*(y i)^2) ≤ 2*u) :
    ∑ i ∈ J, x i*y i ≤ u := by
  have aux : 2*(∑ i ∈ J, x i*y i) ≤ 2*u := by
    rw [Finset.mul_sum]
    exact le_trans (Finset.sum_le_sum (fun i hi => by
      simpa only [mul_assoc] using tangent (x i) (y i) (t i) (ht i hi))) bound
  linarith only [aux]

theorem deficit (x y : ι → ℝ)
    (a : ∑ i ∈ J, (x i)^2 = 1) (b : ∑ i ∈ J, (y i)^2 = 1) :
    ∑ i ∈ J, (x i-y i)^2=2*(1-∑ i ∈ J, x i*y i) := by
  calc
    _ = ∑ i ∈ J, ((x i)^2+(y i)^2-2*(x i*y i)) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,a,b]; ring

theorem weight (x y f M : ℝ) (lo : 0≤f) (hi : f≤M) :
    8*M^2*(f*(x^2-y^2)) ≤ 16*M^4*(x-y)^2+2*M^2*(x^2+y^2) := by
  have aux := mul_le_mul_of_nonneg_right ((sq_le_sq₀ lo (lo.trans hi)).mpr hi)
    (sq_nonneg (x+y))
  linarith only [aux, sq_nonneg (4*M^2*(x-y)-f*(x+y)),
    mul_nonneg (sq_nonneg M) (sq_nonneg (x-y))]

theorem lowerGap (x y f : ι → ℝ) (M : ℝ) (pos : 0<M)
    (a : ∑ i ∈ J, (x i)^2 = 1) (b : ∑ i ∈ J, (y i)^2 = 1)
    (lo : ∀ i ∈ J, 0≤f i) (hi : ∀ i ∈ J, f i≤M)
    (moment : ∑ i ∈ J, f i*((x i)^2-(y i)^2)=1) :
    1 ≤ 8*M^2*(1-∑ i ∈ J, x i*y i) := by
  have k := Finset.sum_le_sum (s:=J)
    (fun i hi' => weight (x i) (y i) (f i) M (lo i hi') (hi i hi'))
  rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,
    ← Finset.mul_sum, Finset.sum_add_distrib, moment, deficit J x y a b,a,b] at k
  apply le_of_mul_le_mul_left _ (show 0<M^2 by positivity)
  linarith only [k]

theorem potential (i n : ℝ) :
    i*(n-i)-((i-1)*(n-(i-1))+(i+1)*(n-(i+1)))/2=1 := by ring

theorem cap (i n : ℝ) : i*(n-i) ≤ n^2/4 := by
  nlinarith only [sq_nonneg (n-2*i)]

theorem polynomial (h z : ℝ) :
    ((h-1+z)^4+(h-1-z)^4)/2-h^4=
    (h-1)^4-h^4+6*(h-1)^2*z^2+z^4 := by ring

theorem rootStep (y h r : ℝ) (hy : 0≤y) (hh : 0<h) (hr : 0≤r)
    (a : -(r*h^2) ≤ y^2-h^4) (b : y^2-h^4 ≤ r*h^2) :
    (y-h^2)^2 ≤ r^2 := by
  have p : 0<y+h^2 := by positivity
  have l : -r ≤ y-h^2 := by
    apply le_of_mul_le_mul_right _ p
    linarith only [a,mul_nonneg hr hy]
  have u : y-h^2 ≤ r := by
    apply le_of_mul_le_mul_right _ p
    linarith only [b,mul_nonneg hr hy]
  nlinarith only [mul_nonneg (sub_nonneg.mpr u) (sub_nonneg.mpr l)]

theorem upperGap (n Z gain : ℝ) (hn : 0<n) (hz : n^9 ≤ 630*Z)
    (bound : 2*Z*(1-gain) ≤ 64*n^5) (lg : gain≤1) :
    n^4*(1-gain) ≤ 20160 := by
  apply le_of_mul_le_mul_left _ (show 0<n^5 by positivity)
  linarith only [mul_le_mul_of_nonneg_right hz (sub_nonneg.mpr lg), bound]

end
end Law

#print axioms Law.split
#print axioms Law.arrow
#print axioms Law.exchange
#print axioms Law.magnitude
#print axioms Law.sameGain
#print axioms Law.threeFifths
#print axioms Law.pooled
#print axioms Law.eventBudget
#print axioms Law.tvBound
#print axioms Law.redistribute
#print axioms Law.tangent
#print axioms Law.dual
#print axioms Law.deficit
#print axioms Law.weight
#print axioms Law.lowerGap
#print axioms Law.potential
#print axioms Law.cap
#print axioms Law.polynomial
#print axioms Law.rootStep
#print axioms Law.upperGap
