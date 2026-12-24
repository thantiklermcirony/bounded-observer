import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- R123. The pointwise clock split, its integral over a continuous
   ramp and plateau, and the resulting necessary variation and count.
   The oscillatory integral estimate is an explicit hypothesis. -/
namespace Storage
open Real Set MeasureTheory
noncomputable section

def gap (r b : ℝ) : ℝ := 1 / √(r-b) - 1 / √(r+b)
def denom (r b : ℝ) : ℝ := √(r-b) * √(r+b) * (√(r-b) + √(r+b))

theorem root_band (x : ℝ) (lo : 1 ≤ x) (hi : x ≤ 3) :
    1 ≤ √x ∧ √x ≤ 2 := by
  constructor
  · simpa using Real.sqrt_le_sqrt lo
  · exact Real.sqrt_le_iff.mpr ⟨by norm_num,by linarith⟩

theorem cancellation (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (1/x-1/y)*(x*y*(x+y)) = y^2-x^2 := by
  field_simp
  ring

theorem rationalize (r b : ℝ) (hb : 0 ≤ b) (lo : 1 ≤ r-b) :
    gap r b * denom r b = 2*b := by
  have u : 0 < r-b := by linarith
  have v : 0 < r+b := by linarith
  rw [gap,denom,cancellation _ _ (Real.sqrt_pos.mpr u) (Real.sqrt_pos.mpr v),
      Real.sq_sqrt u.le,Real.sq_sqrt v.le]
  ring

theorem denom_bounds (r b : ℝ) (hb : 0 ≤ b) (lo : 1 ≤ r-b) (hi : r+b ≤ 3) :
    2 ≤ denom r b ∧ denom r b ≤ 12 := by
  obtain ⟨xl,xu⟩ := root_band (r-b) lo (by linarith)
  obtain ⟨yl,yu⟩ := root_band (r+b) (by linarith) hi
  have z : 1 ≤ √(r-b) * √(r+b) := by nlinarith
  have w : √(r-b) * √(r+b) ≤ 3 := by
    nlinarith [sq_nonneg (√(r-b)-√(r+b)),Real.sq_sqrt (show 0 ≤ r-b by linarith),
      Real.sq_sqrt (show 0 ≤ r+b by linarith)]
  unfold denom
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr z)
      (show 0 ≤ √(r-b)+√(r+b)-2 by linarith)]
  · exact (mul_le_mul w (show √(r-b)+√(r+b) ≤ 4 by linarith)
      (by positivity) (by norm_num)).trans (by norm_num)

theorem pointwise (r b : ℝ) (hb : 0 ≤ b) (lo : 1 ≤ r-b) (hi : r+b ≤ 3) :
    b/6 ≤ gap r b ∧ gap r b ≤ b := by
  obtain ⟨dl,du⟩ := denom_bounds r b hb lo hi
  have d : 0 < denom r b := by linarith
  have eq := rationalize r b hb lo
  constructor
  · apply le_of_mul_le_mul_right _ d
    linarith [mul_le_mul_of_nonneg_left du hb]
  · apply le_of_mul_le_mul_right _ d
    linarith [mul_le_mul_of_nonneg_left dl hb]

theorem monotone_load (r s b : ℝ) (hb : 0 ≤ b) (lo : 1 ≤ r-b) (hrs : r ≤ s)
    (hi : s+b ≤ 3) : gap s b ≤ gap r b := by
  have h₁ := Real.sqrt_le_sqrt (show r-b ≤ s-b by linarith)
  have h₂ := Real.sqrt_le_sqrt (show r+b ≤ s+b by linarith)
  have h₃ : denom r b ≤ denom s b := by
    unfold denom
    exact mul_le_mul (mul_le_mul h₁ h₂ (by positivity) (by positivity))
      (add_le_add h₁ h₂) (by positivity) (by positivity)
  have v : 0 ≤ gap s b := le_trans (by positivity)
    (pointwise s b hb (by linarith) hi).1
  have t := (denom_bounds r b hb lo (by linarith)).1
  apply le_of_mul_le_mul_right _ (show 0 < denom r b by linarith)
  exact (mul_le_mul_of_nonneg_left h₃ v).trans_eq
    ((rationalize s b hb (by linarith)).trans (rationalize r b hb lo).symm)

theorem plateau (A b : ℝ) (r w : ℝ → ℝ) (hA : 4 ≤ A)
    (hr : ContinuousOn r (Icc 2 A)) (hw : ContinuousOn w (Icc 2 A))
    (ramp : ∀ a ∈ Icc 2 A, 0 ≤ w a ∧ w a ≤ b)
    (full : ∀ a ∈ Icc 4 A, w a = b)
    (band : ∀ a ∈ Icc 2 A, 1 ≤ r a-w a ∧ r a+w a ≤ 3) :
    b*(A-4)/6 ≤ (∫ a in (2:ℝ)..A, gap (r a) (w a)) ∧
      (∫ a in (2:ℝ)..A, gap (r a) (w a)) ≤ b*(A-2) := by
  let f := fun a => gap (r a) (w a)
  have c : ContinuousOn f (Icc 2 A) := by
    unfold f gap
    apply ContinuousOn.sub
    · apply continuousOn_const.div (hr.sub hw).sqrt
      intro x hx
      exact (Real.sqrt_pos.mpr (show 0 < r x-w x by linarith [(band x hx).1])).ne'
    · apply continuousOn_const.div (hr.add hw).sqrt
      intro x hx
      exact (Real.sqrt_pos.mpr
        (show 0 < r x+w x by linarith [(band x hx).1,(ramp x hx).1])).ne'
  have h24 : (2:ℝ) ≤ 4 := by norm_num
  have h2A := h24.trans hA
  have s₁ : Icc (2:ℝ) 4 ⊆ Icc 2 A := Icc_subset_Icc_right hA
  have s₂ : Icc (4:ℝ) A ⊆ Icc 2 A := Icc_subset_Icc_left h24
  have i₁ := (c.mono s₁).intervalIntegrable_of_Icc h24 (μ:=volume)
  have i₂ := (c.mono s₂).intervalIntegrable_of_Icc hA (μ:=volume)
  have bounds (a : ℝ) (ha : a ∈ Icc 2 A) : w a/6 ≤ f a ∧ f a ≤ w a :=
    pointwise _ _ (ramp a ha).1 (band a ha).1 (band a ha).2
  change b*(A-4)/6 ≤ (∫ a in (2:ℝ)..A, f a) ∧ (∫ a in (2:ℝ)..A, f a) ≤ b*(A-2)
  constructor
  · have z : 0 ≤ ∫ a in (2:ℝ)..4, f a :=
      intervalIntegral.integral_nonneg h24 (fun a ha =>
        le_trans (div_nonneg (ramp a (s₁ ha)).1 (by norm_num)) (bounds a (s₁ ha)).1)
    have m := intervalIntegral.integral_mono_on hA
      (intervalIntegrable_const (c:=b/6)) i₂ (fun a ha => by
        have t := (bounds a (s₂ ha)).1
        rwa [full a ha] at t)
    rw [intervalIntegral.integral_const,smul_eq_mul] at m
    rw [← intervalIntegral.integral_add_adjacent_intervals i₁ i₂]
    linarith only [z,m]
  · have u := intervalIntegral.integral_mono_on h2A (i₁.trans i₂)
      (intervalIntegrable_const (c:=b)) (fun a ha => (bounds a ha).2.trans (ramp a ha).2)
    rw [intervalIntegral.integral_const,smul_eq_mul] at u
    linarith only [u]

theorem integral_load (A r s : ℝ) (w : ℝ → ℝ) (hA : 2 ≤ A) (hrs : r ≤ s)
    (hw : ContinuousOn w (Icc 2 A))
    (hb : ∀ a ∈ Icc 2 A, 0 ≤ w a ∧ 1 ≤ r-w a ∧ s+w a ≤ 3) :
    (∫ a in (2:ℝ)..A, gap s (w a)) ≤ ∫ a in (2:ℝ)..A, gap r (w a) := by
  have c (t : ℝ) (ht : r ≤ t) :
      ContinuousOn (fun a => gap t (w a)) (Icc 2 A) := by
    have h : ContinuousOn (fun _ => t) (Icc 2 A) := continuousOn_const
    unfold gap
    apply ContinuousOn.sub
    · apply continuousOn_const.div (h.sub hw).sqrt
      intro x hx
      exact (Real.sqrt_pos.mpr (show 0 < t-w x by linarith [(hb x hx).2.1])).ne'
    · apply continuousOn_const.div (h.add hw).sqrt
      intro x hx
      exact (Real.sqrt_pos.mpr
        (show 0 < t+w x by linarith [(hb x hx).2.1,(hb x hx).1])).ne'
  exact intervalIntegral.integral_mono_on hA ((c s hrs).intervalIntegrable_of_Icc hA)
    ((c r le_rfl).intervalIntegrable_of_Icc hA)
    (fun a h => monotone_load _ _ _ (hb a h).1 (hb a h).2.1 hrs (hb a h).2.2)

theorem variation_needed (c V δ m : ℝ) (hd : 0 < δ) (hm : 0 < m)
    (limit : c ≤ (5+V)/(δ*m)) : c*δ*m - 5 ≤ V := by
  linarith [(le_div_iff₀ (mul_pos hd hm)).mp limit]

theorem required_bins (c V δ m K : ℝ) (hd : 0 < δ) (hm : 0 < m)
    (limit : c ≤ (5+V)/(δ*m)) (budget : V ≤ 2*(K-1)) :
    (c*δ*m - 3)/2 ≤ K := by
  linarith [variation_needed c V δ m hd hm limit]

theorem target (p A b V δ K : ℝ) (hd : 0 < δ) (hb : 0 < b) (hA : 4 < A)
    (limit : |2*p-1| ≤ (5+V)/(δ*(b*(A-4)/6))) (budget : V ≤ 2*(K-1)) :
    ((2*p-1)*δ*b*(A-4)/6-3)/2 ≤ K := by
  have h : 0 < b*(A-4)/6 := by exact div_pos (mul_pos hb (by linarith)) (by norm_num)
  have v := required_bins (2*p-1) _ _ _ _ hd h ((le_abs_self _).trans limit) budget
  linarith only [v]

theorem example_count (p V : ℝ) (K : ℕ) (hp : 9/10 ≤ p)
    (limit : |2*p-1| ≤ (5+V)/((2:ℝ)^20*((1/256)*(25-4)/6)))
    (budget : V ≤ 2*((K:ℝ)-1)) : 5733 ≤ K := by
  have h := target p 25 (1/256) V (2^20) (K:ℝ) (by norm_num) (by norm_num)
    (by norm_num) limit budget
  have u : (5732:ℝ) < (K:ℝ) := by linarith
  have z : 5732 < K := by exact_mod_cast u
  exact Nat.succ_le_of_lt z

theorem spin_alone (p : ℝ)
    (limit : |2*p-1| ≤ 5/((2:ℝ)^20*((1/256)*(25-4)/6))) : p < 50018/100000 := by
  linarith [(abs_le.mp limit).2]

theorem bin_tolerance (K δ b A ε : ℝ) (hk : 0 < K) (he : 0 < ε)
    (bins : δ*b*(A-2)/ε ≤ K) : δ*b*(A-2)/K ≤ ε := by
  rw [div_le_iff₀ hk]
  linarith [(div_le_iff₀ he).mp bins]

theorem variation_jumps {E : Type*} [NormedAddCommGroup E]
    (g : ℕ → E) (n : ℕ) (hg : ∀ i ≤ n, ‖g i‖ ≤ 1) :
    (∑ i ∈ Finset.range n, ‖g (i+1)-g i‖) ≤ 2*(n:ℝ) := by
  calc
    _ ≤ ∑ _i ∈ Finset.range n, (2:ℝ) := by
      apply Finset.sum_le_sum
      intro i hi
      have h := Finset.mem_range.mp hi
      exact (norm_sub_le _ _).trans (by
        linarith [hg (i+1) (Nat.succ_le_of_lt h), hg i h.le])
    _ = _ := by simp [mul_comm]

def ramp (t : ℝ) : ℝ := 10*t^3 - 15*t^4 + 6*t^5

theorem ramp_bounds (t : ℝ) (ht : t ∈ Icc (0:ℝ) 1) : ramp t ∈ Icc (0:ℝ) 1 := by
  have aux (x : ℝ) (hx : 0 ≤ x) : 0 ≤ ramp x := by
    rw [ramp,show 10*x^3-15*x^4+6*x^5 = x^3*(6*(x-5/4)^2+5/8) by ring]
    positivity
  exact ⟨aux t ht.1,by
    have h := aux (1-t) (by linarith [ht.2])
    unfold ramp at h ⊢
    linarith only [h]⟩

theorem ramp_derivative_bounds (a t : ℝ) (ha : a ∈ Icc (2:ℝ) 4)
    (ht : t ∈ Icc (0:ℝ) 1) :
    a*|15*t^2*(1-t)^2| ≤ 4 ∧ a^2*|15*t*(1-t)*(1-2*t)| ≤ 24 := by
  have u := mul_nonneg ht.1 (sub_nonneg.mpr ht.2)
  have v : t*(1-t) ≤ 1/4 := by nlinarith [sq_nonneg (t-1/2)]
  have w : (t*(1-t)*(1-2*t))^2 ≤ 1/108 := by
    have z := mul_nonneg (sq_nonneg (t*(1-t)-1/6))
      (show 0 ≤ 4*(t*(1-t))+1/3 by linarith)
    linarith only [z]
  have c : |15*t^2*(1-t)^2| ≤ 1 := by
    rw [abs_of_nonneg (by positivity : 0 ≤ 15*t^2*(1-t)^2)]
    linarith only [pow_le_pow_left₀ u v 2]
  have d : |15*t*(1-t)*(1-2*t)| ≤ 3/2 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [sq_abs]
    linarith only [w]
  exact ⟨(mul_le_mul ha.2 c (abs_nonneg _) (by norm_num)).trans (by norm_num),
    (mul_le_mul (pow_le_pow_left₀ (by linarith [ha.1]) ha.2 2) d
      (abs_nonneg _) (by norm_num)).trans (by norm_num)⟩

theorem pressure (M u v : ℝ) (hm : |M-1| ≤ 1/256)
    (hu : |u| ≤ 4/256) (hv : |v| ≤ 24/256) :
    0 < 4*M-4*u+v ∧ 4*M-4*u+v < 3*(4*M-u) ∧
    0 < M-u ∧ M-u < 3*M := by
  rcases abs_le.mp hm with ⟨_,_⟩
  rcases abs_le.mp hu with ⟨_,_⟩
  rcases abs_le.mp hv with ⟨_,_⟩
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem ramp_first (x : ℝ) : HasDerivAt (fun a => ramp ((a-2)/2))
    (15*((x-2)/2)^2*(1-(x-2)/2)^2) x := by
  have g := ((hasDerivAt_id' x).sub_const 2).div_const 2
  convert ((((g.pow 3).const_mul 10).sub ((g.pow 4).const_mul 15)).add
    ((g.pow 5).const_mul 6)) using 1
  · rfl
  · norm_num; ring

theorem ramp_second (x : ℝ) : HasDerivAt
    (fun a => 15*((a-2)/2)^2*(1-(a-2)/2)^2)
    (15*((x-2)/2)*(1-(x-2)/2)*(1-2*((x-2)/2))) x := by
  have g := ((hasDerivAt_id' x).sub_const 2).div_const 2
  convert (((g.pow 2).const_mul 15).mul ((g.const_sub 1).pow 2)) using 1
  norm_num [Pi.pow_apply]; ring

theorem reciprocal_variation (m : ℝ) (f : ℕ → ℝ) (n : ℕ)
    (hm : 0 < m) (low : ∀ i ≤ n, m ≤ f i)
    (dec : ∀ i < n, f (i+1) ≤ f i) :
    (∑ i ∈ Finset.range n, |1/f (i+1) - 1/f i|) ≤ 1/m := by
  calc
    _ = ∑ i ∈ Finset.range n, (1/f (i+1) - 1/f i) := by
      apply Finset.sum_congr rfl
      intro i hi
      have h := Finset.mem_range.mp hi
      exact abs_of_nonneg (sub_nonneg.mpr
        (one_div_le_one_div_of_le (hm.trans_le (low _ (Nat.succ_le_of_lt h))) (dec i h)))
    _ = 1/f n - 1/f 0 := Finset.sum_range_sub (fun i => 1/f i) n
    _ ≤ 1/m := sub_le_self _ (one_div_nonneg.mpr (hm.le.trans (low 0 (Nat.zero_le n))))
      |>.trans (one_div_le_one_div_of_le hm (low _ le_rfl))

#print axioms root_band
#print axioms cancellation
#print axioms rationalize
#print axioms denom_bounds
#print axioms pointwise
#print axioms monotone_load
#print axioms plateau
#print axioms integral_load
#print axioms variation_needed
#print axioms required_bins
#print axioms target
#print axioms example_count
#print axioms spin_alone
#print axioms bin_tolerance
#print axioms variation_jumps
#print axioms ramp_bounds
#print axioms ramp_derivative_bounds
#print axioms pressure
#print axioms ramp_first
#print axioms ramp_second
#print axioms reciprocal_variation
end
end Storage
