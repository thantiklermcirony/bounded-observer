import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R351. Scalar response of a two-bond probe. The amplitudes below are
    inputs to the contrast theorems. Identifying a device with these four
    formulas requires its mode decomposition. -/

namespace Load351
noncomputable section
open Real

def S (c₀ c₃ : ℝ) := 1 - (4*c₀+2*c₃)/3
def T (c₁ : ℝ) := 1 - 2*c₁
def M (c₀ c₂ : ℝ) := 1 - c₀ - c₂
def E (c₀ c₁ c₃ : ℝ) := 1 - 4*c₀/3 - c₃/6 - c₁/2

def separated (c₀ c₁ c₂ c₃ : ℝ) : Prop :=
  1/4 ≤ S c₀ c₃ ^ 2 - M c₀ c₂ ^ 2 ∧
  1/4 ≤ S c₀ c₃ ^ 2 - E c₀ c₁ c₃ ^ 2 ∧
  1/4 ≤ E c₀ c₁ c₃ ^ 2 - T c₁ ^ 2 ∧
  1/4 ≤ M c₀ c₂ ^ 2 - T c₁ ^ 2

theorem separate {c₀ c₁ c₂ c₃ : ℝ} (h₀ : c₀ = 0)
    (h₁ : |c₁ - 3/8| ≤ 1/128) (h₂ : |c₂ - 3/8| ≤ 1/128) (h₃ : |c₃| ≤ 1/128) :
    separated c₀ c₁ c₂ c₃ := by
  rw [abs_le] at h₁ h₂ h₃
  have s : (99/100 : ℝ)^2 ≤ S c₀ c₃ ^ 2 := by
    exact pow_le_pow_left₀ (by norm_num) (by unfold S; linarith) 2
  have m : (61/100 : ℝ)^2 ≤ M c₀ c₂ ^ 2 := by
    exact pow_le_pow_left₀ (by norm_num) (by unfold M; linarith) 2
  have e : (80/100 : ℝ)^2 ≤ E c₀ c₁ c₃ ^ 2 := by
    exact pow_le_pow_left₀ (by norm_num) (by unfold E; linarith) 2
  have m' : M c₀ c₂ ^ 2 ≤ (64/100 : ℝ)^2 := by
    exact pow_le_pow_left₀ (by unfold M; linarith) (by unfold M; linarith) 2
  have e' : E c₀ c₁ c₃ ^ 2 ≤ (82/100 : ℝ)^2 := by
    exact pow_le_pow_left₀ (by unfold E; linarith) (by unfold E; linarith) 2
  have t : T c₁ ^ 2 ≤ (27/100 : ℝ)^2 := by
    exact pow_le_pow_left₀ (by unfold T; linarith) (by unfold T; linarith) 2
  unfold separated
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem square_gap {x y d : ℝ} (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (hd : d ≤ 1) (gap : |x-y| ≤ d) : |x^2-y^2| ≤ 2*d-d^2 := by
  have aux (a b : ℝ) (ha : a ≤ 1) (h : b ≤ a) (g : a-b ≤ d) :
      a^2 - b^2 ≤ 2*d-d^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr ha),
      mul_nonneg (sub_nonneg.mpr g) (by linarith : 0 ≤ 2-d-(a-b))]
  rw [abs_le] at gap
  rw [abs_le]
  rcases le_total x y with h|h
  · have q := aux y x hy.2 h (by linarith)
    have p := pow_le_pow_left₀ hx.1 h 2
    constructor <;> linarith
  · have q := aux x y hx.2 h gap.2
    have p := pow_le_pow_left₀ hy.1 h 2
    constructor <;> linarith

theorem contrast {c₀ c₁ c₃ d : ℝ}
    (h₀ : 0 ≤ c₀ ∧ c₀ ≤ 1/2) (h₁ : 0 ≤ c₁ ∧ c₁ ≤ 2*d)
    (h₃ : 0 ≤ c₃ ∧ c₃ ≤ 2*d) (hd : d ≤ 1/4) :
    |S c₀ c₃ ^ 2 - E c₀ c₁ c₃ ^ 2| ≤ 2*d-d^2 := by
  apply square_gap
  · unfold S; constructor <;> linarith
  · unfold E; constructor <;> linarith
  · linarith
  · unfold S E; rw [abs_le]; constructor <;> linarith

theorem ceiling {c₀ c₁ c₃ : ℝ}
    (h₀ : 0 ≤ c₀ ∧ c₀ ≤ 1/2) (h₁ : 0 ≤ c₁ ∧ c₁ ≤ 1/2)
    (h₃ : 0 ≤ c₃ ∧ c₃ ≤ 1/2) :
    |S c₀ c₃ ^ 2 - E c₀ c₁ c₃ ^ 2| ≤ 7/16 := by
  have p := contrast (d := 1/4) h₀ ⟨h₁.1,by linarith⟩ ⟨h₃.1,by linarith⟩ le_rfl
  linarith


def C (t k ε : ℝ) := (1 - cos (t * √(4+k*ε))) / (4+k*ε)

theorem response_bounds (t : ℝ) {k ε d : ℝ} (hd : 0 ≤ d) (hk : d ≤ k*ε) :
    0 ≤ C t k ε ∧ C t k ε ≤ 2*(1/(4+d)) := by
  unfold C
  have a : 0 < 4+d := by linarith
  have b : 0 < 4+k*ε := by linarith
  constructor
  · exact div_nonneg (sub_nonneg.mpr (cos_le_one _)) b.le
  · rw [← mul_div_assoc, mul_one]
    exact div_le_div₀ (by norm_num) (by linarith [neg_one_le_cos (t * √(4+k*ε))])
      a (by linarith)

theorem continuum (t : ℝ) {δ : ℝ} (pos : 0 < δ) :
    |S (C t 0 δ) (C t 3 δ) ^ 2 - E (C t 0 δ) (C t 1 δ) (C t 3 δ) ^ 2|
      ≤ 2*(1/(4+δ)) - (1/(4+δ))^2 ∧
    2*(1/(4+δ)) - (1/(4+δ))^2 < 7/16 := by
  have z : 0 ≤ C t 0 δ ∧ C t 0 δ ≤ 1/2 := by
    have r := response_bounds t (k:=0) (ε:=δ) (d:=0) le_rfl (by simp)
    exact ⟨r.1,by linarith [r.2]⟩
  have g : 1/(4+δ) < 1/4 := one_div_lt_one_div_of_lt (by norm_num) (by linarith)
  constructor
  · exact contrast z (response_bounds t pos.le (by linarith : δ ≤ 1*δ))
      (response_bounds t pos.le (by linarith : δ ≤ 3*δ)) g.le
  · nlinarith [sq_nonneg (1/(4+δ)-1/4)]

theorem frequency {k ε : ℝ} (hk : 0 ≤ k) (he : 0 ≤ ε) :
    |√(4+k*ε) - (2+k*ε/4)| ≤ (k*ε)^2/64 := by
  have h := mul_nonneg hk he
  have a : 2 ≤ √(4+k*ε) := by
    apply Real.le_sqrt (by norm_num) (by linarith) |>.mpr
    linarith
  have b : √(4+k*ε) ≤ 2+k*ε/4 := by
    apply Real.sqrt_le_iff.mpr
    exact ⟨by linarith, by nlinarith [sq_nonneg (k*ε)]⟩
  rw [abs_of_nonpos (sub_nonpos.mpr b)]
  nlinarith [sq_sqrt (by linarith : 0 ≤ 4+k*ε),
    mul_nonneg (sub_nonneg.mpr b) (by linarith : 0 ≤ 2+k*ε/4+√(4+k*ε)-4)]

theorem denominator (x : ℝ) {z : ℝ} (hz : 0 ≤ z) :
    |(1-cos x)/(4+z) - (1-cos x)/4| ≤ z/8 := by
  have d : 0 < 4+z := by linarith
  have f : (1-cos x)/(4+z) - (1-cos x)/4 = -(z*(1-cos x)/(4*(4+z))) := by
    field_simp
    ring
  rw [f,abs_neg,abs_of_nonneg (div_nonneg (mul_nonneg hz (sub_nonneg.mpr (cos_le_one _)))
    (by positivity)),div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg hz (by linarith [neg_one_le_cos x] : 0 ≤ 1+cos x),sq_nonneg z]

theorem approximation (t : ℝ) {k ε : ℝ} (hk : 0 ≤ k) (he : 0 ≤ ε) :
    |C t k ε - (1-cos (2*t+t*k*ε/4))/4| ≤ k*ε/8 + |t| * (k*ε)^2/256 := by
  unfold C
  apply le_trans (abs_sub_le _ ((1-cos (t*√(4+k*ε)))/4) _)
  apply add_le_add (denominator _ (mul_nonneg hk he))
  rw [← sub_div,sub_sub_sub_cancel_left,abs_div,abs_of_pos (by norm_num : (0:ℝ) < 4),
    abs_sub_comm]
  have taylor := mul_le_mul_of_nonneg_left (frequency hk he) (abs_nonneg t)
  have angle := abs_cos_sub_cos_le (t * √(4+k*ε)) (2*t+t*k*ε/4)
  rw [show t*√(4+k*ε) - (2*t+t*k*ε/4) = t*(√(4+k*ε) - (2+k*ε/4)) by ring,
    abs_mul] at angle
  linarith


def small (n : ℕ) : ℝ := 8/(3*n)
def sample (n : ℕ) (k : ℝ) := C (π*n) k (small n)

theorem sampled {n : ℕ} (hn : 229 ≤ n) {k : ℝ} (hk : 0 ≤ k) (h : k ≤ 3) :
    |sample n k - (1-cos (2*π*k/3))/4| ≤ 1/128 := by
  have n' : (229 : ℝ) ≤ n := by exact_mod_cast hn
  have hp : (0 : ℝ) < n := by linarith
  have ds : 0 ≤ small n := by unfold small; positivity
  have cap : k * small n ≤ 8/n := by
    apply (mul_le_mul_of_nonneg_right h ds).trans
    unfold small
    apply le_of_eq
    field_simp
  have sq := pow_le_pow_left₀ (mul_nonneg hk ds) cap 2
  have phase : 2*(π*n)+π*n*k*small n/4 = 2*π*k/3 + n*(2*π) := by
    unfold small
    field_simp
    ring
  have p := approximation (π*n) hk ds
  rw [phase,cos_add_nat_mul_two_pi,abs_of_pos (by positivity : 0 < π*(n:ℝ))] at p
  apply p.trans
  calc
    _ ≤ (8/n)/8 + π*n*(8/n)^2/256 := by
      gcongr
    _ = (1+π/4)/n := by field_simp; ring
    _ ≤ 1/128 := by rw [div_le_iff₀ hp]; linarith [pi_lt_d2]

theorem sample_zero (n : ℕ) : sample n 0 = 0 := by
  simp only [sample,C,zero_mul,add_zero]
  rw [show √(4:ℝ) = 2 by rw [show (4:ℝ) = 2^2 by norm_num,sqrt_sq (by norm_num : (0:ℝ) ≤ 2)],show π*n*2 = n*(2*π) by ring,cos_nat_mul_two_pi]
  norm_num

theorem schedule {n : ℕ} (hn : 229 ≤ n) :
    separated (sample n 0) (sample n 1) (sample n 2) (sample n 3) := by
  have a := sampled hn (k:=1) (by norm_num) (by norm_num)
  have b := sampled hn (k:=2) (by norm_num) (by norm_num)
  have c := sampled hn (k:=3) (by norm_num) (by norm_num)
  rw [show 2*π*1/3 = π-π/3 by ring,cos_pi_sub,cos_pi_div_three] at a
  rw [show 2*π*2/3 = π/3+π by ring,cos_add_pi,cos_pi_div_three] at b
  rw [show 2*π*3/3 = 2*π by ring,cos_two_pi] at c
  norm_num at a b c
  exact separate (sample_zero n) a b c


/-- A converse. Before a time of order 1/δ the star/endpoint contrast cannot
    exceed a fixed threshold. The bound holds at every real time. -/
theorem delay (t : ℝ) {δ : ℝ} (pos : 0 < δ)
    (large : 1/4 ≤ |S (C t 0 δ) (C t 3 δ) ^ 2 - E (C t 0 δ) (C t 1 δ) (C t 3 δ) ^ 2|) :
    2/δ - 2 ≤ |t| := by
  have lim (k : ℝ) (hk : 0 ≤ k) : 0 ≤ C t k δ ∧ C t k δ ≤ 1/2 := by
    have h := response_bounds t (d:=0) le_rfl (mul_nonneg hk pos.le)
    exact ⟨h.1,by linarith [h.2]⟩
  have z := lim 0 le_rfl
  have p := lim 1 (by norm_num)
  have q := lim 3 (by norm_num)
  have aux {u v : ℝ} (hu : 0 ≤ u ∧ u ≤ 1) (hv : 0 ≤ v ∧ v ≤ 1)
      (h : 1/4 ≤ |u^2-v^2|) : 1/4 ≤ |2*(u-v)| := by
    rw [show u^2-v^2=(u+v)*(u-v) by ring,abs_mul] at h
    rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 2)]
    exact h.trans (mul_le_mul_of_nonneg_right (abs_le.mpr ⟨by linarith,by linarith⟩)
      (abs_nonneg _))
  have enough := aux (by unfold S; constructor <;> linarith)
    (by unfold E; constructor <;> linarith) large
  rw [show 2*(S (C t 0 δ) (C t 3 δ) - E (C t 0 δ) (C t 1 δ) (C t 3 δ)) =
      C t 1 δ - C t 3 δ by unfold S E; ring] at enough
  let a := √(4+δ)
  let b := √(4+3*δ)
  have al : 2 ≤ a := by unfold a; apply (le_sqrt (by norm_num) (by linarith)).mpr; linarith
  have bl : 2 ≤ b := by unfold b; apply (le_sqrt (by norm_num) (by linarith)).mpr; linarith
  have ba : a ≤ b := sqrt_le_sqrt (by linarith)
  have gap : |a-b| ≤ δ/2 := by
    rw [abs_of_nonpos (sub_nonpos.mpr ba)]
    have aa : a^2 = 4+δ := sq_sqrt (by linarith)
    have bb : b^2 = 4+3*δ := sq_sqrt (by linarith)
    nlinarith [mul_nonneg (sub_nonneg.mpr ba) (by linarith : 0 ≤ a+b-4)]
  have phase := abs_cos_sub_cos_le (t*a) (t*b)
  rw [← mul_sub,abs_mul] at phase
  have angle : |(1-cos (t*a))/(4+δ) - (1-cos (t*b))/(4+δ)| ≤ |t| * δ/8 := by
    rw [← sub_div,sub_sub_sub_cancel_left,abs_div,abs_of_pos (by linarith : 0 < 4+δ),
      abs_sub_comm]
    calc
      _ ≤ (|t| * (δ/2))/4 := div_le_div₀ (by positivity)
        (phase.trans (mul_le_mul_of_nonneg_left gap (abs_nonneg _))) (by norm_num) (by linarith)
      _ = _ := by ring
  have weight : |(1-cos (t*b))/(4+δ) - (1-cos (t*b))/(4+3*δ)| ≤ δ/4 := by
    have x := cos_le_one (t*b)
    have y := neg_one_le_cos (t*b)
    have f : (1-cos (t*b))/(4+δ) - (1-cos (t*b))/(4+3*δ) =
        2*δ*(1-cos (t*b))/((4+δ)*(4+3*δ)) := by field_simp; ring
    rw [f,abs_of_nonneg (by have g : 0 ≤ 1-cos (t*b) := by linarith
                            positivity)]
    calc
      _ ≤ (2*δ*2)/16 := div_le_div₀ (by positivity)
        (mul_le_mul_of_nonneg_left (by linarith) (by positivity)) (by norm_num)
        (by nlinarith)
      _ = _ := by ring
  unfold C at enough
  rw [one_mul] at enough
  have total := enough.trans ((abs_sub_le _ _ _).trans (add_le_add angle weight))
  rw [sub_le_iff_le_add, div_le_iff₀ pos]
  nlinarith

end
end Load351
#print axioms Load351.separate
#print axioms Load351.square_gap
#print axioms Load351.contrast
#print axioms Load351.ceiling
#print axioms Load351.response_bounds
#print axioms Load351.continuum
#print axioms Load351.frequency
#print axioms Load351.denominator
#print axioms Load351.approximation
#print axioms Load351.sampled
#print axioms Load351.sample_zero
#print axioms Load351.schedule
#print axioms Load351.delay
