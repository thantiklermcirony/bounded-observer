import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
open Matrix
namespace Record271
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000


open Finset

theorem unital_entry (h p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) : p*h ≤ max h 0 := by
  rcases le_total h 0 with a | a
  · exact (mul_nonpos_of_nonneg_of_nonpos lo a).trans (le_max_right _ _)
  · exact (mul_le_of_le_one_left a hi).trans (le_max_left _ _)

theorem unital_bound {ι : Type*} [Fintype ι] (h p : ι → ℝ)
    (lo : ∀ i, 0 ≤ p i) (hi : ∀ i, p i ≤ 1) :
    ∑ i, p i * h i ≤ ∑ i, max (h i) 0 :=
  sum_le_sum fun i _ => unital_entry (h i) (p i) (lo i) (hi i)

theorem projector_witness {ι : Type*} [Fintype ι] (h : ι → ℝ) :
    ∑ i, (if 0 < h i then (1:ℝ) else 0) * h i = ∑ i, max (h i) 0 := by
  apply sum_congr rfl
  intro i _
  split
  · next a => rw [one_mul, max_eq_left a.le]
  · next a => rw [zero_mul, max_eq_right (le_of_not_gt a)]

theorem fixed_weight_ceiling {A B p t : ℝ} (ha : 0 < A) (hb : 0 < B)
    (hp : t ≤ p*B) (hn : t ≤ (1-p)*A) : t ≤ A*B/(A+B) := by
  apply (le_div_iff₀ (add_pos ha hb)).mpr
  linarith [mul_le_mul_of_nonneg_left hp ha.le, mul_le_mul_of_nonneg_left hn hb.le]

theorem reset_witness {A B : ℝ} (h : A+B ≠ 0) :
    let p := A/(A+B)
    p*(1+B)+(1-p)*(1-A)=1 ∧ p*B=A*B/(A+B) := by
  dsimp
  constructor
  · field_simp
    ring
  · field_simp

theorem condition_bound {u v p : ℝ} (hu : 0 < u) (hv : u ≤ v)
    (hz : 0 < p*v^2+(1-p)*u^2) :
    p*v^2/(p*v^2+(1-p)*u^2)-p ≤ (v-u)/(v+u) := by
  have hvu : 0 < v+u := by linarith
  have h := mul_nonneg (sub_nonneg.mpr hv) (sq_nonneg (p*(u+v)-u))
  rw [sub_le_iff_le_add, div_le_iff₀ hz]
  field_simp
  linarith

theorem condition_witness {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    let p := u/(v+u)
    p*v^2+(1-p)*u^2 = u*v ∧ p*v^2/(u*v)-p = (v-u)/(v+u) := by
  dsimp
  constructor <;> field_simp
  ring

theorem rank_floor {r d t : ℝ} (hd : 0 < d) (h : d-r ≤ d*t) :
    1-r/d ≤ t := by
  field_simp
  linarith

theorem one_slot_side {d t D : ℝ} {m k : ℕ}
    (hd : 0 < d) (hm : m ≤ 3) (hk : 1 ≤ k) (hl : k < m)
    (h1 : d*t ≤ (k:ℝ)*(d*D)) (h2 : d*t ≤ ((m-k:ℕ):ℝ)*(d*D)) : t ≤ D := by
  apply le_of_mul_le_mul_left _ hd
  rcases (show k=1 ∨ m-k=1 by omega) with h | h
  · simpa only [h, Nat.cast_one, one_mul] using h1
  · simpa only [h, Nat.cast_one, one_mul] using h2

theorem slot_capacity {τ D d k l : ℝ} (hd : 0 < d)
    (h1 : d*τ ≤ k*(d*D)) (h2 : d*τ ≤ l*(d*D)) :
    τ ≤ (k+l)*D/2 := by
  apply le_of_mul_le_mul_left _ hd
  linarith

theorem no_defect_from_all_splits {ι : Type*} [Fintype ι] (h : ι → ℝ)
    (w : ∀ f : ι → ℝ, (∀ i, f i = 0 ∨ f i = 1) → ∑ i, f i * h i = 0) (a : ι) :
    h a = 0 := by
  classical
  let f : ι → ℝ := fun i => if i=a then 1 else 0
  have g := w f (by intro i; unfold f; split <;> simp)
  simpa [f] using g

theorem log_entry {p c : ℝ} (hp : 0 ≤ p) (hc : 0 < c) :
    p*Real.log c - p*Real.log p ≤ c-p := by
  rcases hp.eq_or_lt with h|h
  · rw [← h]
    simpa using hc.le
  · have m := Real.log_le_sub_one_of_pos (div_pos hc h)
    rw [Real.log_div hc.ne' h.ne'] at m
    have k := mul_le_mul_of_nonneg_left m h.le
    rw [mul_sub p (c/p), mul_div_cancel₀ _ h.ne', mul_one] at k
    linarith

theorem entropy_dual {ι : Type*} [Fintype ι] (p f : ι → ℝ) (c : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hc : 0 < c) (hs : ∑ i, p i = 1)
    (hf : ∑ i, Real.exp (f i) ≤ c) :
    ∑ i, p i * f i - Real.log c ≤ ∑ i, p i * Real.log (p i) := by
  have h : ∑ i, (p i*(f i-Real.log c)-p i*Real.log (p i)) ≤
      ∑ i, (Real.exp (f i)/c - p i) := by
    apply sum_le_sum
    intro i _
    have w := log_entry (hp i) (div_pos (Real.exp_pos (f i)) hc)
    rw [Real.log_div (Real.exp_pos _).ne' hc.ne', Real.log_exp] at w
    exact w
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, ← sum_div, hs, one_mul] at h
  linarith [(div_le_one hc).mpr hf]

theorem dual_separation {β γ t a b : ℝ} (h : a = t) (k : a+b=0) :
    β*a+γ*b = (β-γ)*t := by
  rw [show b = -a by linarith,h]
  ring

theorem reshape_gram {ι κ : Type*} [Fintype κ] (U : Matrix ι κ ℂ) (s : ℂ) (i j : ι) :
    let V := Matrix.of fun z l => s * U l z
    (Vᴴ * V) i j = (star s*s) * (U * Uᴴ) j i := by
  dsimp only
  rw [Matrix.mul_apply, Matrix.mul_apply, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro z _
  simp only [Matrix.conjTranspose_apply, Matrix.of_apply, star_mul]
  ring

theorem entropy_pointer {ι : Type*} [Fintype ι] (p h : ι → ℝ) (flag : ι → Prop)
    [DecidablePred flag] {β γ s t n : ℝ} (hn : 0 < n)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    (he : ∑ i, p i * (if flag i then h i else 0) = t)
    (hz : ∑ i, p i * h i = 0)
    (hf : ∑ i, Real.exp (if flag i then β * h i else γ * h i) ≤ n * Real.exp s) :
    (β-γ)*t-s ≤ Real.log n + ∑ i, p i * Real.log (p i) := by
  let f : ι → ℝ := fun i => if flag i then β * h i else γ * h i
  have w := entropy_dual p f (n*Real.exp s) hp (mul_pos hn (Real.exp_pos _)) hs hf
  have e : ∑ i, p i * f i = (β-γ)*t := by
    calc
      _ = ∑ i, ((β-γ)*(p i * (if flag i then h i else 0)) + γ*(p i*h i)) := by
        apply sum_congr rfl
        intro i _
        unfold f
        split <;> ring
      _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, he, hz, mul_zero, add_zero]
  rw [e,Real.log_mul hn.ne' (Real.exp_pos _).ne', Real.log_exp] at w
  linarith

theorem balance_slope {u v : ℝ} (hu : 0 < u) (hv : v < 0) :
    let p := -v/(u-v)
    p*u + (1-p)*v=0 ∧ p*u = 1/(1/u-1/v) := by
  have h : 0 < u-v := by linarith
  have k : v ≠ 0 := hv.ne
  dsimp only
  constructor
  · field_simp
    ring
  · rw [div_sub_div _ _ hu.ne' k]
    have hvu : v-u ≠ 0 := by linarith
    field_simp
    ring

end

#print axioms unital_entry
#print axioms unital_bound
#print axioms projector_witness
#print axioms fixed_weight_ceiling
#print axioms reset_witness
#print axioms condition_bound
#print axioms condition_witness
#print axioms rank_floor
#print axioms one_slot_side
#print axioms slot_capacity
#print axioms no_defect_from_all_splits
#print axioms log_entry
#print axioms entropy_dual
#print axioms dual_separation
#print axioms reshape_gram
#print axioms entropy_pointer
#print axioms balance_slope
end Record271
