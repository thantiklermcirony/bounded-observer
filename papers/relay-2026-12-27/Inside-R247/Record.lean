import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record247
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


open Finset

/-- Total variation of the two marginal label distributions. -/
def gap {ι : Type*} [Fintype ι] (f : ι → ι → ℝ) :=
  ∑ i, max ((∑ j, f i j) - (∑ j, f j i)) 0

theorem score_bound {ι : Type*} [Fintype ι] (f u : ι → ι → ℝ)
    (r : ι → ℝ) (L : ℝ) (lo : ∀ i, 0 ≤ r i) (hi : ∀ i, r i ≤ L)
    (debit : ∀ i j, u i j ≤ f i j * (r i - r j)) :
    (∑ i, ∑ j, u i j) ≤ gap f * L := by
  calc
    _ ≤ ∑ i, ∑ j, f i j * (r i - r j) :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => debit i j
    _ = ∑ i, ((∑ j, f i j) - (∑ j, f j i)) * r i := by
      simp_rw [mul_sub, sum_sub_distrib, sub_mul, sum_mul, sum_sub_distrib]
      rw [sum_comm (f := fun i j => f i j * r j)]
    _ ≤ gap f * L := by
      unfold gap
      rw [sum_mul]
      apply sum_le_sum
      intro i _
      exact (mul_le_mul_of_nonneg_right (le_max_left _ 0) (lo i)).trans
        (mul_le_mul_of_nonneg_left (hi i) (le_max_right _ _))

def level (s w : ℝ) : ℝ := ↑⌊s/w⌋

theorem level_mono (w x y : ℝ) (pos : 0 < w) (order : x ≤ y) :
    level x w ≤ level y w := by
  unfold level
  exact_mod_cast Int.floor_mono (div_le_div_of_nonneg_right order pos.le)

theorem level_drop (w x y : ℝ) (pos : 0 < w) (drop : y+w ≤ x) :
    1 ≤ level x w - level y w := by
  have h := level_mono w (y+w) x pos drop
  unfold level at h ⊢
  rw [add_div, div_self pos.ne', Int.floor_add_one, Int.cast_add, Int.cast_one] at h
  linarith

/-- The success probability is compared to the unconditioned final state. -/
theorem finite_return {ι : Type*} [Fintype ι] (f paid : ι → ι → ℝ)
    (s : ι → ℝ) (B w : ℝ) (pos : 0 < w) (range : ∀ i, 0 ≤ s i ∧ s i ≤ B)
    (mass : ∀ i j, 0 ≤ paid i j ∧ paid i j ≤ f i j)
    (never : ∀ i j, 0 < f i j → s j ≤ s i)
    (cost : ∀ i j, 0 < paid i j → s j + w ≤ s i) :
    (∑ i, ∑ j, paid i j) ≤ gap f * level B w := by
  apply score_bound f paid (fun i => level (s i) w)
  · intro i
    simpa [level] using level_mono w 0 (s i) pos (range i).1
  · intro i
    exact level_mono w _ _ pos (range i).2
  intro i j
  obtain ⟨h1,h2⟩ := mass i j
  have hf := h1.trans h2
  by_cases paidHere : 0 < paid i j
  · exact h2.trans (le_mul_of_one_le_right hf (level_drop _ _ _ pos (cost i j paidHere)))
  by_cases used : 0 < f i j
  · exact (le_of_not_gt paidHere).trans (mul_nonneg hf
      (sub_nonneg.mpr (level_mono _ _ _ pos (never i j used))))
  rw [le_antisymm (le_of_not_gt used) hf, zero_mul]
  exact le_of_not_gt paidHere

theorem recoil_bound {ι : Type*} [Fintype ι] (f paid h : ι → ι → ℝ)
    (E s : ι → ℝ) (B w : ℝ) (pos : 0 < w)
    (triangle : ∀ i j k, h i k ≤ h i j + h j k) (diag : ∀ i, h i i = 0)
    (attain : ∀ i, ∃ j, s i = E i-E j-h i j)
    (upper : ∀ i j, E i-E j-h i j ≤ s i) (cap : ∀ i, s i ≤ B)
    (mass : ∀ i j, 0 ≤ paid i j ∧ paid i j ≤ f i j)
    (never : ∀ i j, 0 < f i j → h i j ≤ E i-E j)
    (cost : ∀ i j, 0 < paid i j → h i j + w ≤ E i-E j) :
    (∑ i, ∑ j, paid i j) ≤ gap f * level B w := by
  have score (i j : ι) : s j + (E i-E j-h i j) ≤ s i := by
    obtain ⟨k,hk⟩ := attain j
    linarith [triangle i j k, upper i k]
  apply finite_return f paid s B w pos _ mass
  · intro i j hf
    linarith [never i j hf, score i j]
  · intro i j hf
    linarith [cost i j hf, score i j]
  · intro i
    exact ⟨by linarith [upper i i, diag i], cap i⟩

/-- A continuous path of usable energy suffices. No monotonicity is needed. -/
theorem continuous_rungs (F : ℝ → ℝ) (hc : Continuous F) (w : ℝ) (hw : 0 < w)
    (n : ℕ) (fits : (n:ℝ)*w ≤ F 1 - F 0) :
    ∃ a : ℕ → ℝ, a 0 = 1 ∧ (∀ j ≤ n, a j ∈ Set.Icc (0:ℝ) 1 ∧
      F (a j) = F 1 - (j:ℝ)*w) ∧
      ∀ j < n, a (j+1) < a j := by
  induction n with
  | zero =>
    refine ⟨fun _ => 1, rfl, ?_, ?_⟩
    · intro j hj
      have : j = 0 := by omega
      simp [this]
    · intro j hj
      omega
  | succ n ih =>
    rw [Nat.cast_succ] at fits
    obtain ⟨a,base,h,lt⟩ := ih (by linarith)
    obtain ⟨⟨hn,top⟩,eq⟩ := h n le_rfl
    have inRange : F 1 - ((n:ℝ)+1)*w ∈ Set.Icc (F 0) (F (a n)) :=
      ⟨by linarith, by linarith⟩
    obtain ⟨x,⟨hx,hxa⟩,fx⟩ := intermediate_value_Icc hn hc.continuousOn inRange
    have strict : x < a n := lt_of_le_of_ne hxa (by intro t; rw [t] at fx; linarith)
    refine ⟨fun j => if j ≤ n then a j else x, by simpa using base, ?_, ?_⟩
    · intro j hj
      by_cases u : j ≤ n
      · simp only [ite_eq_left u]
        exact h j u
      · have e : j = n+1 := by omega
        simp only [ite_eq_right u]
        rw [e, Nat.cast_succ]
        exact ⟨⟨hx, hxa.trans top⟩,fx⟩
    · intro j hj
      have le : j ≤ n := by omega
      by_cases u : j+1 ≤ n
      · simp only [ite_eq_left le, ite_eq_left u]
        exact lt j (by omega)
      · simp only [ite_eq_left le, ite_eq_right u]
        have e : j=n := by omega
        rwa [e]

theorem one_ray (E P : ℝ → ℝ) (c w a b : ℝ)
    (level_cost : (E a - c*P a) - (E b - c*P b) = w) :
    E a-E b = w+c*(P a-P b) := by linarith

def surplus (R a t : ℝ) := t*(2*(R+a)-t)

theorem quiet (R a t : ℝ) (ht : 0 ≤ t) (inside : R+a ≤ 0) :
    surplus R a t ≤ surplus R a 0 := by
  unfold surplus
  rw [zero_mul]
  exact mul_nonpos_of_nonneg_of_nonpos ht (by linarith)

theorem middle (R a t : ℝ) :
    surplus R a t ≤ surplus R a (R+a) := by
  unfold surplus
  nlinarith [sq_nonneg (t-(R+a))]

theorem fast (R a t : ℝ) (ht : t ≤ 2*R) (outside : R ≤ a) :
    surplus R a t ≤ surplus R a (2*R) ∧ surplus R a (2*R) = 4*R*a := by
  unfold surplus
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr ht) (by linarith : 0 ≤ 2*a-t)]
  · ring

theorem recoil_identity (x k v M : ℝ) (m : 0 < M) :
    ((M*v+x-k)^2-(M*v+x)^2)/(2*M) + v*k = (k^2/2-x*k)/M := by
  field_simp
  ring

theorem mismatch (j L k M : ℝ) :
    (k^2/2-((j-L/2)*k)*k)/M = k^2*((L+1)/2-j)/M := by ring

theorem restored (a b gain other : ℝ) (energy : b + gain + other = a)
    (quietOut : 0 ≤ other) (same : a = b) : gain ≤ 0 := by linarith

theorem kinetic_payment :
    (5:ℚ) - 13/4 = 11/8+3/8 ∧
    (4:ℚ)-5/4=11/4 ∧ (4:ℚ)/5*(11/4)-11/8=33/40 ∧
    (33:ℚ)/40-9/20=3/8 := by norm_num

theorem finite_mass (v c R w δ M ε p : ℝ) (h : 0 ≤ p) (pay : 0 ≤ w)
    (budget : p*w ≤ 2*R*(v-c)*δ) (cap : R^2=2*M*ε) :
    (p*w)^2 ≤ 8*M*ε*(v-c)^2*δ^2 := by
  calc
    _ ≤ (2*R*(v-c)*δ)^2 := pow_le_pow_left₀ (mul_nonneg h pay) budget 2
    _ = 4*R^2*(v-c)^2*δ^2 := by ring
    _ = _ := by rw [cap]; ring

/-- A common strict test direction forces pairwise obtuse vectors to be independent. -/
theorem strict_witness {ι E : Type*} [Fintype ι] [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (V : ι → E) (y : E)
    (pairwise : ∀ i j, i ≠ j → inner ℝ (V i) (V j) ≤ 0)
    (strict : ∀ i, inner ℝ (V i) y < 0) : LinearIndependent ℝ V := by
  classical
  by_contra h
  obtain ⟨a,hz,i,hi⟩ := Fintype.not_linearIndependent_iff.mp h
  have hb : (∑ j, |a j| • V j) = 0 := by
    apply (inner_self_eq_zero (𝕜 := ℝ)).mp
    refine le_antisymm ?_ real_inner_self_nonneg
    have step : inner ℝ (∑ j, |a j| • V j) (∑ j, |a j| • V j) ≤
        inner ℝ (∑ j, a j • V j) (∑ j, a j • V j) := by
      simp_rw [sum_inner, inner_sum, real_inner_smul_left, real_inner_smul_right]
      apply sum_le_sum
      intro u _
      apply sum_le_sum
      intro t _
      rw [← mul_assoc, ← mul_assoc, ← abs_mul]
      by_cases eq : u=t
      · subst t
        rw [abs_of_nonneg (mul_self_nonneg _)]
      · exact mul_le_mul_of_nonpos_right (le_abs_self _) (pairwise u t eq)
    simpa only [hz, inner_zero_right] using step
  have bad : inner ℝ (∑ j, |a j| • V j) y < 0 := by
    simp_rw [sum_inner, real_inner_smul_left]
    exact Finset.sum_neg' (fun j _ => mul_nonpos_of_nonneg_of_nonpos
      (abs_nonneg _) (strict j).le)
      ⟨i, mem_univ i, mul_neg_of_pos_of_neg (abs_pos.mpr hi) (strict i)⟩
  rw [hb,inner_zero_left] at bad
  exact lt_irrefl _ bad

theorem timing_obstruction (m : ℕ)
    (V : Fin (2*m+1) → EuclideanSpace ℝ (Fin (2*m)))
    (y : EuclideanSpace ℝ (Fin (2*m)))
    (pairwise : ∀ i j, i ≠ j → inner ℝ (V i) (V j) ≤ 0)
    (strict : ∀ i, inner ℝ (V i) y < 0) : False := by
  have h := (strict_witness V y pairwise strict).fintype_card_le_finrank
  rw [Fintype.card_fin, finrank_euclideanSpace_fin] at h
  omega

theorem timing_sign (z a b p : ℝ) (lo : 0 ≤ 1-a) (hi : b < a) (osc : -1 ≤ z)
    (formula : 2*(b-a)*p=(1-a)*(1+z)) : p ≤ 0 := by
  by_contra! pos
  have a1 : 0 ≤ (1-a)*(1+z) := mul_nonneg lo (by linarith)
  have a2 : 2*(b-a)*p < 0 := mul_neg_of_neg_of_pos (by linarith) pos
  linarith

theorem parity_flip (n : ℤ) : (n-1)%2 ≠ n%2 := by omega

end

#print axioms score_bound
#print axioms level_mono
#print axioms level_drop
#print axioms finite_return
#print axioms recoil_bound
#print axioms continuous_rungs
#print axioms one_ray
#print axioms quiet
#print axioms middle
#print axioms fast
#print axioms recoil_identity
#print axioms mismatch
#print axioms restored
#print axioms kinetic_payment
#print axioms finite_mass
#print axioms strict_witness
#print axioms timing_obstruction
#print axioms timing_sign
#print axioms parity_flip
end Record247
