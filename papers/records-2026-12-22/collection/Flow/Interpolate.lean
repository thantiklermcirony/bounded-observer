import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Interpolate

open Finset Real

variable {ι : Type*}

/-- A single real coefficient vector works at every frequency. -/
def Fits (u : ℕ → ι → ℝ) (n : ℕ) (y : ι → ℝ) : Prop :=
  ∃ c : ℕ → ℝ, ∀ i, ∑ j ∈ range (n+1), c j * u j i = y i

variable {u : ℕ → ι → ℝ} {n : ℕ} {x y z : ι → ℝ}

theorem Fits.column {j : ℕ} (h : j ≤ n) : Fits u n (u j) := by
  refine ⟨fun k => if k = j then 1 else 0, fun i => ?_⟩
  simp [ite_mul, sum_ite_eq', Nat.lt_succ_of_le h]

theorem Fits.add (hy : Fits u n y) (hz : Fits u n z) :
    Fits u n (fun i => y i + z i) := by
  obtain ⟨a, ha⟩ := hy
  obtain ⟨b, hb⟩ := hz
  refine ⟨fun j => a j + b j, fun i => ?_⟩
  simp only [add_mul, sum_add_distrib, ha, hb]

theorem Fits.scale (hy : Fits u n y) (r : ℝ) :
    Fits u n (fun i => r * y i) := by
  obtain ⟨a, ha⟩ := hy
  refine ⟨fun j => r * a j, fun i => ?_⟩
  simp only [mul_assoc, ← mul_sum, ha]

theorem Fits.total {κ : Type*} (s : Finset κ) (v : κ → ι → ℝ)
    (h : ∀ j ∈ s, Fits u n (v j)) :
    Fits u n (fun i => ∑ j ∈ s, v j i) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ => 0, by simp⟩
  | @insert j s hj ih =>
    simp only [sum_insert hj]
    exact (h j (mem_insert_self _ _)).add (ih (fun k hk => h k (mem_insert_of_mem hk)))

/-- Multiplication by one linear factor raises the last column by at most one. -/
def Step (u : ℕ → ι → ℝ) (x : ι → ℝ) : Prop :=
  ∀ n j : ℕ, j ≤ n → ∀ a : ℝ, Fits u (n+1) (fun i => (x i - a) * u j i)

theorem Fits.factor (hy : Fits u n y) (step : Step u x) (a : ℝ) :
    Fits u (n+1) (fun i => (x i - a) * y i) := by
  obtain ⟨c, hc⟩ := hy
  have d := Fits.total (range (n+1)) (fun j i => c j * ((x i - a) * u j i))
    (fun j hj => (step n j (Nat.le_of_lt_succ (mem_range.mp hj)) a).scale (c j))
  convert d using 1
  funext i
  rw [← hc i, mul_sum]
  exact sum_congr rfl (fun j _ => mul_left_comm _ _ _)

theorem cardinal_product (step : Step u x) (s : Finset ι) :
    Fits u (s.card+1) (fun i => (∏ k ∈ s, (x i - x k)) * u 1 i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using (Fits.column (u := u) (n := 1) (j := 1) (le_refl _))
  | @insert j s hj ih =>
    simp only [card_insert_of_notMem hj, prod_insert hj, mul_assoc]
    exact ih.factor step (x j)

theorem span_all [Fintype ι] (step : Step u x) (hx : Function.Injective x)
    (h1 : ∀ i, u 1 i ≠ 0) (v : ι → ℝ) :
    Fits u (Fintype.card ι) v := by
  classical
  let p (k i : ι) := (∏ j ∈ univ.erase k, (x i - x j)) * u 1 i
  have diag (k : ι) : p k k ≠ 0 := by
    apply mul_ne_zero _ (h1 k)
    exact prod_ne_zero_iff.mpr (fun j hj => sub_ne_zero.mpr
      (hx.ne (mem_erase.mp hj).1.symm))
  have off (k i : ι) (h : k ≠ i) : p k i = 0 := by
    unfold p
    rw [prod_eq_zero (mem_erase.mpr ⟨h.symm, mem_univ _⟩) (sub_self _), zero_mul]
  have hp (k : ι) : Fits u (Fintype.card ι) (p k) := by
    have q := cardinal_product step (univ.erase k)
    rw [card_erase_add_one (mem_univ _), card_univ] at q
    exact q
  have hsum := Fits.total univ (fun k i => v k / p k k * p k i)
    (fun k _ => (hp k).scale (v k / p k k))
  convert hsum using 1
  funext i
  rw [sum_eq_single_of_mem i (mem_univ _) (fun k _ hk => by rw [off k i hk, mul_zero]),
      div_mul_cancel₀ _ (diag i)]

/-- Both trigonometric families have a three-term recurrence with a possible
additional multiple of the first column. -/
theorem step_of_recurrence (d : ℝ) (h0 : ∀ i, u 0 i = 0)
    (h : ∀ (j : ℕ) (i : ι), x i * u (j+1) i =
      (u (j+2) i + u j i) / 2 + d * u 1 i) : Step u x := by
  intro n j hj a
  cases j with
  | zero => exact ⟨fun _ => 0, by simp [h0]⟩
  | succ j =>
    have hcol (k : ℕ) (hk : k ≤ n+1) := Fits.column (u := u) hk
    have top := ((hcol (j+2) (by omega)).add (hcol j (by omega))).scale (1/2)
    have lin := ((hcol 1 (by omega)).scale d).add ((hcol (j+1) (by omega)).scale (-a))
    convert top.add lin using 1
    funext i
    rw [sub_mul, h j i]
    ring

noncomputable def evenCol (θ : ι → ℝ) (j : ℕ) (i : ι) :=
  cos ((j : ℝ) * θ i) - 1

noncomputable def oddCol (θ : ι → ℝ) (j : ℕ) (i : ι) :=
  sin ((j : ℝ) * θ i)

theorem even_step (θ : ι → ℝ) : Step (evenCol θ) (fun i => cos (θ i)) := by
  refine step_of_recurrence (-1) (by simp [evenCol]) ?_
  intro j i
  simp only [evenCol, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat, one_mul]
  have eq : (j + (2 : ℝ)) * θ i = (j + (1 : ℝ)) * θ i + θ i := by ring
  have eb : cos (j * θ i) = cos ((j + (1 : ℝ)) * θ i - θ i) :=
    congrArg cos (by ring)
  rw [eq, eb, cos_add, cos_sub]
  ring

theorem odd_step (θ : ι → ℝ) : Step (oddCol θ) (fun i => cos (θ i)) := by
  refine step_of_recurrence 0 (by simp [oddCol]) ?_
  intro j i
  simp only [oddCol, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat]
  have eq : (j + (2 : ℝ)) * θ i = (j + (1 : ℝ)) * θ i + θ i := by ring
  have eb : sin (j * θ i) = sin ((j + (1 : ℝ)) * θ i - θ i) :=
    congrArg sin (by ring)
  rw [eq, eb, sin_add, sin_sub]
  ring

section Finite

variable [Fintype ι]

theorem distinct_angles (θ : ι → ℝ) (hinj : Function.Injective θ)
    (h : ∀ i, 0 < θ i ∧ θ i < π) :
    (∀ v, Fits (evenCol θ) (Fintype.card ι) v) ∧
    (∀ v, Fits (oddCol θ) (Fintype.card ι) v) := by
  have mem (i : ι) : θ i ∈ Set.Icc 0 π := ⟨(h i).1.le, (h i).2.le⟩
  have hx : Function.Injective (fun i => cos (θ i)) :=
    fun i j hij => hinj (strictAntiOn_cos.injOn (mem i) (mem j) hij)
  constructor
  · apply span_all (even_step θ) hx
    intro i
    have hlt := strictAntiOn_cos (show (0 : ℝ) ∈ Set.Icc 0 π from
      ⟨le_rfl, pi_pos.le⟩) (mem i) (h i).1
    rw [cos_zero] at hlt
    simpa [evenCol] using sub_ne_zero.mpr hlt.ne
  · apply span_all (odd_step θ) hx
    intro i
    simpa [oddCol] using (sin_pos_of_pos_of_lt_pi (h i).1 (h i).2).ne'

theorem short_step (b : ι → ℝ) (hb : ∀ i, 0 < b i) {R : ℝ} (hR : 0 < R) :
    ∃ t : ℝ, 0 < t ∧ Fintype.card ι * t < R ∧ ∀ i, b i * t < π := by
  let D := (Fintype.card ι : ℝ) + (∑ i, b i) + 1
  have hs : 0 ≤ ∑ i, b i := sum_nonneg fun i _ => (hb i).le
  have hn : (0 : ℝ) ≤ Fintype.card ι := Nat.cast_nonneg _
  have hD : 0 < D := by unfold D; linarith
  let t := min R π / D
  have ht : 0 < t := div_pos (lt_min hR pi_pos) hD
  have H (a : ℝ) (ha : a < D) : a * t < min R π := by
    have h := mul_lt_mul_of_pos_right ha ht
    exact h.trans_eq (mul_div_cancel₀ _ hD.ne')
  refine ⟨t, ht, (H _ (by unfold D; linarith)).trans_le (min_le_left _ _), fun i => ?_⟩
  have hi : b i ≤ ∑ k, b k := single_le_sum (f := b) (fun k _ => (hb k).le) (mem_univ i)
  exact (H _ (by unfold D; linarith)).trans_le (min_le_right _ _)

/-- The same positive step, chosen before either target is given, works for both
families. Each expansion uses exactly the indices 1 through the number of nodes. -/
theorem interpolate (b : ι → ℝ) (hb : ∀ i, 0 < b i) (hi : Function.Injective b)
    {R : ℝ} (hR : 0 < R) :
    ∃ t : ℝ, 0 < t ∧ Fintype.card ι * t < R ∧
      ∀ v w : ι → ℝ, ∃ c d : ℕ → ℝ, ∀ i,
        (∑ j ∈ range (Fintype.card ι), c j * (cos (b i * ((j + 1 : ℝ) * t)) - 1)) = v i ∧
        (∑ j ∈ range (Fintype.card ι), d j * sin (b i * ((j + 1 : ℝ) * t))) = w i := by
  obtain ⟨t, ht, hr, ha⟩ := short_step b hb hR
  have hinj : Function.Injective (fun i => b i * t) :=
    fun _ _ h => hi (mul_right_cancel₀ ht.ne' h)
  have fit := distinct_angles _ hinj (fun i => ⟨mul_pos (hb i) ht, ha i⟩)
  refine ⟨t, ht, hr, fun v w => ?_⟩
  obtain ⟨c, hc⟩ := fit.1 v
  obtain ⟨d, hd⟩ := fit.2 w
  refine ⟨fun j => c (j+1), fun j => d (j+1), fun i => ?_⟩
  have h (j : ℕ) : (j + 1 : ℝ) * (b i * t) = b i * ((j + 1 : ℝ) * t) := mul_left_comm _ _ _
  constructor
  · simpa [sum_range_succ', evenCol, h] using hc i
  · simpa [sum_range_succ', oddCol, h] using hd i

end Finite

/-- Coefficient budgets for any finite family of delays, without an equal-spacing
assumption. -/
theorem gain_bound (s : Finset ι) (c g : ι → ℝ) (M : ℝ) (hg : ∀ i ∈ s, |g i| ≤ M) :
    |∑ i ∈ s, c i * g i| ≤ (∑ i ∈ s, |c i|) * M := by
  rw [sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (hg i hi) (abs_nonneg _)

theorem cos_size {a L : ℝ} (h : |a| ≤ L) : |cos a - 1| ≤ L^2/2 := by
  rw [abs_of_nonpos (sub_nonpos.mpr (cos_le_one _))]
  have hsq := pow_le_pow_left₀ (abs_nonneg a) h 2
  rw [sq_abs] at hsq
  linarith [one_sub_sq_div_two_le_cos (x := a)]

noncomputable def C (s : Finset ι) (c τ : ι → ℝ) (b : ℝ) :=
  ∑ i ∈ s, c i * (cos (b * τ i) - 1)

noncomputable def S (s : Finset ι) (c τ : ι → ℝ) (b : ℝ) :=
  ∑ i ∈ s, c i * sin (b * τ i)

theorem point_cost (s : Finset ι) (c τ : ι → ℝ) (b R : ℝ)
    (h : ∀ i ∈ s, |τ i| ≤ R) :
    |C s c τ b| ≤ (∑ i ∈ s, |c i|) * ((|b| * R)^2/2) ∧
    |S s c τ b| ≤ (∑ i ∈ s, |c i|) * (|b| * R) := by
  have hb (i : ι) (hi : i ∈ s) : |b * τ i| ≤ |b| * R := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (h i hi) (abs_nonneg _)
  exact ⟨gain_bound _ _ _ _ (fun i hi => cos_size (hb i hi)),
         gain_bound _ _ _ _ (fun i hi => abs_sin_le_abs.trans (hb i hi))⟩

theorem octave_cost (s : Finset ι) (c τ : ι → ℝ) (b R : ℝ)
    (h : ∀ i ∈ s, |τ i| ≤ R) :
    |C s c τ (2*b) - 4*C s c τ b| ≤ (∑ i ∈ s, |c i|) * ((|b| * R)^4/2) ∧
    |S s c τ (2*b) - 2*S s c τ b| ≤ (∑ i ∈ s, |c i|) * ((|b| * R)^3) := by
  have hb (i : ι) (hi : i ∈ s) : |b * τ i| ≤ |b| * R := by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (h i hi) (abs_nonneg _)
  constructor
  · have he : C s c τ (2*b) - 4*C s c τ b =
        ∑ i ∈ s, c i * (2 * (cos (b * τ i) - 1)^2) := by
      unfold C
      rw [mul_sum, ← sum_sub_distrib]
      apply sum_congr rfl
      intro i _
      rw [mul_assoc 2 b _, cos_two_mul]
      ring
    rw [he]
    apply gain_bound
    intro i hi
    rw [abs_of_nonneg (by positivity)]
    have hp := pow_le_pow_left₀ (abs_nonneg _) (cos_size (hb i hi)) 2
    rw [sq_abs] at hp
    linarith
  · have ho : S s c τ (2*b) - 2*S s c τ b =
        ∑ i ∈ s, c i * (2 * (sin (b * τ i) * (cos (b * τ i) - 1))) := by
      unfold S
      rw [mul_sum, ← sum_sub_distrib]
      apply sum_congr rfl
      intro i _
      rw [mul_assoc 2 b _, sin_two_mul]
      ring
    rw [ho]
    apply gain_bound
    intro i hi
    rw [abs_mul, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)]
    have hg := mul_le_mul (abs_sin_le_abs.trans (hb i hi)) (cos_size (hb i hi))
      (abs_nonneg _) ((abs_nonneg _).trans (hb i hi))
    linarith

end Interpolate

#print axioms Interpolate.Fits.column
#print axioms Interpolate.Fits.add
#print axioms Interpolate.Fits.scale
#print axioms Interpolate.Fits.total
#print axioms Interpolate.Fits.factor
#print axioms Interpolate.cardinal_product
#print axioms Interpolate.span_all
#print axioms Interpolate.step_of_recurrence
#print axioms Interpolate.even_step
#print axioms Interpolate.odd_step
#print axioms Interpolate.distinct_angles
#print axioms Interpolate.short_step
#print axioms Interpolate.interpolate
#print axioms Interpolate.gain_bound
#print axioms Interpolate.cos_size
#print axioms Interpolate.point_cost
#print axioms Interpolate.octave_cost
