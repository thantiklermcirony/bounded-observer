import Mathlib

/-!
The scalar optimization of two rotation bounds. The action budget q and
the common product rotation φ are inputs. These statements do not show
that particular dynamics can supply the two amplitudes simultaneously.
-/

namespace Action364
open Real

noncomputable def a (q φ : ℝ) := cos (max (φ - q) 0)
noncomputable def b (q φ : ℝ) := cos (max (π/2 - φ - q) 0)
noncomputable def left (q φ : ℝ) := a q φ ^ 12 * b q φ ^ 4
noncomputable def right (q φ : ℝ) := a q φ ^ 8 * b q φ ^ 8
noncomputable def cap (q : ℝ) := (1 + sin (2*q))/2

theorem b_sine (q φ : ℝ) : b q φ = sin (min (φ+q) (π/2)) := by
  unfold b
  rw [← cos_pi_div_two_sub]
  congr 1
  rcases le_total (φ+q) (π/2) with h | h
  · rw [min_eq_left h, max_eq_left (by linarith)]
    ring
  · rw [min_eq_right h,max_eq_right (by linarith)]
    ring

/-- The two deficits may always be reduced to sum exactly to π/2 − 2q. -/
theorem reduce {q φ : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) (hφ : φ ∈ Set.Icc 0 (π/2)) :
    ∃ u v : ℝ, 0 ≤ u ∧ 0 ≤ v ∧ u+v = π/2 - 2*q ∧
      (0 ≤ a q φ ∧ a q φ ≤ cos u) ∧ (0 ≤ b q φ ∧ b q φ ≤ cos v) := by
  obtain ⟨hq0,hq1⟩ := hq
  obtain ⟨hφ0,hφ1⟩ := hφ
  let A := max (φ-q) 0
  let B := max (π/2-φ-q) 0
  let t := π/2 - 2*q
  have ha : 0 ≤ A := le_max_right _ _
  have hb : 0 ≤ B := le_max_right _ _
  have ha' : A ≤ π/2 := max_le (by linarith) (by linarith)
  have hb' : B ≤ π/2 := max_le (by linarith) (by linarith)
  have ht : 0 ≤ t := by dsimp [t]; linarith
  have ht' : t ≤ A+B := by
    have h1 : φ-q ≤ A := le_max_left _ _
    have h2 : π/2-φ-q ≤ B := le_max_left _ _
    dsimp [t]
    linarith
  have hu : 0 ≤ min A t := le_min ha ht
  have hv : 0 ≤ t - min A t := sub_nonneg.mpr (min_le_right _ _)
  have hv' : t - min A t ≤ B := by
    rw [sub_le_iff_le_add, ← min_add_add_left]
    exact le_min (by linarith) (by linarith)
  refine ⟨min A t, t - min A t, hu, hv, by ring, ⟨?_,?_⟩, ⟨?_,?_⟩⟩
  · exact cos_nonneg_of_mem_Icc (x := A) ⟨by linarith,ha'⟩
  · exact cos_le_cos_of_nonneg_of_le_pi hu (by linarith) (min_le_left _ _)
  · exact cos_nonneg_of_mem_Icc (x := B) ⟨by linarith,hb'⟩
  · exact cos_le_cos_of_nonneg_of_le_pi hv (by linarith) hv'

theorem product_cap {q φ : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) (hφ : φ ∈ Set.Icc 0 (π/2)) :
    0 ≤ a q φ * b q φ ∧ a q φ * b q φ ≤ cap q := by
  obtain ⟨u,v,_,_,hs,⟨ha,ha'⟩,⟨hb,hb'⟩⟩ := reduce hq hφ
  refine ⟨mul_nonneg ha hb, ?_⟩
  calc
    _ ≤ cos u * cos v := mul_le_mul ha' hb' hb (ha.trans ha')
    _ = (cos (u-v) + cos (u+v))/2 := by rw [cos_sub,cos_add]; ring
    _ ≤ _ := by rw [hs,cos_pi_div_two_sub]; unfold cap; linarith [cos_le_one (u-v)]

theorem simple {q φ : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) (hφ : φ ∈ Set.Icc 0 (π/2)) :
    left q φ ≤ cap q ^ 4 ∧ right q φ ≤ cap q ^ 4 := by
  obtain ⟨_,_,_,_,_,⟨ha,ha'⟩,_⟩ := reduce hq hφ
  have ha1 : a q φ ≤ 1 := ha'.trans (cos_le_one _)
  obtain ⟨h,h'⟩ := product_cap hq hφ
  have h1 : cap q ≤ 1 := by unfold cap; linarith [sin_le_one (2*q)]
  constructor
  · calc
      _ = (a q φ * b q φ) ^ 4 * a q φ ^ 8 := by unfold left; ring
      _ ≤ cap q ^ 4 * (1 : ℝ) ^ 8 := by gcongr
      _ = _ := by norm_num
  · calc
      _ = (a q φ * b q φ) ^ 8 := by rw [right, mul_pow]
      _ ≤ cap q ^ 8 := by gcongr
      _ ≤ _ := pow_le_pow_of_le_one (h.trans h') h1 (by decide)

/-- At the midpoint the exact right optimum is the eighth power. -/
theorem right_optimum {q : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) :
    right q (π/4) = cap q ^ 8 ∧
    ∀ φ ∈ Set.Icc (0 : ℝ) (π/2), right q φ ≤ right q (π/4) := by
  have e : a q (π/4) * b q (π/4) = cap q := by
    have h := sub_nonneg.mpr hq.2
    rw [a,b,show π/2 - π/4 - q = π/4 - q by ring,max_eq_left h]
    have hs : cos ((π/4-q)+(π/4-q)) = sin (2*q) := by
      rw [show π/4-q+(π/4-q) = π/2-2*q by ring,cos_pi_div_two_sub]
    rw [cos_add] at hs
    unfold cap
    nlinarith [sin_sq_add_cos_sq (π/4-q)]
  have e' : right q (π/4) = cap q ^ 8 := by rw [right,← mul_pow,e]
  refine ⟨e', fun φ hφ => ?_⟩
  rw [e',right,← mul_pow]
  exact pow_le_pow_left₀ (product_cap hq hφ).1 (product_cap hq hφ).2 _

/-- At the sharp left bound the second tangent is three times the first. -/
structure Balanced (q c d : ℝ) : Prop where
  c0 : 0 ≤ c
  d0 : 0 ≤ d
  total : c+d = π/2 - 2*q
  cp : 0 < cos c
  dp : 0 < cos d
  station : sin d * cos c = 3 * sin c * cos d

theorem balance_exists {q : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) :
    ∃ c d, Balanced q c d := by
  let t := π/2 - 2*q
  have ht : 0 ≤ t := by dsimp [t]; linarith [hq.2]
  have ht' : t ≤ π/2 := by dsimp [t]; linarith [hq.1]
  have hs : 0 ≤ sin t := sin_nonneg_of_nonneg_of_le_pi ht (by linarith [pi_pos])
  let f := fun x : ℝ => sin (t-x) * cos x - 3 * sin x * cos (t-x)
  have hf : Continuous f := by unfold f; fun_prop
  have hft : f t ≤ 0 := by simp [f]; linarith
  have hf0 : 0 ≤ f 0 := by simpa [f] using hs
  obtain ⟨c,⟨hc,hct⟩,he⟩ := intermediate_value_Icc' ht hf.continuousOn
    (show (0 : ℝ) ∈ Set.Icc (f t) (f 0) from ⟨hft,hf0⟩)
  unfold f at he
  have hc' : c < π/2 := by
    by_contra! bad
    have h1 : c = π/2 := by linarith
    have h2 : t-c = 0 := by linarith
    norm_num [h2,h1,show t = π/2 by linarith] at he
  have hd' : t-c < π/2 := by
    by_contra! bad
    have h1 : c = 0 := by linarith
    have h2 : t = π/2 := by linarith
    norm_num [h1,h2] at he
  exact ⟨c,t-c,hc,sub_nonneg.mpr hct,by dsimp [t]; ring,
    cos_pos_of_mem_Ioo ⟨by linarith [pi_pos],hc'⟩,
    cos_pos_of_mem_Ioo ⟨by linarith [pi_pos],hd'⟩,sub_eq_zero.mp he⟩

theorem weighted {x y : ℝ} (hx : 0 ≤ x) (h : 3*x+y ≤ 4) : x^3*y ≤ 1 := by
  calc
    _ ≤ x^3*(4-3*x) := mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = 1-(x-1)^2*(3*x^2+2*x+1) := by ring
    _ ≤ _ := sub_le_self 1 (by positivity)

theorem left_bound {q φ c d : ℝ} (hq : q ∈ Set.Icc 0 (π/4))
    (hφ : φ ∈ Set.Icc 0 (π/2)) (bal : Balanced q c d) :
    left q φ ≤ cos c ^ 12 * cos d ^ 4 := by
  obtain ⟨u,v,_,_,hs,⟨ha,ha'⟩,⟨hb,hb'⟩⟩ := reduce hq hφ
  have hc := bal.cp
  have hd := bal.dp
  let t := u-c
  have id : 3 * cos u * cos d + cos v * cos c = 4 * cos t * cos c * cos d := by
    have hu : u = c+t := by dsimp [t]; ring
    have hv : v = d-t := by dsimp [t]; linarith [bal.total]
    rw [hu,hv,cos_add c t,cos_sub d t]
    linear_combination sin t * bal.station
  have key : 3*(cos u / cos c) + cos v / cos d ≤ 4 := by
    field_simp
    nlinarith only [id, mul_le_mul_of_nonneg_right (cos_le_one t)
      (show 0 ≤ cos c * cos d by positivity)]
  have hu := ha.trans ha'
  have hv := hb.trans hb'
  have bound : cos u^3 * cos v ≤ cos c^3 * cos d := by
    have h := weighted (div_nonneg hu hc.le) key
    rw [div_pow, div_mul_div_comm] at h
    simpa using (div_le_iff₀ (show 0 < cos c ^ 3 * cos d by positivity)).mp h
  calc
    _ = (a q φ^3 * b q φ)^4 := by unfold left; ring
    _ ≤ (cos c^3 * cos d)^4 := pow_le_pow_left₀ (by positivity)
      ((mul_le_mul (pow_le_pow_left₀ ha ha' 3) hb' hb (by positivity)).trans bound) 4
    _ = _ := by ring

theorem left_optimum {q c d : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) (bal : Balanced q c d) :
    q+c ∈ Set.Icc (0 : ℝ) (π/2) ∧ left q (q+c) = cos c ^ 12 * cos d ^ 4 ∧
      ∀ φ ∈ Set.Icc (0 : ℝ) (π/2), left q φ ≤ left q (q+c) ∧ right q φ ≤ left q (q+c) := by
  have e : left q (q+c) = cos c ^ 12 * cos d ^ 4 := by
    rw [left,a,b,show q+c-q = c by ring,show π/2-(q+c)-q = d by linarith [bal.total],
      max_eq_left bal.c0,max_eq_left bal.d0]
  refine ⟨⟨by linarith [hq.1,bal.c0],by linarith [hq.1,bal.d0,bal.total]⟩, e, ?_⟩
  intro φ hφ
  rw [e]
  refine ⟨left_bound hq hφ bal, ?_⟩
  have hmid : right q (π/4) = left q (π/4) := by
    rw [left,right,a,b,show π/2-π/4-q=π/4-q by ring]; ring
  exact ((right_optimum hq).2 φ hφ).trans
    (hmid.le.trans (left_bound hq ⟨by linarith [pi_pos],by linarith [pi_pos]⟩ bal))

/-- The maximizing left rotation has an elementary closed form. -/
theorem rotation {q c d : ℝ} (hq : q ∈ Set.Icc 0 (π/4)) (bal : Balanced q c d) :
    q+c = π/4 - arcsin (cos (2*q) / 2) / 2 := by
  have hs : sin (d-c) = cos (2*q)/2 := by
    have h : sin (c+d) = cos (2*q) := by rw [bal.total, sin_pi_div_two_sub]
    rw [← h, sin_sub, sin_add]
    nlinarith only [bal.station]
  have h : -(π/2) ≤ d-c := by linarith [bal.d0, bal.total, hq.1]
  have h' : d-c ≤ π/2 := by linarith [bal.c0, bal.total, hq.1]
  rw [← hs, arcsin_sin h h']
  linarith [bal.total]

/-- At zero action the exact simultaneous upper bound is attained on the left. -/
theorem zero_action :
    left 0 (π/6) = (3/4 : ℝ)^6 * (1/4 : ℝ)^2 ∧
    ∀ φ ∈ Set.Icc (0 : ℝ) (π/2), left 0 φ ≤ left 0 (π/6) ∧ right 0 φ ≤ left 0 (π/6) := by
  have hb : Balanced 0 (π/6) (π/3) := by
    refine ⟨by linarith [pi_pos],by linarith [pi_pos],by ring,?_,?_,?_⟩
    · rw [cos_pi_div_six]; positivity
    · rw [cos_pi_div_three]; norm_num
    · rw [sin_pi_div_three,cos_pi_div_six,sin_pi_div_six,cos_pi_div_three]
      nlinarith [sq_sqrt (show (0 : ℝ) ≤ 3 by norm_num)]
  have h := left_optimum ⟨le_rfl,by linarith [pi_pos]⟩ hb
  rw [zero_add] at h
  refine ⟨?_,h.2.2⟩
  have hs : cos (π/6) ^ 2 = (3/4 : ℝ) := by
    rw [cos_pi_div_six,div_pow,sq_sqrt (by norm_num)]
    norm_num
  rw [h.2.1,show (12 : ℕ) = 2 * 6 from rfl,pow_mul,hs,cos_pi_div_three]
  norm_num

#print axioms b_sine
#print axioms reduce
#print axioms product_cap
#print axioms simple
#print axioms right_optimum
#print axioms balance_exists
#print axioms weighted
#print axioms left_bound
#print axioms left_optimum
#print axioms rotation
#print axioms zero_action

end Action364
