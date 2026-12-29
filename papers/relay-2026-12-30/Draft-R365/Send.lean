import Mathlib

/-!
Bounds along a specified history of interventions. p is the conditional
success probability, q is the product baseline, e the calibration angle
and a the interaction action. The angle triangle is a premise. No
independence of stages is invoked.
-/

namespace Send365
open Real Finset

structure Stage (p q e a : ℝ) : Prop where
  prob : p ∈ Set.Icc (0 : ℝ) 1
  base : 0 ≤ q
  calibration : e ∈ Set.Icc (0 : ℝ) (π/4)
  action : 0 ≤ a
  bound : q ≤ cos (π/4 - e) ^ 2
  angle : arccos (√q) ≤ arccos (√p) + a

noncomputable def gap (e a : ℝ) := max (π/4 - e - a) 0

theorem gap_mem {p q e a : ℝ} (h : Stage p q e a) :
    gap e a ∈ Set.Icc (0 : ℝ) (π/4) := by
  exact ⟨le_max_right _ _,max_le (by linarith [h.calibration.1,h.action]) (by linarith [pi_pos])⟩

theorem single {p q e a : ℝ} (h : Stage p q e a) :
    p ≤ cos (gap e a) ^ 2 := by
  have he : 0 ≤ π/4 - e := by linarith [h.calibration.2]
  have he' : π/4 - e ≤ π/2 := by linarith [h.calibration.1,pi_pos]
  have hc := cos_nonneg_of_mem_Icc (x := π/4-e) ⟨by linarith [pi_pos],he'⟩
  have hq : π/4 - e ≤ arccos (√q) := by
    have hq' := sqrt_le_sqrt h.bound
    rw [sqrt_sq hc] at hq'
    have hab := antitone_arccos hq'
    rwa [arccos_cos he (by linarith [pi_pos])] at hab
  have hg : gap e a ≤ arccos (√p) := max_le (by linarith [h.angle]) (arccos_nonneg _)
  have hs := cos_le_cos_of_nonneg_of_le_pi (gap_mem h).1 (arccos_le_pi _) hg
  have hu : √p ≤ 1 := by simpa using sqrt_le_sqrt h.prob.2
  rw [cos_arccos (by linarith [sqrt_nonneg p]) hu] at hs
  simpa only [sq_sqrt h.prob.1] using pow_le_pow_left₀ (sqrt_nonneg p) hs 2

theorem cos_sq_exp {x : ℝ} (hx : x ∈ Set.Icc (0 : ℝ) (π/4)) :
    cos x ^ 2 ≤ exp (-(x ^ 2)) := by
  let f := fun y : ℝ => cos y ^ 2 * exp (y ^ 2)
  have hf : AntitoneOn f (Set.Icc 0 (π/4)) := by
    apply antitoneOn_of_deriv_nonpos (convex_Icc _ _) (by unfold f; fun_prop)
      (by unfold f; fun_prop)
    intro y hy
    rw [interior_Icc] at hy
    have hy' : y < π/2 := by linarith [hy.2,pi_pos]
    have hc : 0 < cos y := cos_pos_of_mem_Ioo ⟨by linarith [hy.1,pi_pos],hy'⟩
    have ht := le_tan hy.1.le hy'
    rw [tan_eq_sin_div_cos, le_div_iff₀ hc] at ht
    have hh := ((hasDerivAt_cos y).pow 2).mul (((hasDerivAt_id' y).pow 2).exp)
    have hd : HasDerivAt f
        (↑(2:ℕ) * cos y ^ (2 - 1) * -sin y * exp (y ^ 2) +
         cos y ^ 2 * (exp (y ^ 2) * (↑(2:ℕ) * y ^ (2 - 1) * 1))) y := hh
    rw [hd.deriv]
    convert mul_nonpos_of_nonneg_of_nonpos
      (show 0 ≤ 2 * cos y * exp (y^2) by positivity) (sub_nonpos.mpr ht) using 1
    ring
  have h := hf (show (0 : ℝ) ∈ Set.Icc 0 (π/4) from ⟨le_rfl,by linarith [pi_pos]⟩) hx hx.1
  rw [exp_neg, ← one_div, le_div_iff₀ (exp_pos _)]
  simpa [f] using h

theorem single_exp {p q e a : ℝ} (h : Stage p q e a) :
    p ≤ exp (-(gap e a ^ 2)) :=
  (single h).trans (cos_sq_exp (gap_mem h))

/-- AM-GM and Jensen for any nonnegative gaps in the quarter interval. -/
theorem cosine_product {n : ℕ} (hn : 0 < n) (g : Fin n → ℝ)
    (hg : ∀ i, g i ∈ Set.Icc (0 : ℝ) (π/4))
    (u : ℝ) (hu : 0 ≤ u) (havg : n*u ≤ ∑ i, g i) :
    ∏ i, cos (g i) ≤ cos u ^ n := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hm (i : Fin n) : g i ∈ Set.Icc (-(π/2)) (π/2) :=
    ⟨by linarith [(hg i).1,pi_pos],by linarith [(hg i).2,pi_pos]⟩
  have hz (i : Fin n) : 0 ≤ cos (g i) := cos_nonneg_of_mem_Icc (hm i)
  have hmean : (∑ i, cos (g i)) / n ≤ cos ((∑ i, g i) / n) := by
    have hj := strictConcaveOn_cos_Icc.concaveOn.le_map_sum
      (t := (univ : Finset (Fin n))) (w := fun _ => (n : ℝ)⁻¹)
      (fun i _ => by positivity) (by simp [hn.ne']) (fun i _ => hm i)
    simpa only [smul_eq_mul,← Finset.mul_sum,div_eq_inv_mul] using hj
  have hlo : u ≤ (∑ i, g i) / n := (le_div_iff₀ hn').mpr (by rwa [mul_comm])
  have hhi : (∑ i, g i) / n ≤ π := by
    rw [div_le_iff₀ hn']
    calc
      _ ≤ ∑ _i : Fin n, π := sum_le_sum (fun i _ => by linarith [(hg i).2,pi_pos])
      _ = _ := by simp [mul_comm]
  have hgm := Real.geom_mean_le_arith_mean (univ : Finset (Fin n))
    (fun _ => (1 : ℝ)) (fun i => cos (g i)) (fun i _ => zero_le_one)
    (by simpa using hn') (fun i _ => hz i)
  have hroot : (∏ i, cos (g i)) ^ ((n : ℝ)⁻¹) ≤ (∑ i, cos (g i)) / n := by
    simpa using hgm
  have h0 : 0 ≤ ∏ i, cos (g i) := prod_nonneg (fun i _ => hz i)
  have h := pow_le_pow_left₀ (Real.rpow_nonneg h0 _)
    (hroot.trans (hmean.trans (cos_le_cos_of_nonneg_of_le_pi hu hhi hlo))) n
  rwa [Real.rpow_inv_natCast_pow h0 hn.ne'] at h

/-- Conditional probabilities are evaluated along the all-success path.
The sum of the expenditures is a hard bound on that path. -/
theorem aggregate {n : ℕ} {p q e a : Fin n → ℝ} {t : ℝ}
    (st : ∀ i, Stage (p i) (q i) (e i) (a i))
    (ht : t ∈ Set.Icc (0 : ℝ) (π/4)) (cost : ∑ i, (e i+a i) ≤ n*t) :
    ∏ i, p i ≤ (cos (π/4-t) ^ 2) ^ n := by
  by_cases hn : n = 0
  · subst n; simp
  let g := fun i => gap (e i) (a i)
  have hg : ∀ i, g i ∈ Set.Icc (0 : ℝ) (π/4) := fun i => gap_mem (st i)
  have hsum : n * (π/4-t) ≤ ∑ i, g i := by
    calc
      _ ≤ ∑ i, (π/4 - (e i+a i)) := by
        rw [sum_sub_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
        linarith
      _ ≤ _ := sum_le_sum (fun i _ => by
        dsimp [g,gap]
        rw [← sub_sub]
        exact le_max_left _ _)
  have hc := cosine_product (Nat.pos_of_ne_zero hn) g hg (π/4-t)
    (sub_nonneg.mpr ht.2) hsum
  have h0 : 0 ≤ ∏ i, cos (g i) := prod_nonneg (fun i _ =>
    cos_nonneg_of_mem_Icc ⟨by linarith [(hg i).1,pi_pos],by linarith [(hg i).2,pi_pos]⟩)
  calc
    _ ≤ ∏ i, cos (g i)^2 := prod_le_prod₀ (fun i _ => (st i).prob.1) (fun i _ => single (st i))
    _ = (∏ i, cos (g i))^2 := prod_pow _ _ _
    _ ≤ (cos (π/4-t)^n)^2 := pow_le_pow_left₀ h0 hc _
    _ = _ := by rw [← pow_mul, ← pow_mul, Nat.mul_comm]

/-- For any split of the budget the scalar assumptions allow equality.
This is a scalar witness, without any claim of physical realizability. -/
theorem sharp (n : ℕ) {e t : ℝ} (ht : t ∈ Set.Icc (0 : ℝ) (π/4))
    (he : e ∈ Set.Icc (0 : ℝ) t) :
    ∃ p q : Fin n → ℝ, (∀ i, Stage (p i) (q i) e (t-e)) ∧
      (∑ _i : Fin n, (e + (t-e))) = n*t ∧
      ∏ i, p i = (cos (π/4-t) ^ 2) ^ n := by
  refine ⟨fun _ => cos (π/4-t)^2, fun _ => cos (π/4-e)^2, ?_, by simp, by simp⟩
  intro i
  have hm (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) (π/4)) :
      arccos (√(cos (π/4-x)^2)) = π/4-x := by
    have hc := cos_nonneg_of_mem_Icc (x := π/4-x)
      ⟨by linarith [hx.2,pi_pos],by linarith [hx.1,pi_pos]⟩
    rw [sqrt_sq hc, arccos_cos (by linarith [hx.2]) (by linarith [hx.1,pi_pos])]
  have hc : e ∈ Set.Icc (0 : ℝ) (π/4) := ⟨he.1,he.2.trans ht.2⟩
  refine ⟨⟨sq_nonneg _, ?_⟩, sq_nonneg _, hc, sub_nonneg.mpr he.2, le_rfl, ?_⟩
  · nlinarith [sin_sq_add_cos_sq (π/4-t),sq_nonneg (sin (π/4-t))]
  · rw [hm e hc,hm t ht]
    linarith

theorem aggregate_exp {n : ℕ} {p q e a : Fin n → ℝ} {t : ℝ}
    (st : ∀ i, Stage (p i) (q i) (e i) (a i))
    (ht : t ∈ Set.Icc (0 : ℝ) (π/4)) (cost : ∑ i, (e i+a i) ≤ n*t) :
    ∏ i, p i ≤ exp (-(n * (π/4-t)^2)) := by
  have hg : π/4-t ∈ Set.Icc (0 : ℝ) (π/4) := ⟨sub_nonneg.mpr ht.2,by linarith [ht.1]⟩
  rw [← mul_neg,exp_natCast_mul]
  exact (aggregate st ht cost).trans (pow_le_pow_left₀ (sq_nonneg _) (cos_sq_exp hg) _)

theorem thirty_two {p q e a : Fin 32 → ℝ}
    (st : ∀ i, Stage (p i) (q i) (e i) (a i))
    (cost : ∑ i, (e i+a i) ≤ 32*(π/8)) :
    ∏ i, p i < 631 / 100000 := by
  have ht : π/8 ∈ Set.Icc (0 : ℝ) (π/4) :=
    ⟨by linarith [pi_pos],by linarith [pi_pos]⟩
  have hs : cos (π/4 - π/8) ^ 2 ≤ 85356 / 100000 := by
    rw [show π/4 - π/8 = π/8 by ring,cos_pi_div_eight,div_pow,sq_sqrt (by positivity)]
    nlinarith [sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)]
  calc
    _ ≤ _ := aggregate st ht (by simpa using cost)
    _ ≤ (85356 / 100000 : ℝ) ^ 32 := pow_le_pow_left₀ (sq_nonneg _) hs _
    _ < _ := by norm_num

#print axioms gap_mem
#print axioms single
#print axioms cos_sq_exp
#print axioms single_exp
#print axioms cosine_product
#print axioms aggregate
#print axioms sharp
#print axioms aggregate_exp
#print axioms thirty_two

end Send365
