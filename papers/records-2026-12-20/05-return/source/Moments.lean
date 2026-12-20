import Mathlib

/-!
# Recovering the two signed slopes from one preparation

The physical hypothesis is that four moments are those of the SAME two
real poles with positive weights. This file proves algebraic recovery and
a deterministic perturbation bound. It does not infer the two-pole
hypothesis from four numbers, or specify how an experiment reads them.
-/
noncomputable section
namespace TwoPole

structure Record where
  m0 : ℝ
  m1 : ℝ
  m2 : ℝ
  m3 : ℝ

def moment (A B r l : ℝ) (j : ℕ) := A*r^j + B*l^j

def data (A B r l : ℝ) : Record :=
  ⟨moment A B r l 0, moment A B r l 1, moment A B r l 2, moment A B r l 3⟩

def D (m : Record) := m.m0*m.m2 - m.m1*m.m1
def N (m : Record) := m.m0*m.m3 - m.m1*m.m2
def Q (m : Record) := m.m1*m.m3 - m.m2*m.m2
def slopeSum (m : Record) := N m / D m
def slopeProduct (m : Record) := Q m / D m

variable {A B r l ε : ℝ}

theorem variance (A B r l : ℝ) :
    D (data A B r l) = A*B*(r-l)^2 := by
  simp only [D, data, moment]
  ring

theorem variance_pos (ha : 0 < A) (hb : 0 < B) (hr : 0 < r) (hl : l < 0) :
    0 < D (data A B r l) := by
  rw [variance]
  exact mul_pos (mul_pos ha hb) (sq_pos_of_pos (sub_pos.mpr (hl.trans hr)))

theorem numerator_sum (A B r l : ℝ) :
    N (data A B r l) = (r+l)*D (data A B r l) := by
  rw [variance]
  simp only [N, data, moment]
  ring

theorem numerator_product (A B r l : ℝ) :
    Q (data A B r l) = (r*l)*D (data A B r l) := by
  rw [variance]
  simp only [Q, data, moment]
  ring

theorem recovery (ha : 0 < A) (hb : 0 < B) (hr : 0 < r) (hl : l < 0) :
    slopeSum (data A B r l) = r+l ∧ slopeProduct (data A B r l) = r*l := by
  have hp := (variance_pos ha hb hr hl).ne'
  exact ⟨(div_eq_iff hp).mpr (numerator_sum _ _ _ _),
    (div_eq_iff hp).mpr (numerator_product _ _ _ _)⟩

/-- Reciprocity is a vanishing mixed minor, even for unequal weights. -/
theorem zero_drift (ha : 0 < A) (hb : 0 < B) (hr : 0 < r) (hl : l < 0) :
    N (data A B r l) = 0 ↔ r = -l := by
  rw [numerator_sum, mul_eq_zero, or_iff_left (variance_pos ha hb hr hl).ne']
  constructor <;> intro h <;> linarith

/-- The first moment alone can be zero without reciprocity. -/
theorem balanced_example :
    (data (2/3) (1/3) (1/2) (-1)).m1 = 0 ∧
      slopeSum (data (2/3) (1/3) (1/2) (-1)) = -1/2 := by
  norm_num [slopeSum, D, N, data, moment]

/-! ## Stability using the measured denominator -/

def Close (m y : Record) (e : ℝ) : Prop :=
  |y.m0-m.m0| ≤ e ∧ |y.m1-m.m1| ≤ e ∧ |y.m2-m.m2| ≤ e ∧ |y.m3-m.m3| ≤ e

def budget (e : ℝ) := 4*e + 2*e^2

theorem moment_bound (ha : 0 ≤ A) (hb : 0 ≤ B) (hm : A+B ≤ 1)
    (hr : |r| ≤ 1) (hl : |l| ≤ 1) (j : ℕ) : |moment A B r l j| ≤ 1 := by
  unfold moment
  refine (abs_add_le _ _).trans (le_trans ?_ hm)
  rw [abs_mul, abs_mul, abs_of_nonneg ha, abs_of_nonneg hb, abs_pow, abs_pow]
  exact add_le_add (mul_le_of_le_one_right ha (pow_le_one₀ (abs_nonneg _) hr))
    (mul_le_of_le_one_right hb (pow_le_one₀ (abs_nonneg _) hl))

theorem product_error {x y a b : ℝ} (hx : |x| ≤ 1) (hy : |y| ≤ 1)
    (ha : |a-x| ≤ ε) (hb : |b-y| ≤ ε) :
    |a*b - x*y| ≤ 2*ε + ε^2 := by
  have he := (abs_nonneg _).trans ha
  have hy' : |b| ≤ ε+1 := by
    calc
      |b| = |(b-y)+y| := by rw [sub_add_cancel]
      _ ≤ _ := (abs_add_le _ _).trans (add_le_add hb hy)
  calc
    |a*b - x*y| = |(a-x)*b + x*(b-y)| := by congr 1; ring
    _ ≤ |(a-x)*b| + |x*(b-y)| := abs_add_le _ _
    _ ≤ ε*(ε+1)+1*ε := by
      rw [abs_mul, abs_mul]
      exact add_le_add (mul_le_mul ha hy' (abs_nonneg _) he)
        (mul_le_mul hx hb (abs_nonneg _) zero_le_one)
    _ = _ := by ring

theorem minor_error {x y z t a b c d : ℝ}
    (hx : |x| ≤ 1) (hy : |y| ≤ 1) (hz : |z| ≤ 1) (ht : |t| ≤ 1)
    (ha : |a-x| ≤ ε) (hb : |b-y| ≤ ε) (hc : |c-z| ≤ ε) (hd : |d-t| ≤ ε) :
    |(a*b-c*d)-(x*y-z*t)| ≤ budget ε := by
  rw [show a*b-c*d-(x*y-z*t) = (a*b-x*y)-(c*d-z*t) by ring]
  refine (abs_sub _ _).trans ?_
  exact (add_le_add (product_error hx hy ha hb) (product_error hz ht hc hd)).trans
    (by unfold budget; linarith)

theorem minor_bounds (ha : 0 ≤ A) (hb : 0 ≤ B) (hm : A+B ≤ 1)
    (hr : |r| ≤ 1) (hl : |l| ≤ 1)
    {y : Record} (close : Close (data A B r l) y ε) :
    |D y - D (data A B r l)| ≤ budget ε ∧
    |N y - N (data A B r l)| ≤ budget ε ∧
    |Q y - Q (data A B r l)| ≤ budget ε := by
  have w := moment_bound ha hb hm hr hl
  obtain ⟨c0,c1,c2,c3⟩ := close
  exact ⟨minor_error (w 0) (w 2) (w 1) (w 1) c0 c2 c1 c1,
    minor_error (w 0) (w 3) (w 1) (w 2) c0 c3 c1 c2,
    minor_error (w 1) (w 3) (w 2) (w 2) c1 c3 c2 c2⟩

theorem ratio_error {n d a b s e : ℝ}
    (dn : |a-n| ≤ e) (dd : |b-d| ≤ e) (eq : n=s*d) (hs : |s| ≤ 1)
    (pos : 0 < b) : |a/b-s| ≤ 2*e/b := by
  have step : a/b-s = ((a-n)+s*(d-b))/b := by rw [eq]; field_simp; ring
  rw [step, abs_div, abs_of_pos pos]
  refine div_le_div_of_nonneg_right ((abs_add_le _ _).trans ?_) pos.le
  rw [abs_mul, abs_sub_comm d b]
  exact (add_le_add dn (mul_le_mul hs dd (abs_nonneg _) zero_le_one)).trans
    (by linarith)

/-- No upper bound on measured magnitudes is needed. A positive measured
determinant allows direct a posteriori error bounds even with small weights. -/
theorem stability (ha : 0 ≤ A) (hb : 0 ≤ B) (hm : A+B ≤ 1)
    (hr : 0 < r) (hr1 : r ≤ 1) (hl : l < 0) (hl1 : -1 ≤ l)
    {y : Record} (close : Close (data A B r l) y ε) (pos : 0 < D y) :
    |slopeSum y - (r+l)| ≤ 2*budget ε/D y ∧
    |slopeProduct y - r*l| ≤ 2*budget ε/D y := by
  have ar : |r| ≤ 1 := by rwa [abs_of_pos hr]
  have al : |l| ≤ 1 := by rw [abs_of_neg hl]; linarith
  obtain ⟨dd,dn,dq⟩ := minor_bounds ha hb hm ar al close
  have hs : |r+l| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  have hp : |r*l| ≤ 1 := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg r) al).trans ar
  exact ⟨ratio_error dn dd (numerator_sum _ _ _ _) hs pos,
    ratio_error dq dd (numerator_product _ _ _ _) hp pos⟩

theorem reject_zero (ha : 0 ≤ A) (hb : 0 ≤ B) (hm : A+B ≤ 1)
    (hr : |r| ≤ 1) (hl : |l| ≤ 1) {y : Record}
    (close : Close (data A B r l) y ε) (reject : budget ε < |N y|) : r ≠ -l := by
  intro e
  have h := (minor_bounds ha hb hm hr hl close).2.1
  rw [numerator_sum, show r+l=0 by linarith, zero_mul, sub_zero] at h
  exact (not_lt_of_ge h) reject

/-! ## The fifth moment checks the support of a positive finite measure
Only slopes with nonzero weight in this preparation can be detected.
Coincident slopes are one point of support even with multiple channels.
-/

def poly (t s z : ℝ) := z^2 - t*z + s
def squareRead (m : Record) (fourth t s : ℝ) :=
  fourth - 2*t*m.m3 + (t^2+2*s)*m.m2 - 2*t*s*m.m1 + s^2*m.m0
def residual (m : Record) (fourth : ℝ) :=
  fourth - slopeSum m * m.m3 + slopeProduct m * m.m2

theorem orthogonal (m : Record) (hd : D m ≠ 0) :
    m.m2 - slopeSum m * m.m1 + slopeProduct m * m.m0 = 0 ∧
    m.m3 - slopeSum m * m.m2 + slopeProduct m * m.m1 = 0 := by
  unfold slopeSum slopeProduct
  constructor <;> field_simp <;> unfold D N Q <;> ring

theorem square_fitted (m : Record) (fourth : ℝ) (hd : D m ≠ 0) :
    squareRead m fourth (slopeSum m) (slopeProduct m) = residual m fourth := by
  obtain ⟨a,b⟩ := orthogonal m hd
  unfold squareRead residual
  linear_combination slopeProduct m * a - slopeSum m * b

variable {ι : Type} [Fintype ι]

def observed (w x : ι → ℝ) : Record :=
  ⟨∑ i, w i, ∑ i, w i * x i, ∑ i, w i * x i ^ 2, ∑ i, w i * x i ^ 3⟩
def fourthMoment (w x : ι → ℝ) := ∑ i, w i * x i ^ 4

theorem square_sum (w x : ι → ℝ) (t s : ℝ) :
    squareRead (observed w x) (fourthMoment w x) t s =
      ∑ i, w i * poly t s (x i) ^ 2 := by
  simp only [squareRead, observed, fourthMoment, Finset.mul_sum,
    ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold poly
  ring

theorem guard_identity (w x : ι → ℝ) (hd : D (observed w x) ≠ 0) :
    residual (observed w x) (fourthMoment w x) =
      ∑ i, w i * poly (slopeSum (observed w x)) (slopeProduct (observed w x)) (x i) ^ 2 := by
  rw [← square_fitted _ _ hd, square_sum]

theorem guard_nonneg (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hd : D (observed w x) ≠ 0) :
    0 ≤ residual (observed w x) (fourthMoment w x) := by
  rw [guard_identity w x hd]
  exact Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (sq_nonneg _))

theorem guard_zero (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hd : D (observed w x) ≠ 0) :
    residual (observed w x) (fourthMoment w x) = 0 ↔
    ∀ i, 0 < w i →
      poly (slopeSum (observed w x)) (slopeProduct (observed w x)) (x i) = 0 := by
  rw [guard_identity w x hd, Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (hw i) (sq_nonneg _))]
  constructor
  · intro h i hi
    exact sq_eq_zero_iff.mp ((mul_eq_zero.mp (h i (Finset.mem_univ _))).resolve_left hi.ne')
  · intro h i _
    rcases (hw i).eq_or_lt with hi | hi
    · rw [← hi, zero_mul]
    · rw [h i hi, zero_pow (by decide : 2 ≠ 0), mul_zero]

theorem two_distinct (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hd : D (observed w x) ≠ 0) :
    ∃ i j, 0 < w i ∧ 0 < w j ∧ x i ≠ x j := by
  by_contra! h
  apply hd
  simp only [D, observed, sub_eq_zero, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rcases (hw i).eq_or_lt with hi | hi
  · rw [← hi]; ring
  rcases (hw j).eq_or_lt with hj | hj
  · rw [← hj]; ring
  rw [h i j hi hj]
  ring

theorem exactly_two (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hd : D (observed w x) ≠ 0)
    (zero : residual (observed w x) (fourthMoment w x) = 0) :
    ∃ i j, 0 < w i ∧ 0 < w j ∧ x i ≠ x j ∧
      ∀ k, 0 < w k → x k = x i ∨ x k = x j := by
  obtain ⟨i,j,hi,hj,hij⟩ := two_distinct w x hw hd
  have h := (guard_zero w x hw hd).mp zero
  have eq : x i + x j = slopeSum (observed w x) := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr hij)
    have a := h i hi
    have b := h j hj
    unfold poly at a b
    linear_combination a - b
  refine ⟨i,j,hi,hj,hij,fun k hk => ?_⟩
  have a := h i hi
  have b := h k hk
  rw [← eq] at a b
  unfold poly at a b
  have z : (x k - x i)*(x k - x j) = 0 := by linear_combination b - a
  exact (mul_eq_zero.mp z).imp sub_eq_zero.mp sub_eq_zero.mp

def remote (x : ι → ℝ) (a b δ : ℝ) : Finset ι := by
  classical
  exact Finset.univ.filter (fun i => δ ≤ |x i - a| ∧ δ ≤ |x i - b|)

/-- A polynomial test for any two proposed real roots. They need not
have been fitted to this exact measure. -/
theorem remote_bound (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (a b : ℝ) {δ : ℝ} (pos : 0 < δ) :
    (∑ i ∈ remote x a b δ, w i) * δ^4 ≤
      squareRead (observed w x) (fourthMoment w x) (a+b) (a*b) := by
  classical
  rw [square_sum, Finset.sum_mul]
  have p (y : ℝ) : poly (a+b) (a*b) y = (y-a)*(y-b) := by unfold poly; ring
  refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.subset_univ (remote x a b δ)) (fun i _ _ => mul_nonneg (hw i) (sq_nonneg _)))
  refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hw i)
  unfold remote at hi
  obtain ⟨ha,hb⟩ := (Finset.mem_filter.mp hi).2
  have h := mul_le_mul ha hb pos.le (abs_nonneg _)
  rw [← abs_mul, ← sq] at h
  rw [p, show δ^4 = (δ^2)^2 by ring, ← sq_abs ((x i-a)*(x i-b))]
  exact pow_le_pow_left₀ (sq_nonneg _) h _

theorem square_error {m y : Record} {d e : ℝ} (close : Close m y ε) (last : |e-d| ≤ ε)
    (t s : ℝ) :
    |squareRead m d t s - squareRead y e t s| ≤ ε*(1+|t|+|s|)^2 := by
  obtain ⟨c0,c1,c2,c3⟩ := close
  have he := (abs_nonneg _).trans last
  rw [abs_sub_comm]
  calc
    _ = |(e-d) - 2*t*(y.m3-m.m3) + (t^2+2*s)*(y.m2-m.m2) -
         2*t*s*(y.m1-m.m1) + s^2*(y.m0-m.m0)| := by
           unfold squareRead
           congr 1
           ring
    _ ≤ |e-d| + |2*t*(y.m3-m.m3)| + |(t^2+2*s)*(y.m2-m.m2)| +
        |2*t*s*(y.m1-m.m1)| + |s^2*(y.m0-m.m0)| := by
          refine (abs_add_le _ _).trans (add_le_add ?_ le_rfl)
          refine (abs_sub _ _).trans (add_le_add ?_ le_rfl)
          refine (abs_add_le _ _).trans (add_le_add ?_ le_rfl)
          exact abs_sub _ _
    _ ≤ ε + 2*|t| *ε + (|t|^2+2*|s|)*ε + 2*|t| * |s| *ε + |s|^2*ε := by
          have bds : |t^2 + 2*s| ≤ |t|^2+2*|s| := by
            have h := abs_add_le (t^2) (2*s)
            rw [abs_of_nonneg (sq_nonneg t), abs_mul,
                abs_of_pos (by norm_num : (0:ℝ) < 2)] at h
            rw [sq_abs]
            exact h
          simp only [abs_mul, abs_pow, abs_of_pos (by norm_num : (0:ℝ) < 2)]
          gcongr
    _ = _ := by ring

theorem noisy_guard (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) {y : Record} {e a b δ : ℝ}
    (close : Close (observed w x) y ε) (last : |e-fourthMoment w x| ≤ ε) (hd : D y ≠ 0)
    (hs : a+b = slopeSum y) (hp : a*b = slopeProduct y) (pos : 0 < δ) :
    (∑ i ∈ remote x a b δ, w i) ≤
       (residual y e + ε*(1+|slopeSum y|+|slopeProduct y|)^2) / δ^4 := by
  rw [le_div_iff₀ (pow_pos pos 4)]
  refine (remote_bound w x hw a b pos).trans ?_
  have h := (abs_le.mp (square_error close last (slopeSum y) (slopeProduct y))).2
  rw [square_fitted y e hd] at h
  rw [hs, hp]
  linarith only [h]

#print axioms orthogonal
#print axioms square_fitted
#print axioms square_sum
#print axioms guard_identity
#print axioms guard_nonneg
#print axioms guard_zero
#print axioms two_distinct
#print axioms exactly_two
#print axioms remote_bound
#print axioms square_error
#print axioms noisy_guard
#print axioms variance
#print axioms variance_pos
#print axioms numerator_sum
#print axioms numerator_product
#print axioms recovery
#print axioms zero_drift
#print axioms balanced_example
#print axioms moment_bound
#print axioms product_error
#print axioms minor_error
#print axioms minor_bounds
#print axioms ratio_error
#print axioms stability
#print axioms reject_zero
end TwoPole
