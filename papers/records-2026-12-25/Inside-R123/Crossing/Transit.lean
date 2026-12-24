import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- R123. Reflection on the complete material interval, separation of
   square-root phases, and bounds used by the readout. All amplitudes and
   endpoints are real. For interpretation as a phase, a response must be
   integrable. The symmetry of the totalized integral itself needs no such
   assumption. The square-root response is continuous. -/
namespace Transit
open Real Set MeasureTheory
noncomputable section

def q (a : ℝ) : ℝ := (a-1)^3*(2-a)^3*(2*a-3)

def endpoint (F : ℝ → ℝ) (k : ℝ) : ℝ :=
  ∫ a in (1:ℝ)..2, F (1+k*q a)

def phase (P P₀ k : ℝ) : ℝ :=
  endpoint (fun M => √(P + P₀*M)) k

theorem mirror (a : ℝ) : q (3-a) = -q a := by unfold q; ring

theorem endpoints : q 1 = 0 ∧ q 2 = 0 ∧ q (3/2) = 0 := by norm_num [q]

theorem amplitude (a : ℝ) (ha : a ∈ Icc (1:ℝ) 2) : |q a| ≤ 1/64 := by
  have h₁ : 0 ≤ (a-1)*(2-a) := mul_nonneg (by linarith [ha.1]) (by linarith [ha.2])
  have h₂ : (a-1)*(2-a) ≤ 1/4 := by nlinarith [sq_nonneg (a-3/2)]
  have h₃ : |2*a-3| ≤ 1 := abs_le.mpr ⟨by linarith [ha.1],by linarith [ha.2]⟩
  rw [q, ← mul_pow, abs_mul, abs_pow, abs_of_nonneg h₁]
  exact (mul_le_mul (pow_le_pow_left₀ h₁ h₂ 3) h₃ (abs_nonneg _) (by norm_num)).trans
    (by norm_num)

theorem reflection (F : ℝ → ℝ) (k : ℝ) :
    (∫ a in (1:ℝ)..2, F (1+k*q a)) = ∫ a in (1:ℝ)..2, F (1-k*q a) := by
  have h := intervalIntegral.integral_comp_sub_left (a:=(1:ℝ)) (b:=2)
    (fun a => F (1+k*q a)) 3
  rw [show (3:ℝ)-2=1 by norm_num, show (3:ℝ)-1=2 by norm_num] at h
  simp only [mirror, mul_neg] at h
  simpa only [sub_eq_add_neg] using h.symm

theorem even_response (F : ℝ → ℝ) (k : ℝ) : endpoint F (-k) = endpoint F k := by
  simpa only [endpoint, neg_mul, sub_eq_add_neg] using (reflection F k).symm

theorem parity (F : ℝ → ℝ) (j c s : ℝ) :
    endpoint F (4*(-j)+s*(-c)) = endpoint F (4*j+s*c) := by
  rw [show 4*(-j)+s*(-c) = -(4*j+s*c) by ring, even_response]

theorem root_reflection (P P₀ k : ℝ) :
    (∫ a in (1:ℝ)..2, √(P + P₀*(1+k*q a))) =
      ∫ a in (1:ℝ)..2, √(P + P₀*(1-k*q a)) :=
  reflection (fun M => √(P + P₀*M)) k

theorem root_parity (P P₀ j c s : ℝ) :
    phase P P₀ (4*(-j)+s*(-c)) = phase P P₀ (4*j+s*c) :=
  parity (fun M => √(P + P₀*M)) j c s

theorem reversed_contrast (F : ℝ → ℝ) (j c s : ℝ) :
    endpoint F (4*(-j)+s*c) - endpoint F (4*(-j)-s*c) =
    -(endpoint F (4*j+s*c) - endpoint F (4*j-s*c)) := by
  rw [show 4*(-j)+s*c = -(4*j-s*c) by ring,
      show 4*(-j)-s*c = -(4*j+s*c) by ring, even_response, even_response]
  ring

theorem window (a b : ℝ) : 8*a*b ≤ (2*a+b)^2 := by nlinarith [sq_nonneg (2*a-b)]

theorem optimal_ratio (a b : ℝ) : 8*a*b = (2*a+b)^2 ↔ b = 2*a := by
  constructor
  · intro h
    have z : (2*a-b)^2 = 0 := by linarith
    linarith [sq_eq_zero_iff.mp z]
  · rintro rfl; ring

theorem gap_limit (a b d L : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (fit : 2*a+d+b ≤ L) : √(2*a*b) ≤ (L-d)/2 :=
  Real.sqrt_le_iff.mpr ⟨by linarith, by
    have z := pow_le_pow_left₀ (show 0 ≤ 2*a+b by linarith)
      (show 2*a+b ≤ L-d by linarith) 2
    linarith [window a b]⟩

theorem spin_error (D : ℝ) : (1-sin D)/2 ≤ (D-π/2)^2/4 := by
  have h := Real.one_sub_sq_div_two_le_cos (x:=π/2-D)
  rw [Real.cos_pi_div_two_sub] at h
  linarith

theorem two_spin_errors (D E δ : ℝ) (hd : |D-π/2| ≤ δ) (he : |E-π/2| ≤ δ) :
    (1-sin D)/2+(1-sin E)/2 ≤ δ^2/2 := by
  have u := pow_le_pow_left₀ (abs_nonneg _) hd 2
  have v := pow_le_pow_left₀ (abs_nonneg _) he 2
  rw [sq_abs] at u v
  linarith [spin_error D,spin_error E]

/- Pair opposite points before comparing two branch amplitudes. The
   resulting real phase is strictly ordered by the squared modulation,
   under the stated sufficient bound keeping every radicand nonnegative. -/
def pair (R t : ℝ) : ℝ := √(R+t) + √(R-t)

theorem pair_sq (R t : ℝ) (ht : |t| ≤ R) :
    (pair R t)^2 = 2*R + 2*√(R^2-t^2) := by
  have u : 0 ≤ R+t := by linarith [(abs_le.mp ht).1]
  have v : 0 ≤ R-t := by linarith [(abs_le.mp ht).2]
  rw [pair, add_sq, Real.sq_sqrt u, Real.sq_sqrt v, sq_sub_sq, Real.sqrt_mul u]
  ring

theorem pair_strict (R x y : ℝ) (h : x^2 < y^2) (hy : |y| ≤ R) :
    pair R y < pair R x := by
  have hx := (sq_lt_sq.mp h).le.trans hy
  have t := Real.sqrt_lt_sqrt
    (show 0 ≤ R^2-y^2 by
      have z := pow_le_pow_left₀ (abs_nonneg _) hy 2
      rw [sq_abs] at z
      linarith)
    (show R^2-y^2 < R^2-x^2 by linarith)
  have s : (pair R y)^2 < (pair R x)^2 := by
    rw [pair_sq _ _ hy, pair_sq _ _ hx]
    linarith
  exact lt_of_abs_lt (by
    have g : 0 ≤ pair R x := add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
    simpa only [abs_of_nonneg g] using sq_lt_sq.mp s)

theorem integrated_pair (P P₀ k : ℝ) :
    (∫ a in (1:ℝ)..2, pair (P+P₀) (P₀*k*q a)) = 2*phase P P₀ k := by
  have eq : (fun a => pair (P+P₀) (P₀*k*q a)) =
      fun a => √(P+P₀*(1+k*q a)) + √(P+P₀*(1-k*q a)) := by
    funext a
    rw [pair, show P+P₀+P₀*k*q a = P+P₀*(1+k*q a) by ring,
      show P+P₀-P₀*k*q a = P+P₀*(1-k*q a) by ring]
  have u : Continuous (fun a => √(P+P₀*(1+k*q a))) := by unfold q; fun_prop
  have v : Continuous (fun a => √(P+P₀*(1-k*q a))) := by unfold q; fun_prop
  change (∫ a in (1:ℝ)..2, (fun x => pair (P+P₀) (P₀*k*q x)) a) = _
  rw [eq, intervalIntegral.integral_add (u.intervalIntegrable _ _) (v.intervalIntegrable _ _),
      ← root_reflection, two_mul]
  rfl

theorem strict_phase (P P₀ k l : ℝ) (hp : 0 ≤ P) (h₀ : 0 < P₀)
    (hk : k^2 < l^2) (hl : |l| ≤ 64) : phase P P₀ l < phase P P₀ k := by
  have hlt (a : ℝ) (ha : a ∈ Icc (1:ℝ) 2) (hh : q a ≠ 0) :
      pair (P+P₀) (P₀*l*q a) < pair (P+P₀) (P₀*k*q a) := by
    apply pair_strict
    · simp only [mul_pow]
      exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left hk (sq_pos_of_pos h₀))
        (sq_pos_of_ne_zero hh)
    · rw [mul_assoc, abs_mul, abs_mul, abs_of_pos h₀]
      have z : |l| * |q a| ≤ 1 :=
        (mul_le_mul hl (amplitude a ha) (abs_nonneg _) (by norm_num)).trans (by norm_num)
      linarith [mul_le_mul_of_nonneg_left z h₀.le]
  have hc (s : ℝ) : Continuous (fun a => pair (P+P₀) (P₀*s*q a)) := by
    unfold pair q; fun_prop
  have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
      (show (1:ℝ)<2 by norm_num) (hc l).continuousOn (hc k).continuousOn
      (by
        intro a ha
        by_cases hh : q a = 0
        · simp only [hh, mul_zero, le_refl]
        exact (hlt a ⟨ha.1.le,ha.2⟩ hh).le)
      ⟨5/4,by constructor <;> norm_num, hlt _ (by constructor <;> norm_num) (by norm_num [q])⟩
  rw [integrated_pair, integrated_pair] at h
  linarith

theorem branch_split (P P₀ j c s : ℝ) (hp : 0 ≤ P) (h₀ : 0 < P₀)
    (h : 0 < j*s*c) (hl : |4*j+s*c| ≤ 64) :
    phase P P₀ (4*j+s*c) < phase P P₀ (4*j-s*c) :=
  strict_phase P P₀ _ _ hp h₀ (by linarith) hl

theorem equal_phase_iff (P P₀ k l : ℝ) (hp : 0 ≤ P) (h₀ : 0 < P₀)
    (hk : |k| ≤ 64) (hl : |l| ≤ 64) :
    phase P P₀ k = phase P P₀ l ↔ k = l ∨ k = -l := by
  constructor
  · intro e
    rcases lt_trichotomy (k^2) (l^2) with h|h|h
    · exact False.elim ((strict_phase P P₀ k l hp h₀ h hl).ne e.symm)
    · have z : (k-l)*(k+l) = 0 := by linarith
      rcases mul_eq_zero.mp z with r|r
      · exact Or.inl (by linarith)
      · exact Or.inr (by linarith)
    · exact False.elim ((strict_phase P P₀ l k hp h₀ h hk).ne e)
  · rintro (rfl|rfl)
    · rfl
    · exact even_response _ _

/- For a nonzero contrast the phase difference decreases strictly with
   carrier load P. These are unwrapped real phases, before reduction
   modulo a full turn. -/
def denom (R x y : ℝ) : ℝ :=
  (pair R x + pair R y)*(√(R^2-x^2)+√(R^2-y^2))

theorem contrast_identity (R x y : ℝ) (hx : |x| ≤ R) (hy : |y| ≤ R) :
    (pair R x - pair R y)*denom R x y = 2*(y^2-x^2) := by
  have low {t : ℝ} (ht : |t| ≤ R) : 0 ≤ R^2-t^2 := by
    have z := pow_le_pow_left₀ (abs_nonneg _) ht 2
    rw [sq_abs] at z
    linarith
  have d : (pair R x - pair R y)*(pair R x + pair R y) =
      2*(√(R^2-x^2)-√(R^2-y^2)) := by
    linarith only [pair_sq R x hx, pair_sq R y hy]
  rw [denom, ← mul_assoc, d]
  linarith only [Real.sq_sqrt (low hx), Real.sq_sqrt (low hy)]

theorem growing_denom (R S x y : ℝ) (hx : |x| ≤ R) (hy : |y| ≤ R)
    (hrs : R < S) : denom R x y < denom S x y := by
  have hr := (abs_nonneg x).trans hx
  have hsq := pow_lt_pow_left₀ hrs hr (by norm_num : (2:ℕ) ≠ 0)
  have first (t : ℝ) (ht : |t| ≤ R) : pair R t < pair S t := by
    have z := abs_le.mp ht
    exact add_lt_add
      (Real.sqrt_lt_sqrt (by linarith [z.1]) (by linarith : R+t < S+t))
      (Real.sqrt_lt_sqrt (by linarith [z.2]) (by linarith : R-t < S-t))
  have second (t : ℝ) (ht : |t| ≤ R) : √(R^2-t^2) < √(S^2-t^2) := by
    have z := pow_le_pow_left₀ (abs_nonneg _) ht 2
    rw [sq_abs] at z
    exact Real.sqrt_lt_sqrt (by linarith) (by linarith)
  have z := add_lt_add (first x hx) (first y hy)
  have w := add_lt_add (second x hx) (second y hy)
  exact mul_lt_mul_of_le_of_lt_of_nonneg_of_pos z.le w
    (add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))
    (lt_of_le_of_lt (by unfold pair; positivity) z)

theorem pair_narrowing (R S x y : ℝ) (h : x^2 < y^2) (hy : |y| ≤ R)
    (hrs : R < S) : pair S x - pair S y < pair R x - pair R y := by
  have hx := (sq_lt_sq.mp h).le.trans hy
  have a := contrast_identity R x y hx hy
  have b := contrast_identity S x y (hx.trans hrs.le) (hy.trans hrs.le)
  have c := growing_denom R S x y hx hy hrs
  have d := sub_pos.mpr (pair_strict S x y h (hy.trans hrs.le))
  by_contra! bad
  have u : 0 ≤ denom R x y := by unfold denom pair; positivity
  have v := mul_lt_mul_of_le_of_lt_of_nonneg_of_pos bad c u d
  linarith only [v,a,b]

theorem contrast_narrowing (P Q P₀ k l : ℝ) (hp : 0 ≤ P) (hpq : P < Q)
    (h₀ : 0 < P₀) (hk : k^2 < l^2) (hl : |l| ≤ 64) :
    phase Q P₀ k - phase Q P₀ l < phase P P₀ k - phase P P₀ l := by
  let d (p a : ℝ) := pair (p+P₀) (P₀*k*q a) - pair (p+P₀) (P₀*l*q a)
  have hlt (a : ℝ) (ha : a ∈ Icc (1:ℝ) 2) (hh : q a ≠ 0) : d Q a < d P a := by
    apply pair_narrowing
    · simp only [mul_pow]
      exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left hk (sq_pos_of_pos h₀))
        (sq_pos_of_ne_zero hh)
    · rw [mul_assoc, abs_mul, abs_mul, abs_of_pos h₀]
      have z : |l| * |q a| ≤ 1 :=
        (mul_le_mul hl (amplitude a ha) (abs_nonneg _) (by norm_num)).trans (by norm_num)
      linarith [mul_le_mul_of_nonneg_left z h₀.le]
    · linarith
  have hc (p s : ℝ) : Continuous (fun a => pair (p+P₀) (P₀*s*q a)) := by
    unfold pair q; fun_prop
  have hd (p : ℝ) : Continuous (d p) := (hc p k).sub (hc p l)
  have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
      (show (1:ℝ)<2 by norm_num) (hd Q).continuousOn (hd P).continuousOn
      (by
        intro a ha
        by_cases hh : q a = 0
        · simp only [d, hh, mul_zero, sub_self, le_refl]
        exact (hlt a ⟨ha.1.le,ha.2⟩ hh).le)
      ⟨5/4,by constructor <;> norm_num, hlt _ (by constructor <;> norm_num) (by norm_num [q])⟩
  have eq (p : ℝ) : (∫ a in (1:ℝ)..2, d p a) =
      2*phase p P₀ k - 2*phase p P₀ l := by
    unfold d
    rw [intervalIntegral.integral_sub ((hc p k).intervalIntegrable _ _)
      ((hc p l).intervalIntegrable _ _), integrated_pair, integrated_pair]
  rw [eq,eq] at h
  linarith

theorem band_extremes (P Q R P₀ k l : ℝ) (hp : 0 ≤ P) (hq : Q ∈ Icc P R)
    (h₀ : 0 < P₀) (hk : k^2 < l^2) (hl : |l| ≤ 64) :
    phase Q P₀ k - phase Q P₀ l ∈
      Icc (phase R P₀ k - phase R P₀ l) (phase P P₀ k - phase P P₀ l) := by
  constructor
  · rcases hq.2.eq_or_lt with rfl|h
    · exact le_rfl
    exact (contrast_narrowing Q R P₀ k l (hp.trans hq.1) h h₀ hk hl).le
  · rcases hq.1.eq_or_lt with rfl|h
    · exact le_rfl
    exact (contrast_narrowing P Q P₀ k l hp h h₀ hk hl).le

/- Exact response moment appearing in the finite-band error budget. -/
def primitive (x : ℝ) : ℝ :=
  1*x^3/3 - 6*x^5/5 + 15*x^7/7 - 20*x^9/9 + 15*x^11/11 - 6*x^13/13 + 1*x^15/15

theorem primitive_deriv (x : ℝ) :
    HasDerivAt primitive (x^2*(1-x^2)^6) x := by
  convert ((((((((((hasDerivAt_id' x).pow 3).const_mul 1).div_const 3).sub
    ((((hasDerivAt_id' x).pow 5).const_mul 6).div_const 5)).add
    ((((hasDerivAt_id' x).pow 7).const_mul 15).div_const 7)).sub
    ((((hasDerivAt_id' x).pow 9).const_mul 20).div_const 9)).add
    ((((hasDerivAt_id' x).pow 11).const_mul 15).div_const 11)).sub
    ((((hasDerivAt_id' x).pow 13).const_mul 6).div_const 13)).add
    ((((hasDerivAt_id' x).pow 15).const_mul 1).div_const 15)) using 1
  · rfl
  · norm_num; ring

theorem square_moment : (∫ a in (1:ℝ)..2, q a ^ 2) = 1/180180 := by
  have dg (a : ℝ) : HasDerivAt (fun x => primitive (2*x-3)/8192) (q a ^ 2) a := by
    have h : HasDerivAt (fun x => 2*x-3) 2 a := by
      simpa using (((hasDerivAt_id' a).const_mul 2).sub_const 3)
    convert ((primitive_deriv _).comp a h).div_const 8192 using 1
    · rfl
    · unfold q; ring
  have hc : Continuous (fun a => q a ^ 2) := by unfold q; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (f:=fun x => primitive (2*x-3)/8192)
      (fun a _ => dg a) (hc.intervalIntegrable _ _)]
  norm_num [primitive]

theorem zero_split_iff (P P₀ j c s : ℝ) (hp : 0 ≤ P) (h₀ : 0 < P₀)
    (hm : |4*j-s*c| ≤ 64) (hp' : |4*j+s*c| ≤ 64) :
    phase P P₀ (4*j-s*c) = phase P P₀ (4*j+s*c) ↔
      j = 0 ∨ s = 0 ∨ c = 0 := by
  rw [equal_phase_iff P P₀ _ _ hp h₀ hm hp']
  constructor
  · rintro (e|e)
    · exact Or.inr (mul_eq_zero.mp (show s*c = 0 by linarith))
    · exact Or.inl (by linarith)
  · rintro (rfl|rfl|rfl)
    · right; ring
    · left; ring
    · left; ring

/-- Two scalar inequalities at the band edges suffice for the whole
    continuum of carrier loads, at every nonnegative scale. -/
theorem uniform_spin_error (P Q R P₀ k l α δ : ℝ) (hp : 0 ≤ P)
    (hq : Q ∈ Icc P R) (h₀ : 0 < P₀) (hk : k^2 < l^2) (hl : |l| ≤ 64)
    (ha : 0 ≤ α)
    (lo : π/2-δ ≤ α*(phase R P₀ k - phase R P₀ l))
    (hi : α*(phase P P₀ k - phase P P₀ l) ≤ π/2+δ) :
    (1-sin (α*(phase Q P₀ k - phase Q P₀ l)))/2 ≤ δ^2/4 := by
  have b := band_extremes P Q R P₀ k l hp hq h₀ hk hl
  have h : |α*(phase Q P₀ k - phase Q P₀ l)-π/2| ≤ δ :=
    abs_le.mpr ⟨by linarith only [lo.trans (mul_le_mul_of_nonneg_left b.1 ha)],
      by linarith only [(mul_le_mul_of_nonneg_left b.2 ha).trans hi]⟩
  have z := pow_le_pow_left₀ (abs_nonneg _) h 2
  rw [sq_abs] at z
  exact (spin_error _).trans (by linarith only [z])

#print axioms mirror
#print axioms endpoints
#print axioms amplitude
#print axioms reflection
#print axioms even_response
#print axioms parity
#print axioms root_reflection
#print axioms root_parity
#print axioms reversed_contrast
#print axioms window
#print axioms optimal_ratio
#print axioms gap_limit
#print axioms spin_error
#print axioms two_spin_errors
#print axioms pair_sq
#print axioms pair_strict
#print axioms integrated_pair
#print axioms strict_phase
#print axioms branch_split
#print axioms equal_phase_iff
#print axioms contrast_identity
#print axioms growing_denom
#print axioms pair_narrowing
#print axioms contrast_narrowing
#print axioms band_extremes
#print axioms primitive_deriv
#print axioms square_moment
#print axioms zero_split_iff
#print axioms uniform_spin_error
end
end Transit
