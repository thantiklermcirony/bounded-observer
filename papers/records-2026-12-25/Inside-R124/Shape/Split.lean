import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/- Normalized quadratic label costs, uniform hidden refinements, and
   the alternative monotone additive rule on uniform alphabets. -/
namespace Split
open Real
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def D (i j : ι) : ℝ := if i = j then 0 else 4
def cost (p : ι → ℝ) : ℝ := (∑ i, ∑ j, p i*p j*D i j)/2
def purity (p : ι → ℝ) : ℝ := ∑ i, p i^2

theorem row (p : ι → ℝ) (one : ∑ i, p i = 1) (i : ι) :
    (∑ j, p i*p j*D i j) = 4*p i-4*p i^2 := by
  have h : (∑ j, p i*p j*D i j) =
      ∑ j, (4*p i*p j - if i = j then 4*p i^2 else 0) := by
    apply Finset.sum_congr rfl
    intro j _
    unfold D
    split
    · rename_i e
      subst j
      ring
    · ring
  rw [h,Finset.sum_sub_distrib,← Finset.mul_sum,one]
  simp

theorem purity_formula (p : ι → ℝ) (one : ∑ i, p i = 1) :
    cost p = 2*(1-purity p) := by
  unfold cost purity
  simp_rw [row p one]
  rw [Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,one]
  ring

def uniform (k : ℕ) (_ : Fin k) : ℝ := 1/k

theorem uniform_mass (k : ℕ) (hk : 0 < k) : ∑ i, uniform k i = 1 := by
  simp [uniform,show (k:ℝ) ≠ 0 by positivity]

theorem uniform_cost (k : ℕ) (hk : 0 < k) : cost (uniform k) = 2*(1-1/(k:ℝ)) := by
  rw [purity_formula _ (uniform_mass k hk)]
  simp [purity,uniform]
  field_simp

def refineLaw (p : ι → ℝ) (k : ℕ) (a : ι × Fin k) : ℝ := p a.1/k

omit [Fintype ι] [DecidableEq ι] in
theorem marginal (p : ι → ℝ) (k : ℕ) (hk : 0 < k) (i : ι) :
    ∑ j, refineLaw p k (i,j) = p i := by
  simp [refineLaw]
  field_simp

omit [DecidableEq ι] in
theorem split_mass (p : ι → ℝ) (one : ∑ i, p i = 1) (k : ℕ) (hk : 0 < k) :
    ∑ a, refineLaw p k a = 1 := by
  rw [Fintype.sum_prod_type]
  simp_rw [marginal p k hk]
  exact one

omit [DecidableEq ι] in
theorem split_purity (p : ι → ℝ) (k : ℕ) (hk : 0 < k) :
    purity (refineLaw p k) = purity p / k := by
  rw [purity,purity,Fintype.sum_prod_type,div_eq_mul_inv,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  simp [refineLaw]
  field_simp

theorem split_cost (p : ι → ℝ) (one : ∑ i, p i = 1) (k : ℕ) (hk : 0 < k) :
    cost (refineLaw p k) = 2*(1-purity p/k) := by
  rw [purity_formula _ (split_mass p one k hk),split_purity _ k hk]

theorem hidden_price (p : ι → ℝ) (one : ∑ i, p i = 1) (k : ℕ) (hk : 0 < k) :
    cost (refineLaw p k) - cost (uniform k) = cost p/k := by
  rw [split_cost _ one _ hk,uniform_cost _ hk,purity_formula _ one]
  ring

theorem invariant_iff (p : ι → ℝ) (one : ∑ i, p i = 1) (k : ℕ) (hk : 1 < k) :
    cost (refineLaw p k) - cost (uniform k) = cost p ↔ cost p = 0 := by
  rw [hidden_price _ one _ (by omega)]
  have t : (1:ℝ) < k := by exact_mod_cast hk
  rw [div_eq_iff (by linarith : (k:ℝ) ≠ 0)]
  constructor
  · intro h
    have z : cost p*((k:ℝ)-1) = 0 := by linarith
    exact (mul_eq_zero.mp z).resolve_right (by linarith)
  · intro h
    rw [h,zero_mul]

theorem binary :
    cost (uniform 2) = 1 ∧ cost (uniform 4) = 3/2 ∧
    cost (refineLaw (uniform 2) 2) - cost (uniform 2) = 1/2 := by
  rw [hidden_price _ (uniform_mass 2 (by decide)) _ (by decide),
      uniform_cost 2 (by decide),uniform_cost 4 (by decide)]
  norm_num

theorem error_budget (V I U R eV eI eU eG eR : ℝ)
    (v : |V-1| ≤ eV) (i : |I-1| ≤ eI) (u : |U-3/2| ≤ eU)
    (g : |U-I-R| ≤ eG) (r : |R-V| ≤ eR) :
    1/2 ≤ eV+eI+eU+eG+eR := by
  linarith [(abs_le.mp v).1,(abs_le.mp i).1,(abs_le.mp u).2,
    (abs_le.mp g).1,(abs_le.mp r).1]

theorem shared_budget (V U R ε : ℝ)
    (v : |V-1| ≤ ε) (u : |U-3/2| ≤ ε)
    (g : |U-V-R| ≤ ε) (r : |R-V| ≤ ε) : 1/10 ≤ ε := by
  linarith [error_budget _ _ _ _ _ _ _ _ _ v v u g r]

theorem fixed_budget (U R ε : ℝ)
    (u : |U-3/2| ≤ ε) (g : |U-1-R| ≤ ε) (r : |R-1| ≤ ε) :
    1/6 ≤ ε := by
  linarith [(abs_le.mp u).2,(abs_le.mp g).1,(abs_le.mp r).1]

/- The alternative uniform grouping rule. Only positive alphabets enter.
   Values at zero carry no constraint. -/
def ProductLaw (f : ℕ → ℝ) : Prop :=
  ∀ m n : ℕ, 0 < m → 0 < n → f (m*n) = f m + f n

def Ordered (f : ℕ → ℝ) : Prop :=
  ∀ m n : ℕ, 0 < m → m ≤ n → f m ≤ f n

theorem product_power (f : ℕ → ℝ) (law : ProductLaw f) (n k : ℕ) (hn : 0 < n) :
    f (n^k) = (k:ℝ)*f n := by
  induction k with
  | zero =>
    have z := law 1 1 (by decide) (by decide)
    norm_num at z ⊢
    linarith
  | succ k ih =>
    rw [pow_succ, law _ _ (pow_pos hn _) hn, ih]
    push_cast
    ring

theorem squeeze (f : ℕ → ℝ) (law : ProductLaw f) (mono : Ordered f)
    (unit : f 2 = 1) (n k : ℕ) (hn : 0 < n) :
    let m := Nat.log 2 (n^k)
    (m:ℝ) ≤ (k:ℝ)*f n ∧ (k:ℝ)*f n ≤ (m:ℝ)+1 := by
  intro m
  have h : 2^m ≤ n^k := Nat.pow_log_le_self 2 (pow_pos hn k).ne'
  have g : n^k ≤ 2^(m+1) := (Nat.lt_pow_succ_log_self (by decide : 1<2) _).le
  have l := mono _ _ (by positivity) h
  have u := mono _ _ (pow_pos hn k) g
  rw [product_power f law _ _ (by decide),unit,mul_one,product_power f law _ _ hn] at l
  rw [product_power f law _ _ hn, product_power f law _ _ (by decide),unit,mul_one] at u
  push_cast at u
  exact ⟨l,u⟩

theorem bounded_multiples (x : ℝ) (h : ∀ k : ℕ, |(k:ℝ)*x| ≤ 1) :
    x = 0 := by
  by_contra z
  obtain ⟨k,hk⟩ := exists_nat_gt (1/|x|)
  have w := (div_lt_iff₀ (abs_pos.mpr z)).mp hk
  have v := h k
  rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg k)] at v
  linarith

theorem uniform_unique (f g : ℕ → ℝ)
    (lf : ProductLaw f) (mf : Ordered f) (uf : f 2 = 1)
    (lg : ProductLaw g) (mg : Ordered g) (ug : g 2 = 1)
    (n : ℕ) (hn : 0 < n) : f n = g n := by
  apply sub_eq_zero.mp
  apply bounded_multiples
  intro k
  have a := squeeze f lf mf uf n k hn
  have b := squeeze g lg mg ug n k hn
  exact abs_le.mpr ⟨by linarith [a.1,b.2], by linarith [a.2,b.1]⟩

def bits (n : ℕ) : ℝ := Real.log n / Real.log 2

theorem bits_product : ProductLaw bits := by
  intro m n hm hn
  unfold bits
  rw [Nat.cast_mul, Real.log_mul (by positivity) (by positivity),add_div]

theorem bits_ordered : Ordered bits := by
  intro m n hm hmn
  exact div_le_div_of_nonneg_right
    (Real.log_le_log (by positivity : 0 < (m:ℝ)) (by exact_mod_cast hmn))
    (Real.log_pos (by norm_num : (1:ℝ)<2)).le

theorem bits_unit : bits 2 = 1 := by
  unfold bits
  push_cast
  exact div_self (Real.log_pos (by norm_num : (1:ℝ)<2)).ne'

theorem logarithmic (f : ℕ → ℝ) (law : ProductLaw f) (mono : Ordered f)
    (unit : f 2 = 1) (n : ℕ) (hn : 0 < n) :
    f n = Real.log n / Real.log 2 :=
  uniform_unique f bits law mono unit bits_product bits_ordered bits_unit n hn

/- Arbitrary independent hidden labels, not assumed uniform. -/
variable {κ : Type*} [Fintype κ] [DecidableEq κ]
def joint (p : ι → ℝ) (q : κ → ℝ) (a : ι × κ) : ℝ := p a.1*q a.2

omit [DecidableEq ι] [DecidableEq κ] in
theorem independent_sum (p : ι → ℝ) (q : κ → ℝ) :
    (∑ a, joint p q a) = (∑ i, p i)*(∑ j, q j) := by
  rw [Fintype.sum_prod_type,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  rfl

omit [DecidableEq ι] [DecidableEq κ] in
theorem product_purity (p : ι → ℝ) (q : κ → ℝ) :
    purity (joint p q) = purity p * purity q := by
  unfold purity
  simp only [joint,mul_pow]
  exact independent_sum (fun i => p i^2) (fun j => q j^2)

theorem independent_hidden (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∑ i, p i = 1) (hq : ∑ j, q j = 1) :
    cost (joint p q) - cost q = purity q*cost p := by
  have h : (∑ a, joint p q a) = 1 := by rw [independent_sum,hp,hq,one_mul]
  rw [purity_formula _ h, purity_formula _ hp, purity_formula _ hq, product_purity]
  ring

theorem additive_transform (p : ι → ℝ) (q : κ → ℝ)
    (hp : ∑ i, p i = 1) (hq : ∑ j, q j = 1)
    (pp : 0 < purity p) (pq : 0 < purity q) :
    -Real.log (1-cost (joint p q)/2) =
      -Real.log (1-cost p/2) - Real.log (1-cost q/2) := by
  have h : (∑ a, joint p q a) = 1 := by rw [independent_sum,hp,hq,one_mul]
  have k (x : ℝ) : 1-2*(1-x)/2 = x := by ring
  rw [purity_formula _ h, purity_formula _ hp, purity_formula _ hq,
      k,k,k,product_purity,Real.log_mul pp.ne' pq.ne']
  ring

/- Grouping a finite uniform list proves the Shannon value for rational
   weights, allowing zero-size blocks. No continuity argument is used. -/
def weight (n N : ℕ) : ℝ := (n:ℝ)/N

omit [DecidableEq ι] in
theorem weights_sum (m : ι → ℕ) (N : ℕ) (hn : 0 < N) (hm : ∑ i, m i = N) :
    (∑ i, weight (m i) N) = 1 := by
  simp only [weight,div_eq_mul_inv,← Finset.sum_mul,← Nat.cast_sum,hm]
  exact mul_inv_cancel₀ (by positivity)

theorem block (f : ℕ → ℝ) (law : ProductLaw f) (mono : Ordered f)
    (unit : f 2 = 1) (m N : ℕ) (hn : 0 < N) :
    weight m N * (f N - f m) =
      -(weight m N * Real.log (weight m N))/Real.log 2 := by
  rcases Nat.eq_zero_or_pos m with e|h
  · simp [e,weight]
  rw [logarithmic f law mono unit N hn,logarithmic f law mono unit m h]
  unfold weight
  rw [Real.log_div (by positivity) (by positivity)]
  ring

omit [DecidableEq ι] in
theorem rational_grouping (f : ℕ → ℝ) (law : ProductLaw f) (mono : Ordered f)
    (unit : f 2 = 1) (m : ι → ℕ) (N : ℕ) (hn : 0 < N) (hm : ∑ i, m i = N)
    (H : ℝ) (grouping : f N = H + ∑ i, weight (m i) N * f (m i)) :
    H = ∑ i, -(weight (m i) N * Real.log (weight (m i) N))/Real.log 2 := by
  have h := Finset.sum_congr (s₁:=Finset.univ) rfl
    (fun i _ => block f law mono unit (m i) N hn)
  simp only [mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul,weights_sum m N hn hm] at h
  linarith only [h,grouping]

theorem error_attained :
    let V : ℝ := 9/10
    let U : ℝ := 8/5
    let R : ℝ := 4/5
    |V-1| = 1/10 ∧ |U-3/2| = 1/10 ∧ |U-V-R| = 1/10 ∧ |R-V| = 1/10 := by
  norm_num

open Filter Topology

/- At a probability vector, continuity at that vector alone suffices
   for the passage from uniform finite grouping to real weights. -/
omit [DecidableEq ι] in
theorem continuous_grouping (f : ℕ → ℝ) (law : ProductLaw f) (mono : Ordered f)
    (unit : f 2 = 1) (H : (ι → ℝ) → ℝ)
    (grouping : ∀ (m : ι → ℕ) (N : ℕ), 0 < N → ∑ i, m i = N →
      f N = H (fun i => weight (m i) N) + ∑ i, weight (m i) N * f (m i))
    (p : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1) (hc : ContinuousWithinAt H
      {x | (∑ i, x i) = 1 ∧ ∀ i, 0 ≤ x i} p) :
    H p = ∑ i, -(p i * Real.log (p i))/Real.log 2 := by
  let m := fun (t : ℝ) (i : ι) => ⌊p i * t⌋₊
  let N := fun t => ∑ i, m t i
  let q := fun t i => weight (m t i) (N t)
  have a (i : ι) : Tendsto (fun t => (m t i:ℝ)/t) atTop (𝓝 (p i)) :=
    tendsto_nat_floor_mul_div_atTop (hp i)
  have b : Tendsto (fun t => (N t:ℝ)/t) atTop (𝓝 1) := by
    have s : Tendsto (fun t => ∑ i, (m t i:ℝ)/t) atTop (𝓝 (∑ i, p i)) :=
      tendsto_finsetSum _ (fun i _ => a i)
    simpa only [div_eq_mul_inv,← Finset.sum_mul,← Nat.cast_sum,one] using s
  have pos : ∀ᶠ t in atTop, 0 < N t := by
    filter_upwards [b.eventually (lt_mem_nhds (by norm_num : (0:ℝ)<1))] with t ht
    change 0 < (N t:ℝ)/t at ht
    by_contra! w
    rw [Nat.eq_zero_of_le_zero w] at ht
    simp at ht
  have lim (i : ι) : Tendsto (fun t => q t i) atTop (𝓝 (p i)) := by
    have z := (a i).div b (by norm_num)
    rw [div_one] at z
    apply z.congr'
    filter_upwards [eventually_gt_atTop (0:ℝ)] with t ht
    change (m t i:ℝ)/t/((N t:ℝ)/t) = (m t i:ℝ)/N t
    exact div_div_div_cancel_right₀ ht.ne' _ _
  have near : Tendsto q atTop (𝓝[{x | (∑ i, x i) = 1 ∧ ∀ i, 0 ≤ x i}] p) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨tendsto_pi_nhds.mpr lim,?_⟩
    filter_upwards [pos] with t ht
    refine ⟨weights_sum (m t) (N t) ht rfl,?_⟩
    intro i
    unfold q weight
    positivity
  have h₁ := hc.tendsto.comp near
  have h₂ : Tendsto (fun t => ∑ i, -(q t i * Real.log (q t i))/Real.log 2)
      atTop (𝓝 (∑ i, -(p i * Real.log (p i))/Real.log 2)) := by
    apply tendsto_finsetSum
    intro i _
    exact ((Real.continuous_mul_log.tendsto _).comp (lim i)).neg.div_const _
  apply tendsto_nhds_unique h₁
  apply h₂.congr'
  filter_upwards [pos] with t ht
  exact (rational_grouping f law mono unit (m t) (N t) ht rfl _
    (grouping (m t) (N t) ht rfl)).symm

#print axioms row
#print axioms purity_formula
#print axioms uniform_mass
#print axioms uniform_cost
#print axioms marginal
#print axioms split_mass
#print axioms split_purity
#print axioms split_cost
#print axioms hidden_price
#print axioms invariant_iff
#print axioms binary
#print axioms error_budget
#print axioms shared_budget
#print axioms fixed_budget
#print axioms product_power
#print axioms squeeze
#print axioms bounded_multiples
#print axioms uniform_unique
#print axioms bits_product
#print axioms bits_ordered
#print axioms bits_unit
#print axioms logarithmic
#print axioms independent_sum
#print axioms product_purity
#print axioms independent_hidden
#print axioms additive_transform
#print axioms weights_sum
#print axioms block
#print axioms rational_grouping
#print axioms error_attained
#print axioms continuous_grouping
end
end Split
