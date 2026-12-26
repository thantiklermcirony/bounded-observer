import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Readout213
noncomputable section

-- G = x - y, D = y + z, X = x + z. H is the positive square root of G X.
structure Run where
  m : ℝ
  R : ℝ
  L : ℝ
  δ : ℝ
  G : ℝ
  D : ℝ
  X : ℝ
  hm : 0 < m
  hR : 0 < R
  hL : 0 < L
  hδ : 0 < δ
  gap : δ ≤ G
  loD : 2*m ≤ D
  hiD : D ≤ 2*R
  loX : 2*m ≤ X
  hiX : X ≤ 2*R
  split : X = G + D

def fromRoots {m R L δ x y z : ℝ} (hm : 0 < m) (hL : 0 < L) (hδ : 0 < δ)
    (hx : x ∈ Set.Icc m R) (hy : y ∈ Set.Icc m R) (hz : z ∈ Set.Icc m R)
    (hg : δ ≤ x-y) : Run :=
  ⟨m, R, L, δ, x-y, y+z, x+z, hm, hm.trans_le (hx.1.trans hx.2), hL, hδ, hg,
   by linarith [hy.1, hz.1], by linarith [hy.2, hz.2],
   by linarith [hx.1, hz.1], by linarith [hx.2, hz.2], by ring⟩

variable (a : Run)

def Run.H := Real.sqrt (a.G * a.X)
def Run.s := a.δ / (2*a.R*a.L)
def Run.T := a.L / a.H
def Run.M := a.δ*a.m / (2*a.L*a.H)
def Run.ν := a.s*a.H*a.D / (2*a.G)
def Run.h := a.s*a.X/a.G
def Run.offset (j : ℕ) := 2^j * (a.L/(2*a.R))

theorem positive_data : 0 < a.G ∧ 0 < a.D ∧ 0 < a.X ∧ 0 < a.H ∧ 0 < a.s ∧
    0 < a.T ∧ 0 < a.M ∧ 0 < a.ν := by
  have hg := a.hδ.trans_le a.gap
  have hd : 0 < a.D := by linarith [a.loD, a.hm]
  have hx : 0 < a.X := by linarith [a.loX, a.hm]
  have hh : 0 < a.H := Real.sqrt_pos.mpr (mul_pos hg hx)
  have hδ := a.hδ
  have hr := a.hR
  have hl := a.hL
  have hm := a.hm
  have hs : 0 < a.s := by unfold Run.s; positivity
  refine ⟨hg, hd, hx, hh, hs, ?_, ?_, ?_⟩
  · unfold Run.T; positivity
  · unfold Run.M; positivity
  · unfold Run.ν; positivity

theorem pulse_bounds : a.T*a.M ≤ 1/4 ∧ a.ν*a.T ≤ 1/2 := by
  obtain ⟨hg, hd, hx, hh, _⟩ := positive_data a
  have hl := a.hL
  have hr := a.hR
  have hs : a.H^2 = a.G*a.X := Real.sq_sqrt (mul_pos hg hx).le
  constructor
  · unfold Run.T Run.M
    field_simp
    nlinarith only [hs, mul_le_mul a.gap a.loX (by linarith [a.hm]) hg.le]
  · unfold Run.ν Run.s Run.T
    field_simp
    nlinarith only [mul_le_mul a.gap a.hiD hd.le hg.le]

theorem companion : a.s < a.h ∧ a.h ≤ 1/a.L ∧ a.G = a.D/(a.h/a.s-1) := by
  obtain ⟨hg, hd, _, _, hS, _⟩ := positive_data a
  have hl := a.hL
  have hr := a.hR
  have hs : a.s < a.h := by
    unfold Run.h
    exact (lt_div_iff₀ hg).mpr (mul_lt_mul_of_pos_left (by linarith [a.split]) hS)
  refine ⟨hs, ?_, ?_⟩
  · unfold Run.h Run.s
    field_simp
    nlinarith only [mul_le_mul_of_nonneg_left a.hiX a.hδ.le,
      mul_le_mul_of_nonneg_right a.gap hr.le]
  · have ht : 0 < a.h/a.s-1 := by rw [sub_pos, lt_div_iff₀ hS]; simpa using hs
    apply (eq_div_iff ht.ne').mpr
    unfold Run.h
    field_simp
    linarith [a.split]

theorem cosine_floor {u : ℝ} (hu : |u| ≤ 1/2) : 7/8 ≤ Real.cos u := by
  obtain ⟨hl, hr⟩ := abs_le.mp hu
  nlinarith [Real.one_sub_sq_div_two_le_cos (x := u)]

-- B is the modulus of the exact integral, b the modulus of the companion.
theorem amplitude {B b : ℝ}
    (hB : a.M*Real.cos (a.ν*a.T) - a.M*(a.T*a.M/(1-a.T*a.M)) ≤ B)
    (hb : b = B/(2*a.ν)) : a.m/(8*a.R) < b := by
  obtain ⟨hg, hd, hx, hh, _, ht, hm, hn⟩ := positive_data a
  have hl := a.hL
  have hr := a.hR
  have hδ := a.hδ
  obtain ⟨hp, hf⟩ := pulse_bounds a
  have hc := cosine_floor (u := a.ν*a.T) (by rw [abs_of_pos (mul_pos hn ht)]; exact hf)
  have he : a.T*a.M/(1-a.T*a.M) ≤ 1/3 :=
    (div_le_iff₀ (by linarith : 0 < 1-a.T*a.M)).mpr (by linarith)
  have hq : a.M/2 < B := by
    linarith only [hB, hm, mul_le_mul_of_nonneg_left hc hm.le,
      mul_le_mul_of_nonneg_left he hm.le]
  have hs : a.H^2 = a.G*a.X := Real.sq_sqrt (mul_pos hg hx).le
  calc
    _ ≤ a.m*a.R/(2*a.X*a.D) := by
      have h := mul_le_mul a.hiX a.hiD hd.le (by linarith)
      field_simp
      nlinarith only [mul_le_mul_of_nonneg_left h a.hm.le]
    _ = (a.M/2)/(2*a.ν) := by
      unfold Run.M Run.ν Run.s
      field_simp
      rw [hs]
      ring
    _ < b := by rw [hb]; exact div_lt_div_of_pos_right hq (by positivity)

theorem dyadic_crossing {f : ℕ → ℝ} (hstep : ∀ j, f (j+1) = 2*f j)
    (h0 : f 0 ≤ 1) {J : ℕ} (hj : 1 ≤ f J) :
    ∃ j ≤ J, 1 ≤ f j ∧ f j ≤ 2 := by
  induction J with
  | zero => exact ⟨0, le_rfl, hj, by linarith⟩
  | succ j ih =>
    by_cases h : 1 ≤ f j
    · obtain ⟨k, hk, hw⟩ := ih h
      exact ⟨k, Nat.le_succ_of_le hk, hw⟩
    · exact ⟨j+1, le_rfl, hj, by linarith [hstep j]⟩

theorem finite_range : ∃ J : ℕ, 1/(2*a.m*a.s) ≤ a.offset J := by
  have hr := a.hR
  have hl := a.hL
  have ht : 0 < a.L/(2*a.R) := by positivity
  obtain ⟨J, hJ⟩ := pow_unbounded_of_one_lt ((1/(2*a.m*a.s))/(a.L/(2*a.R)))
    (by norm_num : (1 : ℝ) < 2)
  exact ⟨J, ((div_lt_iff₀ ht).mp hJ).le⟩

theorem phase_window {J : ℕ} (hj : 1/(2*a.m*a.s) ≤ a.offset J) :
    ∃ j ≤ J, 1 ≤ a.h*a.D*a.offset j ∧ a.h*a.D*a.offset j ≤ 2 := by
  obtain ⟨_, hd, _, _, hs, _⟩ := positive_data a
  obtain ⟨hs', hh, _⟩ := companion a
  have hm := a.hm
  have hr := a.hR
  have hl := a.hL
  have hh' := hs.trans hs'
  apply dyadic_crossing (f := fun j => a.h*a.D*a.offset j)
  · intro j
    unfold Run.offset
    rw [pow_succ]
    ring
  · calc
      _ ≤ (1/a.L)*(2*a.R)*a.offset 0 := by
        have ho : 0 ≤ a.offset 0 := by unfold Run.offset; positivity
        exact mul_le_mul_of_nonneg_right (mul_le_mul hh a.hiD hd.le (by positivity)) ho
      _ = 1 := by unfold Run.offset; rw [pow_zero]; field_simp
  · calc
      1 = a.s*(2*a.m)*(1/(2*a.m*a.s)) := by field_simp
      _ ≤ _ := mul_le_mul (mul_le_mul hs'.le a.loD (by positivity) hh'.le)
        hj (by positivity) (mul_pos hh' hd).le

theorem sine_floor {u : ℝ} (hu : 1 ≤ u) (hv : u ≤ 2) : 9/10 < 2*Real.sin (u/2) := by
  have h := Real.sin_ge_sub_cube (x := u/2) (by linarith)
  have h1 : 0 ≤ (u/2-1/2)*(1-u/2) := mul_nonneg (by linarith) (by linarith)
  nlinarith [mul_nonneg h1 (show 0 ≤ u/2+3/2 by linarith)]

-- The scalar factorization of each exact averaged difference is an input.
theorem averaged_gap {J : ℕ} (hj : 1/(2*a.m*a.s) ≤ a.offset J)
    {b W : ℝ} (hb : a.m/(8*a.R) < b) (hw : 7/8 ≤ W) {A : ℕ → ℝ}
    (ha : ∀ j ≤ J, A j = b*W*|2*Real.sin (a.h*a.D*a.offset j/2)|) :
    ∃ j ≤ J, 3*a.m/(32*a.R) < A j := by
  obtain ⟨j, hk, hu, hv⟩ := phase_window a hj
  have hr := a.hR
  have hm := a.hm
  have hb' : 0 < b := lt_trans (by positivity) hb
  refine ⟨j, hk, ?_⟩
  rw [ha j hk]
  have ht := (sine_floor hu hv).le.trans (le_abs_self _)
  calc
    _ = 3/4*(a.m/(8*a.R)) := by ring
    _ < 3/4*b := mul_lt_mul_of_pos_left hb (by norm_num)
    _ ≤ b*(7/8)*(9/10) := by linarith
    _ ≤ _ := mul_le_mul (mul_le_mul_of_nonneg_left hw hb'.le) ht (by norm_num)
      (mul_nonneg hb'.le (by linarith))

-- One ordered alternative forces a detectable signal given the two analytic
-- estimates, the factorization, and a simultaneous observation error.
theorem rejection {J : ℕ} (hj : 1/(2*a.m*a.s) ≤ a.offset J)
    {B W U ε : ℝ}
    (hB : a.M*Real.cos (a.ν*a.T) - a.M*(a.T*a.M/(1-a.T*a.M)) ≤ B)
    (hw : 7/8 ≤ W) {A : ℕ → ℝ}
    (ha : ∀ j ≤ J, A j = B/(2*a.ν)*W*|2*Real.sin (a.h*a.D*a.offset j/2)|)
    (hobs : ∀ j ≤ J, A j ≤ U + 2*ε) : 3*a.m/(32*a.R) < U + 2*ε := by
  obtain ⟨j, hk, hg⟩ := averaged_gap a hj (amplitude a hB rfl) hw ha
  exact hg.trans_le (hobs j hk)

end
end Readout213

#print axioms Readout213.positive_data
#print axioms Readout213.pulse_bounds
#print axioms Readout213.companion
#print axioms Readout213.cosine_floor
#print axioms Readout213.amplitude
#print axioms Readout213.dyadic_crossing
#print axioms Readout213.finite_range
#print axioms Readout213.phase_window
#print axioms Readout213.sine_floor
#print axioms Readout213.averaged_gap
#print axioms Readout213.rejection
