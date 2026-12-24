import Edge
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Finite ladder, conditioned records and the isolated memory.
   The file starts at the real scalar reductions stated in the paper. -/
namespace Witness
open Real
noncomputable section
variable {ι : Type*} (J : Finset ι)

theorem pairMajorant (a b r s : ℝ) (hr : 0 < r) (hs : 0 < s) :
    2 * (a*b) ≤ a^2/r*s + b^2/s*r := by
  field_simp
  nlinarith only [sq_nonneg (a*s-b*r)]

theorem ladder (A : ι → ι → ℝ) (x y : ι → ℝ) (g : ℝ)
    (pos : ∀ i ∈ J, 0 < y i)
    (nonneg : ∀ i ∈ J, ∀ j ∈ J, 0 ≤ A i j)
    (symm : ∀ i j, A i j = A j i)
    (eig : ∀ i ∈ J, ∑ j ∈ J, A i j * y j = g * y i)
    (unit : ∑ i ∈ J, x i ^ 2 = 1) :
    ∑ i ∈ J, ∑ j ∈ J, A i j * (x i * x j) ≤ g := by
  let T := fun i j => (x i)^2/y i * (A i j * y j)
  have total : ∑ i ∈ J, ∑ j ∈ J, T i j = g := by
    calc
      _ = ∑ i ∈ J, g * (x i)^2 := by
        apply Finset.sum_congr rfl
        intro i hi
        unfold T
        rw [← Finset.mul_sum, eig i hi]
        have hy := pos i hi
        field_simp
      _ = g := by rw [← Finset.mul_sum, unit, mul_one]
  have step : 2*(∑ i ∈ J, ∑ j ∈ J, A i j * (x i*x j)) ≤ g+g := by
    calc
      _ ≤ ∑ i ∈ J, ∑ j ∈ J, (T i j + T j i) := by
        rw [Finset.mul_sum]
        apply Finset.sum_le_sum
        intro i hi
        rw [Finset.mul_sum]
        apply Finset.sum_le_sum
        intro j hj
        unfold T
        rw [symm j i]
        have h := mul_le_mul_of_nonneg_left (pairMajorant (x i) (x j) (y i) (y j)
          (pos i hi) (pos j hj)) (nonneg i hi j hj)
        linarith only [h]
      _ = g+g := by
        have swap : ∑ i ∈ J, ∑ j ∈ J, T j i = g := by
          rw [Finset.sum_comm]
          exact total
        simp only [Finset.sum_add_distrib, total, swap]
  linarith only [step]

theorem sineRow (t a : ℝ) :
    (sin (t-a) + sin (t+a))/2 = cos a * sin t := by
  rw [sin_sub,sin_add]
  ring

theorem optimal (q g b v : ℝ)
    (ab : q = g*b) (av : q = g*v) (unit : q^2+b^2+v^2≤1) :
    (2+g^2)*q^2 ≤ g^2 := by
  have e : g^2*b^2 = q^2 := by rw [← mul_pow, ← ab]
  have f : g^2*v^2 = q^2 := by rw [← mul_pow, ← av]
  linarith only [mul_le_mul_of_nonneg_left unit (sq_nonneg g),e,f]

theorem angular (g w D : ℝ)
    (unit : (2+g^2)*w^2=1)
    (cap : (g*(g*w)+w)^2+(1+g^2)*w^2+D^2 ≤ 1+g^2) :
    D=0 := by
  have l : (g*(g*w)+w)^2+(1+g^2)*w^2=1+g^2 := by
    linear_combination (1+g^2)*unit
  nlinarith only [cap,l,sq_nonneg D]

def loss (a b v x y z : ℝ) := 1-(a*x+b*y+v*z)

theorem alignment (a b v x y z : ℝ)
    (unit : a^2+b^2+v^2=1) (cap : x^2+y^2+z^2≤1) :
    (x-a)^2+(y-b)^2+(z-v)^2 ≤ 2*loss a b v x y z := by
  unfold loss
  linarith only [unit,cap]

theorem posterior (p x y z : ι → ℝ) (a b v : ℝ)
    (nonneg : ∀ i ∈ J, 0≤p i)
    (mass : ∑ i ∈ J, p i=1)
    (unit : a^2+b^2+v^2=1)
    (cap : ∀ i ∈ J, (x i)^2+(y i)^2+(z i)^2≤1)
    (h1 : ∑ i ∈ J, p i*x i=a)
    (h2 : ∑ i ∈ J, p i*y i=b)
    (h3 : ∑ i ∈ J, p i*z i=v)
    (i : ι) (hi : i ∈ J) (hp : 0<p i) :
    x i=a ∧ y i=b ∧ z i=v := by
  let t := fun j => p j * loss a b v (x j) (y j) (z j)
  have total : ∑ j ∈ J, t j = 0 := by
    calc
      _ = ∑ j ∈ J, (p j-(a*(p j*x j)+b*(p j*y j)+v*(p j*z j))) := by
        apply Finset.sum_congr rfl
        intro j _
        unfold t loss
        ring
      _ = 0 := by
        simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
          h1,h2,h3,mass]
        linarith only [unit]
  have low : ∀ j ∈ J, 0≤t j := by
    intro j hj
    apply mul_nonneg (nonneg j hj)
    nlinarith only [alignment _ _ _ _ _ _ unit (cap j hj),sq_nonneg (x j-a),
      sq_nonneg (y j-b),sq_nonneg (z j-v)]
  have step : t i ≤ 0 := total ▸ Finset.single_le_sum low hi
  have bound : loss a b v (x i) (y i) (z i) ≤ 0 := by
    by_contra! bad
    exact (not_lt_of_ge step) (mul_pos hp bad)
  have h := alignment _ _ _ _ _ _ unit (cap i hi)
  have h0 := sq_nonneg (x i-a)
  have h4 := sq_nonneg (y i-b)
  have h5 := sq_nonneg (z i-v)
  exact ⟨by nlinarith only [bound,h,h0,h4,h5],by nlinarith only [bound,h,h0,h4,h5],
    by nlinarith only [bound,h,h0,h4,h5]⟩

theorem robustSign (p score : ι → ℝ) (correct : ι → Prop) [DecidablePred correct]
    (a b v g D c U L : ℝ)
    (pos : ∀ i ∈ J, 0≤p i) (mass : ∑ i ∈ J,p i=1)
    (lower : ∀ i ∈ J, (if correct i then U else L) ≤ score i)
    (av : ∑ i ∈ J, p i*score i = D+c*v)
    (cap : (g*a+b)^2+(1+g^2)*v^2+D^2≤1+g^2) (sep : L<U) :
    (U-c*v-sqrt (1+g^2-(g*a+b)^2-(1+g^2)*v^2))/(U-L) ≤ Edge.error J p correct := by
  have h := Edge.weightedWitness J p correct U L score pos mass lower
  rw [av] at h
  have hd : D ≤ sqrt (1+g^2-(g*a+b)^2-(1+g^2)*v^2) := by
    calc
      _ ≤ |D| := le_abs_self _
      _ = sqrt (D^2) := (Real.sqrt_sq_eq_abs D).symm
      _ ≤ _ := Real.sqrt_le_sqrt (by linarith only [cap])
  apply (div_le_iff₀ (sub_pos.mpr sep)).2
  linarith only [h,hd]

theorem finiteSign (p score : ι → ℝ) (correct : ι → Prop) [DecidablePred correct]
    (g w D c U L : ℝ) (unit : (2+g^2)*w^2=1)
    (pos : ∀ i ∈ J, 0≤p i) (mass : ∑ i ∈ J,p i=1)
    (lower : ∀ i ∈ J, (if correct i then U else L) ≤ score i)
    (av : ∑ i ∈ J, p i*score i = D+c*w)
    (cap : (g*(g*w)+w)^2+(1+g^2)*w^2+D^2 ≤ 1+g^2) (sep : L<U) :
    (U-c*w)/(U-L) ≤ Edge.error J p correct := by
  have h := Edge.weightedWitness J p correct U L score pos mass lower
  rw [av,angular g w D unit cap] at h
  apply (div_le_iff₀ (sub_pos.mpr sep)).2
  linarith only [h]

theorem label (p score : ι → ℝ) (correct : ι → Prop) [DecidablePred correct]
    (k w S L e : ℝ)
    (pos : ∀ i ∈ J, 0≤p i) (mass : ∑ i ∈ J,p i=1)
    (lower : ∀ i ∈ J, (if correct i then S else L) ≤ score i)
    (av : ∑ i ∈ J, p i*score i = k*w)
    (support : k*w≤(1-e)*S+e*L) (sep : L<S) :
    e ≤ Edge.error J p correct := by
  have h := Edge.weightedWitness J p correct S L score pos mass lower
  rw [av] at h
  by_contra! bad
  nlinarith only [h,support,mul_pos (sub_pos.mpr bad) (sub_pos.mpr sep)]

theorem attain (u t x y w c : ℝ) (pos : 0<u+t)
    (mix : (x-w)*t+(y-w)*u=0) (sep : -t+c*y<u+c*x) :
    ((u+c*x)-c*w)/((u+c*x)-(-t+c*y))=u/(u+t) := by
  apply (div_eq_div_iff (ne_of_gt (sub_pos.mpr sep)) (ne_of_gt pos)).2
  linear_combination c*mix

theorem atZero (m n e x y u t c w : ℝ)
    (mass : m+n+e=1) (mx : m+n*x+e*y=w) (md : n*u=e*t)
    (touch : u+c*x=c) (sep : -t+c*y<c) :
    (c-c*w)/(c-(-t+c*y))=e := by
  apply (div_eq_iff (ne_of_gt (sub_pos.mpr sep))).2
  linear_combination -c*mass+c*mx-n*touch+md

def h (g c z : ℝ) := 1 + g*(sin z*sinh z-cos z*cosh z) - c*Edge.denominator z
theorem turning (g c z : ℝ) :
    HasDerivAt (h g c) (2*cosh z*(g*sin z-c*cos z)) z := by
  have hn := Edge.numeratorSlope z
  have hd := Edge.denominatorSlope z
  have h1 := (((hn.const_sub 1).const_mul (-g)).const_add 1).sub (hd.const_mul c)
  convert h1 using 1
  · funext x
    simp only [Pi.sub_apply,h,Edge.numerator]
    ring
  · ring

end
end Witness

#print axioms Witness.pairMajorant
#print axioms Witness.ladder
#print axioms Witness.sineRow
#print axioms Witness.optimal
#print axioms Witness.angular
#print axioms Witness.alignment
#print axioms Witness.posterior
#print axioms Witness.robustSign
#print axioms Witness.finiteSign
#print axioms Witness.label
#print axioms Witness.attain
#print axioms Witness.atZero
#print axioms Witness.turning
