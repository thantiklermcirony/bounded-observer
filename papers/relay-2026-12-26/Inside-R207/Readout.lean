import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Readout
open Real Finset
open scoped ComplexConjugate
noncomputable section
variable {ι : Type*}

-- A balanced pair goes through the collision. Only a bounded real
-- function of the final invariant angle is measured.
def density (f g : ℝ) (u v t : ℂ) : ℝ :=
  ‖(f:ℂ)*u + (g:ℂ)*(t*v)‖^2 / 2

theorem expansion {u v t : ℂ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (ht : ‖t‖ = 1)
    (f g : ℝ) :
    density f g u v t = (f^2 + g^2)/2 + (f*g)*(t*conj u*v).re := by
  rw [density, ← Complex.normSq_eq_norm_sq, Complex.normSq_add,
    Complex.normSq_eq_norm_sq, Complex.normSq_eq_norm_sq]
  simp only [norm_mul, hu, hv, ht, Complex.norm_real, Real.norm_eq_abs, mul_one, sq_abs,
    Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.conj_re,
    Complex.conj_im]
  ring

def detector (z : ℝ) : ℝ := (1 + z) / 2

theorem bounded {z : ℝ} (h : |z| ≤ 1) : 0 ≤ detector z ∧ detector z ≤ 1 := by
  unfold detector
  obtain ⟨a,b⟩ := abs_le.mp h
  constructor <;> linarith

def prob (s : Finset ι) (w f g h : ι → ℝ) (u v t : ℂ) : ℝ :=
  ∑ i ∈ s, w i * detector (h i) * density (f i) (g i) u v t

def base (s : Finset ι) (w f g h : ι → ℝ) : ℝ :=
  ∑ i ∈ s, w i * detector (h i) * ((f i^2 + g i^2)/2)

def cross (s : Finset ι) (w f g h : ι → ℝ) : ℝ :=
  ∑ i ∈ s, w i * h i * f i * g i

theorem normalization {s : Finset ι} {w f g : ι → ℝ} {u v t : ℂ}
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (ht : ‖t‖ = 1)
    (ff : ∑ i ∈ s, w i * f i^2 = 1) (gg : ∑ i ∈ s, w i * g i^2 = 1)
    (orth : ∑ i ∈ s, w i * f i * g i = 0) :
    ∑ i ∈ s, w i * density (f i) (g i) u v t = 1 := by
  calc
    _ = ∑ i ∈ s, ((w i * f i^2) * (1/2) + (w i * g i^2) * (1/2)
                    + w i * f i * g i * (t*conj u*v).re) := by
      refine sum_congr rfl fun i _ => ?_
      rw [expansion hu hv ht]
      ring
    _ = 1 := by rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, ← sum_mul,
      ff,gg,orth]; ring

theorem fringe {s : Finset ι} {w f g : ι → ℝ} {u v t : ℂ}
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (ht : ‖t‖ = 1)
    (orth : ∑ i ∈ s, w i * f i * g i = 0) (h : ι → ℝ) :
    prob s w f g h u v t = base s w f g h + cross s w f g h / 2 * (t*conj u*v).re := by
  calc
    _ = ∑ i ∈ s, (w i * detector (h i) * ((f i^2 + g i^2)/2)
                + (w i * f i * g i + w i * h i * f i * g i) * ((t*conj u*v).re/2)) := by
      refine sum_congr rfl fun i _ => ?_
      rw [expansion hu hv ht, detector]
      ring
    _ = _ := by
      rw [sum_add_distrib, ← sum_mul, sum_add_distrib, orth, zero_add, base, cross]
      ring

def mask (f g : ι → ℝ) (i : ι) : ℝ := if f i * g i < 0 then -1 else 1
def vis (s : Finset ι) (w f g : ι → ℝ) : ℝ :=
  ∑ i ∈ s, w i * |f i * g i|

theorem mask_exact (s : Finset ι) (w f g : ι → ℝ) :
    cross s w f g (mask f g) = vis s w f g := by
  refine sum_congr rfl fun i _ => ?_
  unfold mask
  split
  next h => rw [abs_of_neg h]; ring
  next h => rw [abs_of_nonneg (le_of_not_gt h)]; ring

theorem vis_bound {s : Finset ι} {w h : ι → ℝ}
    (hw : ∀ i ∈ s, 0 ≤ w i) (hh : ∀ i ∈ s, |h i| ≤ 1) (f g : ι → ℝ) :
    |cross s w f g h| ≤ vis s w f g := by
  unfold cross vis
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro i hi
  rw [mul_assoc (w i * h i), abs_mul, abs_mul, abs_of_nonneg (hw i hi)]
  exact mul_le_mul_of_nonneg_right (mul_le_of_le_one_right (hw i hi) (hh i hi))
    (abs_nonneg _)

-- Opposite settings remove a common offset, which need not be 1/2.
def recover (p : ℂ → ℝ) (C : ℝ) : ℂ :=
  ⟨(p 1 - p (-1))/C, (p (-Complex.I) - p Complex.I)/C⟩

theorem invert {p : ℂ → ℝ} {b C : ℝ} {z : ℂ} (hc : C ≠ 0)
    (h : ∀ t : ℂ, ‖t‖ = 1 → p t = b + C/2 * (t*z).re) :
    recover p C = z := by
  apply Complex.ext
  · change (p 1 - p (-1))/C = z.re
    rw [h 1 (by simp), h (-1) (by simp)]
    simp only [neg_mul, one_mul, Complex.neg_re]
    field_simp
    ring
  · change (p (-Complex.I) - p Complex.I)/C = z.im
    rw [h (-Complex.I) (by simp), h Complex.I (by simp)]
    simp only [neg_mul, Complex.neg_re, Complex.mul_re, Complex.I_re, Complex.I_im]
    field_simp
    ring

theorem recover_exact {s : Finset ι} {w f g : ι → ℝ} {u v : ℂ}
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    (orth : ∑ i ∈ s, w i * f i * g i = 0) {h : ι → ℝ}
    (hc : cross s w f g h ≠ 0) :
    recover (prob s w f g h u v) (cross s w f g h) = conj u * v := by
  apply invert (b := base s w f g h) hc
  intro t ht
  rw [← mul_assoc t, fringe hu hv ht orth]

theorem diff_error {a b c d e C : ℝ} (hc : 0 < C)
    (ha : |a-c| ≤ e) (hb : |b-d| ≤ e) :
    |(a-b)/C - (c-d)/C| ≤ 2*e/C := by
  rw [← sub_div, abs_div, abs_of_pos hc]
  apply div_le_div_of_nonneg_right _ hc.le
  obtain ⟨u,v⟩ := abs_le.mp ha
  obtain ⟨x,y⟩ := abs_le.mp hb
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem components {z : ℂ} {r : ℝ} (hr : |z.re| ≤ r) (hi : |z.im| ≤ r) :
    ‖z‖ ≤ √2*r := by
  have p : 0 ≤ r := (abs_nonneg _).trans hr
  have x := pow_le_pow_left₀ (abs_nonneg _) hr 2
  have y := pow_le_pow_left₀ (abs_nonneg _) hi 2
  rw [sq_abs] at x y
  apply (sq_le_sq₀ (norm_nonneg _) (by positivity : 0 ≤ √2*r)).mp
  rw [mul_pow, Real.sq_sqrt (by norm_num : 0 ≤ (2:ℝ))]
  linarith [Complex.sq_norm_sub_sq_re z]

theorem stable {p q : ℂ → ℝ} {C e : ℝ} (hc : 0 < C)
    (a : |p 1-q 1| ≤ e) (b : |p (-1)-q (-1)| ≤ e)
    (c : |p Complex.I-q Complex.I| ≤ e)
    (d : |p (-Complex.I)-q (-Complex.I)| ≤ e) :
    ‖recover p C-recover q C‖ ≤ √2*(2*e/C) :=
  components (diff_error hc a b) (diff_error hc d c)

theorem reference {u v z : ℂ} {r h : ℝ} (hu : ‖u‖ = 1)
    (hz : ‖z - conj u*v‖ ≤ r) (hv : ‖v-1‖ ≤ h) : ‖conj z - u‖ ≤ r + h := by
  have split : conj z - u = conj (z - conj u*v) + u * conj (v-1) := by
    rw [map_sub,map_mul,starRingEnd_self_apply,map_sub,map_one]
    ring
  rw [split]
  apply (norm_add_le _ _).trans
  rw [norm_mul,hu,one_mul,Complex.norm_conj,Complex.norm_conj]
  exact add_le_add hz hv

theorem composition {u v z : ℂ} (hv : ‖v‖ = 1) :
    (conj u*v)*(conj v*z) = conj u*z := by
  rw [show (conj u*v)*(conj v*z) = conj u*(v*conj v)*z by ring,
    Complex.mul_conj,Complex.normSq_eq_norm_sq,hv]
  simp

-- The normalized Legendre recurrence has a raising coefficient > 1/2.
def rise (i : ℕ) : ℝ :=
  ((i:ℝ)+1) / √((2*(i:ℝ)+1)*(2*(i:ℝ)+3))

theorem rise_gt (i : ℕ) : 1/2 < rise i := by
  unfold rise
  rw [div_lt_div_iff₀ (by norm_num : (0:ℝ)<2) (by positivity), one_mul]
  apply (Real.sqrt_lt' (by positivity)).mpr
  nlinarith

-- M d i represents the integral of cos(d θ) times F_i F_j for fixed j.
-- Orthogonality is needed only through j.
theorem moment_band {M : ℕ → ℕ → ℝ} {b : ℕ → ℝ} {j : ℕ}
    (norm : M 0 j = 1) (orth : ∀ i, i < j → M 0 i = 0)
    (first : ∀ i, i < j → M 1 i = rise i * M 0 (i+1) + b i * M 0 (i-1))
    (step : ∀ n i, i < j → M (n+2) i =
      2*(rise i*M (n+1) (i+1) + b i*M (n+1) (i-1)) - M n i) :
    ∀ d i, (i+d < j → M d i = 0) ∧ (i+d = j → 1/2 < M d i) := by
  intro d
  induction d using Nat.twoStepInduction with
  | zero =>
    intro i
    constructor
    · exact orth i
    · intro h
      rw [show i = j by omega,norm]
      norm_num
  | one =>
    intro i
    constructor
    · intro h
      rw [first i (by omega), orth (i+1) h, orth (i-1) (by omega)]
      ring
    · intro h
      rw [first i (by omega), h, norm, orth (i-1) (by omega)]
      simpa using rise_gt i
  | more n prev curr =>
    intro i
    constructor
    · intro h
      rw [step n i (by omega), (curr (i+1)).1 (by omega),
        (curr (i-1)).1 (by omega), (prev i).1 (by omega)]
      ring
    · intro h
      rw [step n i (by omega), (curr (i-1)).1 (by omega), (prev i).1 (by omega)]
      have t := (curr (i+1)).2 (by omega)
      have p : (1:ℝ)/2 * (1/2) < rise i*M (n+1) (i+1) :=
        mul_lt_mul_of_pos_left t (by linarith [rise_gt i] : 0 < rise i) |>.trans' (by linarith [rise_gt i])
      linarith

def wave (θ : ι → ℝ) (d : ℕ) (k : ι) : ℝ :=
  cos ((d:ℝ) * θ k)

theorem wave_bounded (θ : ι → ℝ) (d : ℕ) (k : ι) : |wave θ d k| ≤ 1 :=
  Real.abs_cos_le_one _

theorem oscillation (θ : ι → ℝ) (d : ℕ) (k : ι) :
    wave θ (d+2) k = 2*cos (θ k)*wave θ (d+1) k - wave θ d k := by
  unfold wave
  push_cast
  have h := Real.cos_add (((d:ℝ)+1)*θ k) (θ k)
  have g := Real.cos_sub (((d:ℝ)+1)*θ k) (θ k)
  rw [show ((d:ℝ)+1)*θ k + θ k = (d+2)*θ k by ring] at h
  rw [show ((d:ℝ)+1)*θ k - θ k = (d:ℝ)*θ k by ring] at g
  linarith

theorem visibility {s : Finset ι} {θ w : ι → ℝ} {F : ℕ → ι → ℝ}
    {b : ℕ → ℝ} {i j d : ℕ} (degree : i+d = j)
    (hw : ∀ k ∈ s, 0 ≤ w k)
    (norm : ∑ k ∈ s, w k * F j k * F j k = 1)
    (orth : ∀ a, a < j → ∑ k ∈ s, w k * F a k * F j k = 0)
    (recurrence : ∀ a, a < j → ∀ k ∈ s,
      cos (θ k) * F a k = rise a * F (a+1) k + b a * F (a-1) k) :
    1/2 < cross s w (F i) (F j) (wave θ d) ∧ 1/2 < vis s w (F i) (F j) := by
  let M (m a : ℕ) := cross s w (F a) (F j) (wave θ m)
  have N : M 0 j = 1 := by simpa [M,cross,wave] using norm
  have O : ∀ a, a < j → M 0 a = 0 := by
    intro a ha
    simpa [M,cross,wave] using orth a ha
  have Q : ∀ a, a < j → M 1 a = rise a * M 0 (a+1) + b a * M 0 (a-1) := by
    intro a ha
    unfold M cross
    rw [mul_sum,mul_sum,← sum_add_distrib]
    refine sum_congr rfl fun k hk => ?_
    simp only [wave, Nat.cast_one, Nat.cast_zero, one_mul, zero_mul, cos_zero, mul_one]
    rw [mul_assoc (w k) (cos (θ k)), recurrence a ha k hk]
    ring
  have R : ∀ m a, a < j → M (m+2) a =
      2*(rise a*M (m+1) (a+1) + b a*M (m+1) (a-1)) - M m a := by
    intro m a ha
    unfold M cross
    rw [mul_sum,mul_sum,← sum_add_distrib,mul_sum,← sum_sub_distrib]
    refine sum_congr rfl fun k hk => ?_
    rw [oscillation]
    linear_combination 2 * w k * wave θ (m+1) k * F j k * (recurrence a ha k hk)
  have edge := ((moment_band N O Q R) d i).2 degree
  exact ⟨edge, edge.trans_le ((le_abs_self _).trans
    (vis_bound hw (fun k _ => wave_bounded θ d k) _ _))⟩

theorem vis_le {s : Finset ι} {w f g : ι → ℝ}
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (ff : ∑ i ∈ s, w i * f i^2 = 1) (gg : ∑ i ∈ s, w i * g i^2 = 1) :
    vis s w f g ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ s, (w i * f i^2 + w i * g i^2) * (1/2) := by
      apply sum_le_sum
      intro k hk
      have h : |f k*g k| ≤ (f k^2 + g k^2)/2 := by
        exact abs_le.mpr ⟨by nlinarith [sq_nonneg (f k+g k)],
          by nlinarith [sq_nonneg (f k-g k)]⟩
      exact (mul_le_mul_of_nonneg_left h (hw k hk)).trans_eq (by ring)
    _ = 1 := by rw [← sum_mul, sum_add_distrib, ff, gg]; ring

theorem resolution {s : Finset ι} {w f g θ φ : ι → ℝ} {δ : ℝ}
    (d : ℕ) (hw : ∀ i ∈ s, 0 ≤ w i) (pos : 0 ≤ δ)
    (ff : ∑ i ∈ s, w i * f i^2 = 1) (gg : ∑ i ∈ s, w i * g i^2 = 1)
    (angles : ∀ i ∈ s, |φ i-θ i| ≤ δ) :
    |cross s w f g (wave φ d)-cross s w f g (wave θ d)| ≤ d*δ := by
  unfold cross
  rw [← sum_sub_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  calc
    _ ≤ ∑ i ∈ s, (w i*|f i*g i|)*(d*δ) := by
      apply sum_le_sum
      intro i hi
      have a : |wave φ d i-wave θ d i| ≤ d*δ := by
        apply (Real.abs_cos_sub_cos_le _ _).trans
        rw [← mul_sub, abs_mul, abs_of_nonneg (Nat.cast_nonneg _)]
        exact mul_le_mul_of_nonneg_left (angles i hi) (Nat.cast_nonneg _)
      rw [show w i*wave φ d i*f i*g i-w i*wave θ d i*f i*g i =
        (w i*(f i*g i))*(wave φ d i-wave θ d i) by ring, abs_mul, abs_mul,
        abs_of_nonneg (hw i hi)]
      exact mul_le_mul_of_nonneg_left a (mul_nonneg (hw i hi) (abs_nonneg _))
    _ = vis s w f g * (d*δ) := (sum_mul _ _ _).symm
    _ ≤ _ := mul_le_of_le_one_left (by positivity) (vis_le hw ff gg)

-- A positive gain may be unknown. An exactly zero reading is excluded.
def unitize (s : ℂ) : ℂ := s / (‖s‖ : ℂ)

theorem unitize_norm {s : ℂ} (hs : s ≠ 0) : ‖unitize s‖ = 1 := by
  rw [unitize, norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (norm_nonneg _)]
  exact div_self (norm_ne_zero_iff.mpr hs)

theorem gain_free {s z : ℂ} {C e : ℝ} (hc : 0 < C) (hs : s ≠ 0)
    (hz : ‖z‖ = 1) (he : ‖s-(C:ℂ)*z‖ ≤ e) :
    ‖unitize s-z‖ ≤ 2*e/C := by
  have diff := abs_norm_sub_norm_le s ((C:ℂ)*z)
  rw [norm_mul, hz, mul_one, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hc] at diff
  have cancel : (‖s‖:ℂ)*unitize s = s := by
    unfold unitize
    exact mul_div_cancel₀ _ (by exact_mod_cast norm_ne_zero_iff.mpr hs)
  have rewrite : (C:ℂ)*(unitize s-z) =
      ((C:ℂ)-(‖s‖:ℂ))*unitize s + (s-(C:ℂ)*z) := by
    rw [sub_mul, cancel]; ring
  have a := norm_add_le (((C:ℂ)-(‖s‖:ℂ))*unitize s) (s-(C:ℂ)*z)
  rw [← rewrite,norm_mul,norm_mul,unitize_norm hs,mul_one,← Complex.ofReal_sub,
      Complex.norm_real,Complex.norm_real,Real.norm_eq_abs,Real.norm_eq_abs,abs_of_pos hc,
      abs_sub_comm C] at a
  apply (le_div_iff₀ hc).mpr
  rw [mul_comm]
  linarith

theorem chain_step {x y u v : ℂ} {r t : ℝ} (hx : ‖x‖ = 1) (hv : ‖v‖ = 1)
    (left : ‖x-u‖ ≤ r) (right : ‖y-v‖ ≤ t) : ‖x*y-u*v‖ ≤ r+t := by
  rw [show x*y-u*v = (x-u)*v+x*(y-v) by ring]
  apply (norm_add_le _ _).trans
  rw [norm_mul,norm_mul,hx,hv,mul_one,one_mul]
  exact add_le_add left right

-- No one fixed bounded readout can retain a uniform direct gain
-- from one fixed input mode to infinitely many orthonormal references.
theorem bessel {α : Type*} [DecidableEq α] {s : Finset ι} {J : Finset α}
    {w f h : ι → ℝ} {G : α → ι → ℝ} (hw : ∀ i ∈ s, 0 ≤ w i)
    (ff : ∑ i ∈ s, w i * f i^2 = 1) (hh : ∀ i ∈ s, |h i| ≤ 1)
    (orth : ∀ j ∈ J, ∀ k ∈ J,
      ∑ i ∈ s, w i * G j i * G k i = if j = k then 1 else 0) :
    ∑ j ∈ J, (cross s w f (G j) h)^2 ≤ 1 := by
  let c := fun j => cross s w f (G j) h
  let Y := fun i => ∑ j ∈ J, c j * G j i
  have lin (X : ι → ℝ) : ∑ i ∈ s, w i * X i * Y i =
      ∑ j ∈ J, c j * ∑ i ∈ s, w i * X i * G j i := by
    unfold Y
    simp_rw [mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
  have proj (k : α) (hk : k ∈ J) : ∑ i ∈ s, w i * Y i * G k i = c k := by
    simp_rw [mul_right_comm (w _) (Y _) (G _ _)]
    rw [lin]
    refine (sum_eq_single_of_mem k hk ?_).trans ?_
    · intro j hj hjk
      rw [orth k hk j hj,ite_eq_right (Ne.symm hjk),mul_zero]
    · rw [orth k hk k hk,ite_eq_left rfl,mul_one]
  have yy : ∑ i ∈ s, w i * Y i * Y i = ∑ j ∈ J, c j^2 := by
    rw [lin]
    exact sum_congr rfl fun j hj => by rw [proj j hj,pow_two]
  have xy : ∑ i ∈ s, w i * (h i*f i) * Y i = ∑ j ∈ J, c j^2 := by
    rw [lin]
    refine sum_congr rfl fun j _ => ?_
    rw [pow_two]
    exact congrArg (c j * ·) (sum_congr rfl fun i _ => by ring)
  have nonneg : 0 ≤ ∑ i ∈ s, w i * (h i*f i-Y i)^2 :=
    sum_nonneg fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  have t : ∑ i ∈ s, w i * (h i*f i-Y i)^2 ≤
      ∑ i ∈ s, (w i * f i^2 - 2*(w i * (h i*f i)*Y i) + w i*Y i*Y i) := by
    apply sum_le_sum
    intro i hi
    have q := pow_le_pow_left₀ (abs_nonneg _) (hh i hi) 2
    rw [sq_abs,one_pow] at q
    have u := mul_le_of_le_one_right
      (mul_nonneg (hw i hi) (sq_nonneg (f i))) q
    linarith
  rw [sum_add_distrib,sum_sub_distrib,← mul_sum,ff,xy,yy] at t
  change ∑ j ∈ J, c j^2 ≤ 1
  linarith

-- A single comparison, with an unknown positive detector slope and
-- unknown constant offset. The raw complex difference is normalized.
theorem direct {p q : ℂ → ℝ} {z : ℂ} {C b e : ℝ} (hz : ‖z‖ = 1)
    (hc : 0 < C)
    (shape : ∀ t : ℂ, ‖t‖ = 1 → q t = b + C/2 * (t*z).re)
    (a : |p 1-q 1| ≤ e) (b' : |p (-1)-q (-1)| ≤ e)
    (c : |p Complex.I-q Complex.I| ≤ e)
    (d : |p (-Complex.I)-q (-Complex.I)| ≤ e)
    (small : √2*(2*e) < C) :
    recover p 1 ≠ 0 ∧ ‖unitize (recover p 1)-z‖ ≤ 2*(√2*(2*e))/C := by
  have raw : recover q 1 = (C:ℂ)*z := by
    apply invert (b := b) (by norm_num : (1:ℝ) ≠ 0)
    intro t ht
    rw [shape t ht, show t*((C:ℂ)*z) = (C:ℂ)*(t*z) by ring, Complex.re_ofReal_mul]
    ring
  have diff := stable (by norm_num : (0:ℝ)<1) a b' c d
  rw [raw,div_one] at diff
  have ne : recover p 1 ≠ 0 := by
    intro he
    rw [he,zero_sub,norm_neg,norm_mul,hz,mul_one,Complex.norm_real,Real.norm_eq_abs,
      abs_of_pos hc] at diff
    exact (not_le_of_gt small) diff
  exact ⟨ne, gain_free hc ne hz diff⟩

theorem count {α : Type*} {J : Finset α} {c : α → ℝ} {r : ℝ}
    (hr : 0 ≤ r) (low : ∀ j ∈ J, r ≤ |c j|) (sum : ∑ j ∈ J, c j^2 ≤ 1) :
    (J.card:ℝ)*r^2 ≤ 1 := by
  calc
    (J.card:ℝ)*r^2 = ∑ _ ∈ J, r^2 := by simp
    _ ≤ _ := (sum_le_sum (s := J) (f := fun _ => r^2) (g := fun j => c j^2)
       (fun j hj => by simpa using pow_le_pow_left₀ hr (low j hj) 2)).trans sum

-- One theorem from a finite angular rule, misalignment and error
-- budgets to the phase of the low mode relative to an anchor.
theorem anchored {s : Finset ι} {θ φ w : ι → ℝ} {F : ℕ → ι → ℝ}
    {b : ℕ → ℝ} {i j d : ℕ} (degree : i+d = j) (positive : 0 < d)
    (hw : ∀ k ∈ s, 0 ≤ w k)
    (norm : ∀ a, a ≤ j → ∑ k ∈ s, w k * F a k^2 = 1)
    (orth : ∀ a, a < j → ∑ k ∈ s, w k * F a k * F j k = 0)
    (recurrence : ∀ a, a < j → ∀ k ∈ s,
      cos (θ k) * F a k = rise a * F (a+1) k + b a * F (a-1) k)
    {u v : ℂ} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1)
    {δ e h : ℝ} (pos : 0 ≤ δ) (epos : 0 ≤ e)
    (angles : ∀ k ∈ s, |φ k-θ k| ≤ δ)
    (anchor : ‖v-1‖ ≤ h) (small : √2*(2*e) < 1/2-d*δ)
    {p : ℂ → ℝ}
    (obs : ∀ t ∈ ({1,-1,Complex.I,-Complex.I} : Finset ℂ),
      |p t - prob s w (F i) (F j) (wave φ d) u v t| ≤ e) :
    recover p 1 ≠ 0 ∧
    ‖conj (unitize (recover p 1))-u‖ ≤ 2*(√2*(2*e))/(1/2-d*δ)+h := by
  have jj : ∑ k ∈ s, w k * F j k * F j k = 1 := by
    simp_rw [mul_assoc (w _) (F _ _) (F _ _), ← pow_two]
    exact norm j le_rfl
  have z := (visibility degree hw jj orth recurrence).1
  have diff := resolution d hw pos (norm i (by omega)) (norm j le_rfl) angles
  let C := cross s w (F i) (F j) (wave φ d)
  have low : 1/2-d*δ < C := by
    unfold C
    linarith [(abs_le.mp diff).1]
  have pc : 0 < 1/2-d*δ := (by positivity : 0 ≤ √2*(2*e)).trans_lt small
  have one : ‖conj u*v‖ = 1 := by rw [norm_mul,Complex.norm_conj,hu,hv,one_mul]
  have shape := fun (t : ℂ) (ht : ‖t‖ = 1) =>
    fringe hu hv ht (orth i (by omega)) (wave φ d)
  simp_rw [mul_assoc _ (conj u) v] at shape
  have res := direct one (pc.trans low) shape (obs 1 (by simp)) (obs (-1) (by simp))
    (obs Complex.I (by simp)) (obs (-Complex.I) (by simp)) (small.trans low)
  exact ⟨res.1,reference hu (res.2.trans
    (div_le_div_of_nonneg_left (by positivity) pc low.le)) anchor⟩

theorem chain {u z : ℕ → ℂ} {e : ℕ → ℝ}
    (hu : ∀ i, ‖u i‖ = 1) (hz : ∀ i, ‖z i‖ = 1)
    (obs : ∀ i, ‖z i-conj (u i)*u (i+1)‖ ≤ e i) (n : ℕ) :
    ‖(∏ i ∈ range n, z i) - conj (u 0)*u n‖ ≤ ∑ i ∈ range n, e i := by
  induction n with
  | zero =>
    rw [prod_range_zero, sum_range_zero, mul_comm (conj _) _, Complex.mul_conj,
      Complex.normSq_eq_norm_sq, hu]
    simp
  | succ n ih =>
    have prev : ‖∏ i ∈ range n, z i‖ = 1 := by
      rw [norm_prod]
      exact prod_eq_one fun i _ => hz i
    have next : ‖conj (u n)*u (n+1)‖ = 1 := by
      rw [norm_mul,Complex.norm_conj,hu,hu,one_mul]
    rw [prod_range_succ,sum_range_succ,← composition (hu n) (u := u 0) (z := u (n+1))]
    exact chain_step prev next ih (obs n)

end
end Readout

#print axioms Readout.expansion
#print axioms Readout.bounded
#print axioms Readout.normalization
#print axioms Readout.fringe
#print axioms Readout.mask_exact
#print axioms Readout.vis_bound
#print axioms Readout.invert
#print axioms Readout.recover_exact
#print axioms Readout.diff_error
#print axioms Readout.components
#print axioms Readout.stable
#print axioms Readout.reference
#print axioms Readout.composition
#print axioms Readout.rise_gt
#print axioms Readout.moment_band
#print axioms Readout.wave_bounded
#print axioms Readout.oscillation
#print axioms Readout.visibility
#print axioms Readout.vis_le
#print axioms Readout.resolution
#print axioms Readout.unitize_norm
#print axioms Readout.gain_free
#print axioms Readout.chain_step
#print axioms Readout.bessel
#print axioms Readout.direct
#print axioms Readout.count
#print axioms Readout.anchored
#print axioms Readout.chain
