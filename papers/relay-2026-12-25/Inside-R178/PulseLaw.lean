import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset Polynomial Lagrange
namespace PulseLaw

/- A rate s is represented by its negative z. W contains the union
   of the positive inverse couplings of the two competing models. -/
def response (W : Finset ℝ) (w : ℝ → ℝ) (z : ℝ) : ℝ :=
  ∑ x ∈ W, w x * (x - z)⁻¹

variable {W S Z : Finset ℝ} {w v : ℝ → ℝ}

theorem denominator {x : ℝ} (h : ∀ z ∈ Z, z < x) :
    0 < (nodal Z id).eval x := by
  rw [eval_nodal]
  exact prod_pos (fun z hz => sub_pos.mpr (h z hz))

theorem decompose {x : ℝ} (hx : ∀ z ∈ Z, z < x) (p : ℝ[X])
    (size : p.degree < (Z.card : WithBot ℕ)) :
    p.eval x / (nodal Z id).eval x =
      ∑ z ∈ Z, nodalWeight Z id z * (x - z)⁻¹ * p.eval z := by
  apply (div_eq_iff (denominator hx).ne').mpr
  rw [mul_comm]
  have inter := congrArg (fun f : ℝ[X] => f.eval x) (eq_interpolate (s := Z) (v := id) (Set.injOn_id _) size)
  exact inter.trans (eval_interpolate_not_at_node _ (fun z hz => (hx z hz).ne'))

theorem certificate (sep : ∀ x ∈ W, ∀ z ∈ Z, z < x)
    (w : ℝ → ℝ) (p : ℝ[X]) (size : p.degree < (Z.card : WithBot ℕ)) :
    ∑ x ∈ W, w x * (p.eval x / (nodal Z id).eval x) =
      ∑ z ∈ Z, (nodalWeight Z id z * p.eval z) * response W w z := by
  calc
    _ = ∑ x ∈ W, ∑ z ∈ Z, (nodalWeight Z id z * p.eval z) * (w x * (x-z)⁻¹) := by
      apply sum_congr rfl
      intro x hx
      rw [decompose (sep x hx) p size, Finset.mul_sum]
      apply sum_congr rfl
      intro z _
      ring
    _ = _ := by rw [sum_comm]; simp only [response, Finset.mul_sum]

theorem zeroOutside (sep : ∀ x ∈ W, ∀ z ∈ Z, z < x)
    (nn : ∀ x ∈ W, 0 ≤ w x) (size : 2*S.card < Z.card)
    (vanish : ∑ z ∈ Z, (nodalWeight Z id z * ((nodal S id)^2).eval z)
        * response W w z = 0) :
    ∀ x ∈ W, x ∉ S → w x = 0 := by
  have deg : ((nodal S id)^2).degree < (Z.card : WithBot ℕ) := by
    rw [degree_pow, degree_nodal, two_smul]
    change (S.card : WithBot ℕ) + ↑S.card < ↑Z.card
    rw [← Nat.cast_add]
    exact_mod_cast (show S.card + S.card < Z.card by omega)
  rw [← certificate sep w _ deg] at vanish
  simp only [eval_pow] at vanish
  have each := (sum_eq_zero_iff_of_nonneg (fun x hx =>
    mul_nonneg (nn x hx) (div_nonneg (sq_nonneg ((nodal S id).eval x))
      (denominator (sep x hx)).le))).mp vanish
  intro x hx hxs
  have ne : (nodal S id).eval x ≠ 0 := eval_nodal_not_at_node
    (fun j hj h => hxs (show x ∈ S by rw [h]; exact hj))
  exact (mul_eq_zero.mp (each x hx)).resolve_right
    (div_ne_zero (pow_ne_zero 2 ne) (denominator (sep x hx)).ne')

theorem identify (sep : ∀ x ∈ W, ∀ z ∈ Z, z < x)
    (nn : ∀ x ∈ W, 0 ≤ w x) (size : 2*S.card < Z.card)
    (support : ∀ x ∈ W, x ∉ S → v x = 0)
    (data : ∀ z ∈ Z, response W w z = response W v z) :
    ∀ x ∈ W, w x = v x := by
  have matchP : ∀ p : ℝ[X], p.degree < (Z.card : WithBot ℕ) →
      ∑ x ∈ W, w x * (p.eval x / (nodal Z id).eval x) =
      ∑ x ∈ W, v x * (p.eval x / (nodal Z id).eval x) := by
    intro p d
    rw [certificate sep w p d,certificate sep v p d]
    exact sum_congr rfl fun z hz => by rw [data z hz]
  have hw : ∀ x ∈ W, x ∉ S → w x = 0 := by
    apply zeroOutside sep nn size
    have deg : ((nodal S id)^2).degree < (Z.card : WithBot ℕ) := by
      rw [degree_pow, degree_nodal, two_smul, ← Nat.cast_add]
      exact_mod_cast (show S.card + S.card < Z.card by omega)
    rw [← certificate sep w _ deg, matchP _ deg]
    apply sum_eq_zero
    intro x hx
    by_cases h : x ∈ S
    · have h0 : (nodal S id).eval x = 0 := eval_nodal_at_node (v := id) h
      simp [h0]
    · rw [support x hx h, zero_mul]
  intro x hx
  by_cases h : x ∈ S
  · let p : ℝ[X] := nodal (S.erase x) id
    have d : p.degree < (Z.card : WithBot ℕ) := by
      unfold p
      rw [degree_nodal]
      exact_mod_cast (lt_of_le_of_lt card_erase_le (show S.card < Z.card by omega))
    have ne : p.eval x ≠ 0 := eval_nodal_not_at_node (fun j hj H =>
      (mem_erase.mp hj).1 (Eq.symm H))
    have e := matchP p d
    rw [sum_eq_single_of_mem x hx, sum_eq_single_of_mem x hx] at e
    · exact mul_right_cancel₀ (div_ne_zero ne (denominator (sep x hx)).ne') e
    all_goals
      intro y hy hne
      by_cases g : y ∈ S
      · have h0 : p.eval y = 0 := eval_nodal_at_node (v := id) (mem_erase.mpr ⟨hne,g⟩)
        simp [h0]
      · first | rw [hw y hy g, zero_mul] | rw [support y hy g, zero_mul]
  · rw [hw x hx h,support x hx h]


theorem switch (r c s : ℝ) (hr : r ≠ 0) (circle : c^2+s^2=1) :
    (2*c^2+(r*s)^2+(s/r)^2-2)/4 = (r-1/r)^2*s^2/4 := by
  field_simp
  linear_combination 2*r^2*circle

theorem kinetic (b s h r : ℝ) (hb : 0 ≤ b) (hs : 0 < s) (hh : 0 < h)
    (hr : r^2=(1+b*s)/(1+b*h)) :
    (r-1/r)^2 = (h-s)^2*b^2/((1+b*s)*(1+b*h)) := by
  have e : 0 < r^2 := by rw [hr]; positivity
  have hn : r ≠ 0 := by intro g; simp [g] at e
  rw [show r - 1/r = (r^2-1)/r by field_simp,div_pow,hr]
  field_simp
  ring

theorem echo (n u v : ℝ) (circle : u^2 + v^2 = 1) :
    ((1+n)-n*(u^2-v^2))^2 + (n*(2*u*v))^2 = 1 + 4*n*(1+n)*v^2 := by
  linear_combination (n^2*(u^2+v^2)-n^2-2*n) * circle

theorem frequency (s h b : ℝ) (hb : 0 < b) (hs : 0 < s) (hh : 0 < h) :
    b^2/((1+b*s)*(1+b*h)^2) = (b/(1+b*h)^2) * (1/b - (-s))⁻¹ := by
  rw [inv_eq_one_div, sub_neg_eq_add]
  field_simp

theorem excess (w n : ℝ) (hw : 1/2 ≤ w) (hn : n = 49/32*w) :
    81/32 ≤ 1 + 2*n := by linarith

theorem low (V n G : ℝ) (h : 81/32 ≤ 1 + 2*n) (hg : 1 ≤ G)
    (law : V^4 * ((1+2*n)^2 * G) = 1) : V < 63/100 := by
  by_contra! contra
  have a : (63/100 : ℝ)^4 ≤ V^4 := pow_le_pow_left₀ (by norm_num) contra 4
  have b : (81/32 : ℝ)^2 ≤ (1+2*n)^2 := pow_le_pow_left₀ (by norm_num) h 2
  have d : (63/100 : ℝ)^4*((81/32 : ℝ)^2*1) ≤ V^4*((1+2*n)^2*G) :=
    mul_le_mul a (mul_le_mul b hg (by norm_num) (sq_nonneg _)) (by norm_num) (by positivity)
  rw [law] at d
  norm_num at d

theorem separate (V est : ℝ) (err : |est - V| ≤ 18/100) :
    (V = 1 → 81/100 < est) ∧ (V < 63/100 → est < 81/100) := by
  rw [abs_le] at err
  constructor <;> intro h <;> linarith

theorem equalReadings (p q t u : ℝ) : p*t + q*u = q*u + p*t := add_comm _ _

def atom (s b : ℚ) : ℚ := b^2 / ((1+b*s)*(1+b)^2)
def oneField (s : ℚ) : ℚ := atom s 3
def twoFields (s : ℚ) : ℚ := atom s 9 + atom s (3/7)

theorem exactAlias :
    oneField (1/3) = 9/32 ∧ twoFields (1/3) = 9/32 ∧
    oneField (7/9) = 27/160 ∧ twoFields (7/9) = 27/160 ∧
    oneField (1/36) = 27/52 ∧ twoFields (1/36) = 1566/2125 := by
  norm_num [oneField,twoFields,atom]

theorem finiteEcho (n q V G : ℝ) (angle : 1/2 ≤ q) (pair : n = 49/32*q)
    (other : 1 ≤ G) (law : V^4 * ((1+4*n*(1+n))*G) = 1) :
    V < 63/100 := by
  apply low V n G (excess q n angle pair) other
  rw [show (1+2*n)^2=1+4*n*(1+n) by ring]
  exact law


/- Nonnegative weights w represent coupling squares. x is the cube of
   the ratio of propagation speeds. No nonzero length unit is selected. -/
def moments {ι : Type*} (I : Finset ι) (w x : ι → ℝ) (j : ℕ) : ℝ :=
  ∑ i ∈ I, w i * x i ^ j

variable {ι : Type*} {I : Finset ι} {w x : ι → ℝ}

theorem variance (I : Finset ι) (w x : ι → ℝ) :
    2 * (moments I w x 0 * moments I w x 2 - moments I w x 1 ^ 2) =
      ∑ i ∈ I, ∑ j ∈ I, w i * w j * (x i - x j)^2 := by
  have eq : ∀ i j, w i * w j * (x i - x j)^2 =
      w i * (w j * x j^2) + w i * x i^2 * w j - 2 * (w i*x i)*(w j*x j) := by
    intro i j
    ring
  simp only [eq, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul, moments, pow_zero, pow_one, mul_one]
  ring

theorem consistent (h : ∀ i ∈ I, 0 ≤ w i) :
    moments I w x 1 ^ 2 ≤ moments I w x 0 * moments I w x 2 := by
  have hn : 0 ≤ ∑ i ∈ I, ∑ j ∈ I, w i * w j * (x i - x j)^2 :=
    sum_nonneg fun i hi => sum_nonneg fun j hj =>
      mul_nonneg (mul_nonneg (h i hi) (h j hj)) (sq_nonneg _)
  rw [← variance] at hn
  linarith

theorem uniqueSpeed (h : ∀ i ∈ I, 0 < w i) :
    moments I w x 1 ^ 2 = moments I w x 0 * moments I w x 2 ↔
      ∀ i ∈ I, ∀ j ∈ I, x i = x j := by
  have nn : ∀ i ∈ I, ∀ j ∈ I, 0 ≤ w i*w j*(x i-x j)^2 := fun i hi j hj =>
    mul_nonneg (mul_nonneg (h i hi).le (h j hj).le) (sq_nonneg _)
  constructor
  · intro eq i hi j hj
    have z := (variance I w x).symm
    rw [eq,sub_self,mul_zero] at z
    have t := (sum_eq_zero_iff_of_nonneg (fun a ha => sum_nonneg (nn a ha))).mp z i hi
    have r := (sum_eq_zero_iff_of_nonneg (nn i hi)).mp t j hj
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp r).resolve_left
      (mul_pos (h i hi) (h j hj)).ne'))
  · intro eq
    have z := variance I w x
    have u : (∑ i ∈ I, ∑ j ∈ I, w i * w j * (x i - x j)^2) = 0 := by
      apply sum_eq_zero
      intro i hi
      apply sum_eq_zero
      intro j hj
      rw [eq i hi j hj]
      ring
    rw [u] at z
    linarith

theorem boundedSpread (I : Finset ι) (w x : ι → ℝ) (a b : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (bounds : ∀ i ∈ I, a ≤ x i ∧ x i ≤ b) :
    4*(moments I w x 0 * moments I w x 2 - moments I w x 1 ^ 2)
      ≤ (b-a)^2 * moments I w x 0 ^ 2 := by
  have h : 0 ≤ ∑ i ∈ I, w i * ((a+b)*x i - a*b - x i^2) := by
    apply sum_nonneg
    intro i hi
    apply mul_nonneg (hw i hi)
    nlinarith [(bounds i hi).1, (bounds i hi).2]
  have h1 : 0 ≤ (a+b)*moments I w x 1 - (a*b)*moments I w x 0 - moments I w x 2 := by
    simp only [moments, pow_zero, pow_one, mul_one, Finset.mul_sum,
      ← Finset.sum_sub_distrib]
    convert h using 1
    apply sum_congr rfl
    intro i _
    ring
  have h0 : 0 ≤ moments I w x 0 := by simpa [moments] using sum_nonneg hw
  have h2 := mul_nonneg h0 h1
  linarith only [show 0 ≤ 4 * (moments I w x 0 * ((a+b)*moments I w x 1 -
      (a*b)*moments I w x 0 - moments I w x 2)) +
      ((a+b)*moments I w x 0 - 2*moments I w x 1)^2 from
      add_nonneg (mul_nonneg (by norm_num) h2) (sq_nonneg _)]

/- Short.md. The central response amplitude divided by the harmonic
   mean of the two endpoint norms is w. u and v are unit vectors. -/
theorem harmonicGap (A C u v z : ℝ)
    (center : (A*u+C*v)*z = (A+C)*u*v) :
    (C*u^2+A*v^2-(A+C)*z^2)*(A*u+C*v)^2 =
    (u-v)^2*A*C*(A*u^2+2*(A+C)*u*v+C*v^2) := by
  linear_combination -(A+C)*((A*u+C*v)*z+(A+C)*u*v)*center

theorem threeSettings {A C : ℝ} (ha : 0 < A) (hc : 0 < C)
    (I : Finset ι) (u v z : ι → ℝ)
    (hu : ∀ i ∈ I, 0 < u i) (hv : ∀ i ∈ I, 0 < v i)
    (u1 : ∑ i ∈ I, u i ^ 2 = 1) (v1 : ∑ i ∈ I, v i ^ 2 = 1)
    (center : ∀ i ∈ I, (A*u i+C*v i)*z i = (A+C)*u i*v i) :
    (∑ i ∈ I, z i ^ 2) ≤ 1 ∧
    ((∑ i ∈ I, z i ^ 2) = 1 ↔ ∀ i ∈ I, u i = v i) := by
  let g (i : ι) := C*u i^2+A*v i^2-(A+C)*z i^2
  have gp : ∀ i ∈ I, 0 ≤ g i ∧ (g i = 0 ↔ u i = v i) := by
    intro i hi
    have a := hu i hi
    have b := hv i hi
    have d : 0 < (A*u i+C*v i)^2 := by positivity
    have c : 0 < A*C*(A*u i^2+2*(A+C)*u i*v i+C*v i^2) := by positivity
    have e : g i * (A*u i+C*v i)^2 =
        (u i-v i)^2*(A*C*(A*u i^2+2*(A+C)*u i*v i+C*v i^2)) := by
      unfold g
      rw [harmonicGap _ _ _ _ _ (center i hi)]
      ring
    constructor
    · apply nonneg_of_mul_nonneg_left _ d
      rw [e]
      exact mul_nonneg (sq_nonneg _) c.le
    · rw [← mul_eq_zero_iff_right d.ne',e,mul_eq_zero_iff_right c.ne',sq_eq_zero_iff,sub_eq_zero]
  have s : (∑ i ∈ I, g i) = (A+C)*(1-∑ i ∈ I, z i ^ 2) := by
    simp only [g, sum_sub_distrib, sum_add_distrib, ← mul_sum,u1,v1]
    ring
  have h := add_pos ha hc
  constructor
  · apply sub_nonneg.mp
    apply nonneg_of_mul_nonneg_right _ h
    rw [← s]
    exact sum_nonneg fun i hi => (gp i hi).1
  · rw [← sub_eq_zero, ← neg_sub, neg_eq_zero, ← mul_eq_zero_iff_left h.ne',← s,
        sum_eq_zero_iff_of_nonneg (fun i hi => (gp i hi).1)]
    exact forall_congr' fun i => forall_congr' fun hi => (gp i hi).2

theorem finiteMargin (a m c x y z : ℝ)
    (p : 0 < a+c) (la : a ≤ x) (ua : x ≤ 1113/1000*a)
    (lm : m ≤ y) (um : y ≤ 1113/1000*m)
    (lc : c ≤ z) (uc : z ≤ 1113/1000*c) :
    (2*m = a+c → 2*y < 23/20*(x+z)) ∧
    (13/10*(a+c) ≤ 2*m → 23/20*(x+z) < 2*y) := by
  constructor <;> intro eq <;> linarith

end PulseLaw
#print axioms PulseLaw.denominator
#print axioms PulseLaw.decompose
#print axioms PulseLaw.certificate
#print axioms PulseLaw.zeroOutside
#print axioms PulseLaw.identify
#print axioms PulseLaw.switch
#print axioms PulseLaw.kinetic
#print axioms PulseLaw.echo
#print axioms PulseLaw.frequency
#print axioms PulseLaw.excess
#print axioms PulseLaw.low
#print axioms PulseLaw.separate
#print axioms PulseLaw.equalReadings
#print axioms PulseLaw.exactAlias
#print axioms PulseLaw.finiteEcho
#print axioms PulseLaw.variance
#print axioms PulseLaw.consistent
#print axioms PulseLaw.uniqueSpeed
#print axioms PulseLaw.boundedSpread
#print axioms PulseLaw.harmonicGap
#print axioms PulseLaw.threeSettings
#print axioms PulseLaw.finiteMargin
