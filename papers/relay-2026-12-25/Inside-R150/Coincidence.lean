import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Coincidence
open Finset

/-- Two affine response readings with an unknown common offset. -/
theorem elapsed (a b p q x y z : ℝ) (first : a*p=x*z+b) (last : a*q=y*z+b) :
    a*(q-p)=(y-x)*z := by linear_combination last - first

/-- From the two interval records to both rest-line slopes. -/
theorem recover (A B u v : ℝ) (fast : A*v=u) (middle : B*(v-1)=u-1)
    (sep : B≠A) : v=(B-1)/(B-A) ∧ u=A*(B-1)/(B-A) := by
  have h : v*(B-A)=B-1 := by linarith
  constructor
  · exact (eq_div_iff (sub_ne_zero.mpr sep)).mpr h
  · rw [← fast,mul_div_assoc, ← (eq_div_iff (sub_ne_zero.mpr sep)).mpr h]

theorem unresolved (A B u v : ℝ) (fast : A*v=u) (middle : B*(v-1)=u-1)
    (tied : B=A) : A=1 ∧ u=v := by
  subst B
  have ha : A=1 := by linarith
  exact ⟨ha, by rw [ha,one_mul] at fast; exact fast.symm⟩

theorem noThird (A u v : ℝ) (positive : 0 < v) (fast : A*v=u)
    (same : u=v) : A=1 := by
  have h : (A-1)*v = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right positive.ne')

theorem ratioInjective (l r s v w : ℝ) (span : l<r) (hs : 0<s)
    (hv : l<v) (hw : l<w)
    (same : (r-v)/(s*(v-l))=(r-w)/(s*(w-l))) : v=w := by
  have hv' : 0 < v-l := by linarith
  have hw' : 0 < w-l := by linarith
  field_simp at same
  have h : (r-l)*(v-w)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr span.ne'))

/-- A finite error bound needs only the two measured return gaps. -/
theorem margin (A B u v x y : ℝ) (fast : |A*v-u|≤x)
    (middle : |B*(v-1)-(u-1)|≤y) :
    |v*(B-A)-(B-1)|≤x+y := by
  obtain ⟨a,b⟩ := abs_le.mp fast
  obtain ⟨c,d⟩ := abs_le.mp middle
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem sample (u v : ℝ) (fast : 2*v=u) (middle : 4*(v-1)=u-1) :
    u=3 ∧ v=3/2 := by constructor <;> linarith

/-- Four cells with weights 2,1,1,2. The interior slope in raw coordinates is 1/3. -/
theorem cells (a b c d e : ℝ) (rest : c+d+e=a+b) :
    2*a ≤ 3*c ∨ 2*a ≤ 3*d ∨ 2*b ≤ 3*d ∨ 2*b ≤ 3*e := by
  rcases le_or_gt (2*a) (3*c) with h|h1
  · exact .inl h
  right
  rcases le_or_gt (2*a) (3*d) with h|h2
  · exact .inl h
  right
  rcases le_or_gt (2*b) (3*d) with h|h3
  · exact .inl h
  right
  linarith

variable {I J : Type*} [Fintype I] [Fintype J]

/-- Coupling weights transfer a local inequality to a comparison of total readings. -/
theorem weighted (w : I → J → ℝ) (a : I → ℝ) (b : J → ℝ) (m n q : ℝ)
    (row : ∀ i, ∑ j, w i j = m) (col : ∀ j, ∑ i, w i j = n)
    (tested : ∀ i j, w i j * b j ≤ w i j * (q*a i)) :
    n * (∑ j, b j) ≤ m * q * (∑ i, a i) := by
  have h : (∑ i, ∑ j, w i j * b j) ≤ ∑ i, ∑ j, w i j * (q*a i) :=
    sum_le_sum (fun i _ => sum_le_sum (fun j _ => tested i j))
  rw [sum_comm] at h
  simp_rw [← sum_mul, row, col, ← mul_sum] at h
  rwa [mul_assoc]

theorem midpoint (x y z u ε : ℝ) (left : |y-x-u| ≤ ε)
    (right : |z-y-u| ≤ ε) : |y-(x+z)/2| ≤ ε := by
  obtain ⟨l,r⟩ := abs_le.mp left
  obtain ⟨l',r'⟩ := abs_le.mp right
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem recursiveBound (E : ℕ → ℝ) (δ R : ℝ) (start : E 0 ≤ R)
    (step : ∀ n, E (n+1) ≤ δ + E n / 2) (n : ℕ) :
    E n ≤ 2*δ+(R-2*δ)*(1/2)^n := by
  induction n with
  | zero => rw [pow_zero]; linarith
  | succ k ih => rw [pow_succ]; linarith [step k]

/-- The general index r is the ratio of the two stationary echo durations. -/
theorem targetForm (A B u v : ℝ) (fast : A*v=u) (middle : B*(v-1)=u-1) :
    (B-1)*(v-1) = (A-1)*v := by linarith

/-- A stationary relay's 3/2 echo ratio forces this inequality
    in the relay's description, for every positive leading stretch. -/
theorem relaySide (A B : ℝ) (ha : 1<A) (ratio : 2*B=3*A-1) :
    B^2 < A^3 := by
  have witness : 4*(A^3-B^2)=(A-1)^2*(4*A-1) := by
    linear_combination -(2*B+3*A-1)*ratio
  have p : 0 < (A-1)^2*(4*A-1) := by
    have : 0 < A-1 := by linarith
    have : 0 < 4*A-1 := by linarith
    positivity
  linarith

theorem senderSide (A B : ℝ) (ha : 1<A) (hu : A<3) (ratio : (3-A)*B=2*A) :
    A^3 < B^2 := by
  have witness : (3-A)^2*(B^2-A^3)=A^2*(A-1)^2*(4-A) := by
    linear_combination ((3-A)*B+2*A)*ratio
  have p : 0 < A^2*(A-1)^2*(4-A) := by
    have : 0 < A := by linarith
    have : 0 < A-1 := by linarith
    have : 0 < 4-A := by linarith
    positivity
  exact sub_pos.mp (pos_of_mul_pos_right (witness.symm ▸ p) (sq_nonneg _))

theorem nested (q₀ p₀ p₁ q₁ k d A B : ℝ)
    (h : 0<d) (lt : q₀ < p₀) (gt : p₁ < q₁)
    (p : p₁-p₀=A*k*d) (q : q₁-q₀=B*k*d) (hk : 0<k) : A < B := by
  apply lt_of_not_ge
  intro hh
  have u := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hh hk.le) h.le
  linarith

theorem orderTest (q₀ p₀ p₁ q₁ d A B : ℝ)
    (h : 0<d) (lt : q₀ < p₀) (gt : p₁ < q₁)
    (p : p₁-p₀=A^3*d) (q : q₁-q₀=B^2*d)
    (ha : 1<A) (ratio : 2*B=3*A-1) : False := by
  have u := mul_lt_mul_of_pos_right (relaySide A B ha ratio) h
  linarith

/-- Compare two routes with exchanged near/far delays. -/
theorem exchange (n m c r x y b d : ℝ) :
    n*(c*y+b)+m*(r*x+d) - (n*(c*x+b)+m*(r*y+d)) = (y-x)*(n*c-m*r) := by ring

theorem duration (c r x y t u : ℝ) (first : c*x+t=r*y+u)
    (later : c*y+t=r*x+u) (pos : y>x) (hc : 0<c) (hr : 0<r) : False := by
  nlinarith [mul_pos (sub_pos.mpr pos) (add_pos hc hr)]

theorem travel (L u v j D t lag : ℝ)
    (o : L<u) (i : v<j) :
    let t₁ := (D+(j-u)*t)/(j-v)
    let received := (D+(v-L)*(t₁+lag))/(u-L)
    (u-L)*(j-v)*received = (v-L)*(j-u)*t + D*(j-L)+(v-L)*(j-v)*lag := by
  have hu : 0 < u-L := by linarith
  have hv : 0 < j-v := by linarith
  dsimp
  field_simp
  ring

end Coincidence
#print axioms Coincidence.elapsed
#print axioms Coincidence.recover
#print axioms Coincidence.unresolved
#print axioms Coincidence.noThird
#print axioms Coincidence.ratioInjective
#print axioms Coincidence.margin
#print axioms Coincidence.sample
#print axioms Coincidence.cells
#print axioms Coincidence.weighted
#print axioms Coincidence.midpoint
#print axioms Coincidence.recursiveBound
#print axioms Coincidence.targetForm
#print axioms Coincidence.relaySide
#print axioms Coincidence.senderSide
#print axioms Coincidence.nested
#print axioms Coincidence.orderTest
#print axioms Coincidence.exchange
#print axioms Coincidence.duration
#print axioms Coincidence.travel
