import Mathlib.Basic.Complex.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/- Algebra used by the dual-rail clock construction. The continuous propagator,
unitary dilation and Duhamel remainder are given in the written proof. -/
namespace Relational
open Complex
noncomputable section

-- The real two by two action [[a,-b],[b,a]] on (x,-i*x).
theorem oriented (a b : ℝ) (x : ℂ) :
    (a:ℂ)*x - b*(-I*x) = ((a:ℂ) + I*b)*x ∧
    (b:ℂ)*x + a*(-I*x) = -I*(((a:ℂ) + I*b)*x) := by
  constructor
  · ring
  · linear_combination (b:ℂ)*x * Complex.I_sq

-- Each row of an arbitrary finite unitary works on complex amplitudes.
theorem rowLift {ι : Type*} [Fintype ι] (A v : ι → ℂ) :
    (∑ j, ((A j).re:ℂ)*(v j)) - (∑ j, ((A j).im:ℂ)*(-I*v j)) =
        ∑ j, A j*v j ∧
    (∑ j, ((A j).im:ℂ)*(v j)) + (∑ j, ((A j).re:ℂ)*(-I*v j)) =
        -I*(∑ j, A j*v j) := by
  constructor
  · rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [(oriented _ _ _).1, mul_comm I, Complex.re_add_im]
  · rw [← Finset.sum_add_distrib, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [(oriented _ _ _).2, mul_comm I, Complex.re_add_im]

-- Swapping the sign of Y and time direction conjugates the amplitude.
def intensity (a b : ℂ) (s : ℝ) := Complex.normSq (a + s*I*b)

theorem timePair (a b : ℂ) (s : ℝ) :
    intensity (star a) (star b) s = intensity a b (-s) := by
  unfold intensity
  rw [← Complex.normSq_conj (a + ((-s:ℝ):ℂ)*I*b)]
  simp

theorem timeEven (a b : ℂ) :
    (intensity a b 1 + intensity (star a) (star b) 1)/2 =
    (intensity a b (-1) + intensity (star a) (star b) (-1))/2 := by
  rw [timePair,timePair,neg_neg,add_comm]

-- Product of reports on different launches with the same unknown sign.
section Laws
variable {ι : Type*} [Fintype ι]
def mean (p f : ι → ℝ) := ∑ i, p i*f i
def mix (p r : ι → ℝ) (i : ι) := (p i+r i)/2
def productLaw (p r : ι → ℝ) (i j : ι) := p i*r j
def joint (w : ι → ι → ℝ) (f : ι → ℝ) :=
    ∑ i, ∑ j, w i j*(f i*f j)

theorem pairMean (p r f : ι → ℝ) :
    joint (productLaw p r) f = mean p f * mean r f := by
  unfold joint productLaw mean
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem commonSign (p r f : ι → ℝ) :
    joint (fun i j => (p i*p j+r i*r j)/2) f =
      ((mean p f)^2+(mean r f)^2)/2 := by
  rw [sq,sq,← pairMean,← pairMean]
  unfold joint productLaw
  rw [← Finset.sum_add_distrib,div_eq_mul_inv,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_add_distrib,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem independentSign (p r f : ι → ℝ) :
    joint (productLaw (mix p r) (mix p r)) f =
      ((mean p f + mean r f)/2)^2 := by
  have eq : mean (mix p r) f = (mean p f + mean r f)/2 := by
    unfold mean mix
    rw [← Finset.sum_add_distrib,div_eq_mul_inv,Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [pairMean,eq,sq]

theorem twoLaunches (p r f : ι → ℝ) (q : ℝ)
    (hp : mean p f = q) (hr : mean r f = -q) (hq : 3*q^2=1) :
    joint (fun i j => (p i*p j+r i*r j)/2) f = 1/3 ∧
    joint (productLaw (mix p r) (mix p r)) f = 0 := by
  rw [commonSign, independentSign,hp,hr]
  constructor
  · nlinarith
  · ring
end Laws

-- A protected readout needs k+1 nearest-neighbour hops to re-enter the writer.
section Propagation
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable (H : Matrix ι ι ℂ) (pos : ι → ℕ)
variable (edge : ∀ i j, pos i+1<pos j → H i j=0)
include edge

theorem band (n : ℕ) (i j : ι) (gap : pos i+n<pos j) :
    (H^n) i j=0 := by
  induction n generalizing i j with
  | zero =>
    have neq : i ≠ j := by intro h; rw [h] at gap; omega
    simp [neq]
  | succ n ih =>
    rw [pow_succ, Matrix.mul_apply]
    apply Finset.sum_eq_zero
    intro x _
    by_cases g : pos i+n<pos x
    · rw [ih i x g,zero_mul]
    · rw [edge x j (by omega),mul_zero]

theorem protectedPolynomial (k m : ℕ) (a : ℕ → ℂ) (i j : ι)
    (writer : pos i<m) (ready : m+k≤pos j) :
    ∑ n ∈ Finset.range (k+1), a n*(H^n) i j = 0 := by
  apply Finset.sum_eq_zero
  intro n hn
  rw [Finset.mem_range] at hn
  rw [band H pos edge n i j (by omega),mul_zero]
end Propagation

theorem sixSiteExample : ((2:ℝ)^7/5040)^2 < 0.000645 := by norm_num

-- A diagonal cross Gram matrix in two mixing bases must be scalar.
theorem commonOverlap {ι : Type*} [Fintype ι] [DecidableEq ι]
    (O T : Matrix ι ι ℂ) (a b : ι → ℂ)
    (left : O*T=1) (dense : ∀ i j, O i j ≠ 0)
    (gram : T*(Matrix.diagonal a * O) = Matrix.diagonal b) (i j : ι) :
    a i = b j := by
  have h := congrArg (fun M => O*M) gram
  change O*(T*(Matrix.diagonal a * O)) = O*Matrix.diagonal b at h
  rw [← Matrix.mul_assoc,left,Matrix.one_mul] at h
  have k := congrArg (fun M : Matrix ι ι ℂ => M i j) h
  change (Matrix.diagonal a * O) i j = (O * Matrix.diagonal b) i j at k
  rw [Matrix.diagonal_mul, Matrix.mul_diagonal,mul_comm (O i j)] at k
  exact mul_right_cancel₀ (dense i j) k

theorem routeTrace {ι : Type*} [Fintype ι] (n : ℕ) (C z : ℂ)
    (c : ι → ℂ) (card : Fintype.card ι=2^n)
    (trace : z=∑ i, C^n * c i) (unit : ∀ i, ‖c i‖ ≤ 1) :
    ‖z‖ ≤ (2*‖C‖)^n := by
  rw [trace]
  calc
    _ ≤ ∑ i, ‖C^n * c i‖ := norm_sum_le _ _
    _ ≤ ∑ _i : ι, ‖C‖^n := by
      apply Finset.sum_le_sum
      intro i _
      rw [norm_mul,norm_pow]
      exact mul_le_of_le_one_right (pow_nonneg (norm_nonneg C) n) (unit i)
    _ = _ := by simp [card,mul_pow]

theorem exactCatalyst (z d : ℝ) (pos : 0 ≤ z) (sep : d < 1)
    (bound : z ≤ d*z) : z = 0 := by
  by_contra nz
  have h := mul_lt_mul_of_pos_right sep (lt_of_le_of_ne pos (Ne.symm nz))
  linarith

end
end Relational

#print axioms Relational.oriented
#print axioms Relational.rowLift
#print axioms Relational.timePair
#print axioms Relational.timeEven
#print axioms Relational.pairMean
#print axioms Relational.commonSign
#print axioms Relational.independentSign
#print axioms Relational.twoLaunches
#print axioms Relational.band
#print axioms Relational.protectedPolynomial
#print axioms Relational.sixSiteExample
#print axioms Relational.commonOverlap
#print axioms Relational.routeTrace
#print axioms Relational.exactCatalyst
