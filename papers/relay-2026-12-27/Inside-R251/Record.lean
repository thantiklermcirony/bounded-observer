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
namespace Record251
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

open Finset

theorem pair_weight (p q a b : ℝ) (h : q ≤ p) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |(p-q)*(a-b)| ≤ (p-q)*(a+b) := by
  rw [abs_mul,abs_of_nonneg (sub_nonneg.mpr h)]
  exact mul_le_mul_of_nonneg_left (abs_le.mpr (by constructor <;> linarith)) (by linarith)

/-- Remove all lines outside a chosen window. -/
theorem balance_window {ι : Type} (s : Finset ι) (x h : ι → ℝ)
    (balanced : ∑ i ∈ s, x i = 0) (cost : ι → ℝ)
    (fee : ∀ i ∈ s, |(1-h i)*x i| ≤ cost i) :
    |∑ i ∈ s, h i*x i| ≤ ∑ i ∈ s, cost i := by
  have e : ∑ i ∈ s, (1-h i)*x i = -(∑ i ∈ s, h i*x i) := by
    simp only [sub_mul,one_mul,sum_sub_distrib,balanced,zero_sub]
  rw [← abs_neg,← e]
  exact le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum fee)

theorem high_fee (x a w L : ℝ) (hx : |x| ≤ a) (hl : 0<L) (hw : L≤w) :
    |x| ≤ w*a/L := by
  rw [le_div_iff₀ hl]
  exact le_trans (mul_le_mul_of_nonneg_right hx hl.le)
    (by rw [mul_comm]; exact mul_le_mul_of_nonneg_right hw (le_trans (abs_nonneg _) hx))

theorem low_fee (x a w l : ℝ) (hx : |x| ≤ a) (hw : 0<w) (h : w≤l) :
    |x| ≤ l*(a/w) := by
  rw [← mul_div_assoc,le_div_iff₀ hw]
  exact le_trans (mul_le_mul_of_nonneg_right hx hw.le)
    (by rw [mul_comm]; exact mul_le_mul_of_nonneg_right h (le_trans (abs_nonneg _) hx))

theorem missing_weight (seen hidden lo hi : ℝ) (e : seen+hidden+lo+hi=0)
    (a b : ℝ) (hl : |lo|≤a) (hh : |hi|≤b) : |seen|-a-b ≤ |hidden| := by
  rw [abs_le] at hl hh
  have x:= le_abs_self hidden
  have y:= neg_le_abs hidden
  rcases le_total 0 seen with h|h
  · rw [abs_of_nonneg h]; linarith
  · rw [abs_of_nonpos h]; linarith

theorem integer_closure (k : ℤ) (m err bound : ℝ) (hm : 0 < m)
    (h : |(k:ℝ)| * m ≤ err+bound) (hs : err+bound < m) : k=0 := by
  by_contra q
  have hp : (0:ℤ) < |k| := abs_pos.mpr q
  have hi : (1:ℤ)≤|k| := by omega
  have h' : (1:ℝ)≤|(k:ℝ)| := by exact_mod_cast hi
  nlinarith

/-- The two different measured moments force the score for every test speed. -/
theorem speed_score {ι : Type} (s : Finset ι) (v a : ι → ℝ) (c : ℝ)
    (pos : ∀ i ∈ s, 0<v i) :
    ∑ i ∈ s, (a i/v i)*(v i-c)^2 =
      (∑ i ∈ s, a i*v i)-2*c*(∑ i ∈ s, a i)+c^2*(∑ i ∈ s, a i/v i) := by
  rw [mul_sum,mul_sum,← sum_sub_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro i h
  have q := pos i h
  field_simp
  ring

theorem exact_speed {ι : Type} (s : Finset ι) (v a : ι → ℝ) (c : ℝ)
    (pos : ∀ i ∈ s, 0<v i) (wt : ∀ i ∈ s, 0<a i)
    (sat : (∑ i ∈ s, a i*v i)-2*c*(∑ i ∈ s, a i)+c^2*(∑ i ∈ s, a i/v i)=0) :
    ∀ i ∈ s, v i=c := by
  rw [← speed_score s v a c pos] at sat
  have nz : ∀ i ∈ s, 0 ≤ (a i/v i)*(v i-c)^2 :=
    fun i h => mul_nonneg (div_pos (wt i h) (pos i h)).le (sq_nonneg _)
  intro i h
  have q := (sum_eq_zero_iff_of_nonneg nz).mp sat i h
  have z := (mul_eq_zero.mp q).resolve_left (div_pos (wt i h) (pos i h)).ne'
  nlinarith

theorem two_velocities (v w : ℝ) (hv : 0<v) (hw : 0<w) :
    1-4/((v+w)*(1/v+1/w))=((v-w)/(v+w))^2 := by
  have sumpos : 0<v+w := by positivity
  field_simp
  ring

open scoped Matrix

theorem no_change {ι : Type} [Fintype ι] (ρ A : Matrix ι ι ℂ)
    (normal : Aᴴ * A = A * Aᴴ) :
    Matrix.trace (ρ * (Aᴴ*A-A*Aᴴ)) = 0 := by
  rw [normal,sub_self,mul_zero,Matrix.trace_zero]

theorem passive_kicks (C S : ℝ) (p : 0≤C+S) (m : 0≤C-S) : |S| ≤ C :=
  abs_le.mpr (by constructor <;> linarith)

theorem kick_derivative (a I C S : ℝ) (ha : 0<a)
    (p : 0≤C+S) (m : 0≤C-S) : |I| ≤ (C+|a*I-S|)/a := by
  rw [le_div_iff₀ ha,mul_comm]
  have t : a * |I| = |a*I| := by rw [abs_mul,abs_of_pos ha]
  rw [t]
  have h := abs_add_le S (a*I-S)
  rw [show S+(a*I-S)=a*I by ring] at h
  exact le_trans h (add_le_add_left (passive_kicks C S p m) _)

theorem speed_penalty (v a c r : ℝ) (hv : 0<v) (ha : 0≤a) (hc : 0<c)
    (hr : 1<r) (outside : v≤c/r ∨ r*c≤v) :
    a * c * (r-1)^2/r ≤ a/v*(v-c)^2 := by
  rw [div_mul_eq_mul_div,div_le_div_iff₀ (by linarith : 0<r) hv]
  have g : 0 ≤ a*(r*v-c)*(v-c*r) := by
    rcases outside with h|h
    · have t := (le_div_iff₀ (by linarith : 0<r)).mp h
      apply mul_nonneg_of_nonpos_of_nonpos
      · exact mul_nonpos_of_nonneg_of_nonpos ha (by nlinarith)
      · nlinarith
    · exact mul_nonneg (mul_nonneg ha (by nlinarith)) (by nlinarith)
  nlinarith

theorem clock_mismatch (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    (a+b)*(1/a+1/b)-4 = (a-b)^2/(a*b) := by
  field_simp
  ring

/-- Gibbs absorption factors do not need a temperature formula. -/
theorem thermal_sign (a b p q : ℝ) :
    (p-q)*(a-b)=p*(a-b)+q*(b-a) := by ring

/-- In the cubic example the two equal-weight response speeds differ by
    a factor controlled by the boundary phase. -/
theorem cubic_spread (j u : ℝ) (hj : 0<j) :
    (j*(1+u)-j*(1-u))/(j*(1+u)+j*(1-u))=u := by
  rw [div_eq_iff (by linarith : j*(1+u)+j*(1-u) ≠ 0)]
  ring

theorem mixed_charges (x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y := by ring

theorem finite_window (high low err u z : ℝ)
    (cancel : high+low+z=0) (b : |high| ≤ u) (h : |z| ≤ err) :
    |low| ≤ u+err := by
  rw [show low = -(high+z) by linarith,abs_neg]
  exact le_trans (abs_add_le high z) (add_le_add b h)

theorem unchanged_first (s t : ℝ) : s*(1+t)+s*(1-t)=2*s := by ring

theorem inverse_pair (s t : ℝ) (hs : 0<s) (h : |t|<1) :
    1/(s*(1+t))+1/(s*(1-t))=2/(s*(1-t^2)) := by
  obtain ⟨a,b⟩ := abs_lt.mp h
  have p : 1+t≠0 := by linarith
  have q : 1-t≠0 := by linarith
  rw [show 1-t^2=(1-t)*(1+t) by ring]
  field_simp
  ring

theorem one_ratio (a b : ℝ) (ha : 0<a) (hb : 0<b) (e : (a+b)*(1/a+1/b)=4) :
    a=b := by
  have t := clock_mismatch a b ha hb
  rw [e,sub_self] at t
  have g := (div_eq_zero_iff.mp t.symm).resolve_right (mul_pos ha hb).ne'
  nlinarith

theorem paired_cost {ι : Type} (s : Finset ι) (T b J : ι → ℝ) :
    (∑ i ∈ s, (-2)*(1-b i)*T i) =
      (∑ i ∈ s, ((b i-1)*T i + J i)) + (∑ i ∈ s, ((b i-1)*T i - J i)) := by
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem energy_cut (S F w : ℝ) (u : 0 < w)
    (m : ℝ) (lower : m ≤ S) (cost : w*S ≤ F) : m ≤ F/w := by
  rw [le_div_iff₀ u,mul_comm]
  exact le_trans (mul_le_mul_of_nonneg_left lower u.le) cost

end

#print axioms pair_weight
#print axioms balance_window
#print axioms high_fee
#print axioms low_fee
#print axioms missing_weight
#print axioms integer_closure
#print axioms speed_score
#print axioms exact_speed
#print axioms two_velocities
#print axioms no_change
#print axioms passive_kicks
#print axioms kick_derivative
#print axioms speed_penalty
#print axioms clock_mismatch
#print axioms thermal_sign
#print axioms cubic_spread
#print axioms mixed_charges
#print axioms finite_window
#print axioms unchanged_first
#print axioms inverse_pair
#print axioms one_ratio
#print axioms paired_cost
#print axioms energy_cut
end Record251
