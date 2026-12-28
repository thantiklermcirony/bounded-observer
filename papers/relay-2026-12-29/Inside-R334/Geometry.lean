import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
R334. Doubling, collapsing triangles and a global squared length.

The first route through fromCosines supplies a limit at infinity.
The second route through geometry derives the same coefficient on all
positive scales from homogeneity and triangles alone once the two
cosine identities hold. It assumes no limit, continuity or smoothness
of the length function or cosine data.
-/

namespace Geometry334
noncomputable section
open Filter Topology

def K (D : ℝ → ℝ) (t : ℝ) : ℝ := (D t - t)/(t-1)^2

def Step (D : ℝ → ℝ) (t : ℝ) : Prop :=
  D (t*t) = (t+1)^2 * D t - t*(1+t+t^2)

theorem doubling (D : ℝ → ℝ) {t : ℝ} (ht : 1 < t) :
    K D (t*t) = K D t ↔ Step D t := by
  have h1 : (t-1)^2 ≠ 0 := pow_ne_zero _ (sub_ne_zero.mpr ht.ne')
  have h2 : (t*t-1)^2 ≠ 0 := pow_ne_zero _ (by nlinarith)
  unfold K Step
  rw [div_eq_div_iff h2 h1]
  constructor
  · intro h
    apply mul_right_cancel₀ h1
    linear_combination h
  · intro h
    linear_combination (t-1)^2 * h

/-- The comparison uses a supplied cosine computed from the three lengths. -/
theorem cosine {D : ℝ → ℝ} {t u : ℝ} (ht : 1 < t) (hp : 0 < D t)
    (hu : u = ((1+t^2)*D t-D (t*t))/(2*t*D t)) :
    (1+u)/2 = (1+t+t^2)/(4*D t) ↔ Step D t := by
  have ht0 : 0 < t := by linarith
  unfold Step
  rw [hu]
  field_simp
  constructor <;> intro h <;> linarith

theorem orbit {F : ℝ → ℝ} (h : ∀ s : ℝ, 1 < s → F (s*s) = F s)
    {t : ℝ} (ht : 1 < t) (n : ℕ) : F (t^(2^n : ℕ)) = F t := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hs : 1 < t^(2^n : ℕ) := one_lt_pow₀ ht (by positivity)
    rw [pow_succ, pow_mul, pow_two, h _ hs, ih]

theorem escape {t : ℝ} (ht : 1 < t) :
    Tendsto (fun n : ℕ => t^(2^n : ℕ)) atTop atTop :=
  (tendsto_pow_atTop_atTop_of_one_lt ht).comp
    (tendsto_pow_atTop_atTop_of_one_lt (by decide : 1 < (2 : ℕ)))

theorem invariant {F : ℝ → ℝ} {c : ℝ} (h : ∀ s : ℝ, 1 < s → F (s*s) = F s)
    (hl : Tendsto F atTop (nhds c)) {t : ℝ} (ht : 1 < t) : F t = c := by
  apply tendsto_nhds_unique_of_forall (f := fun _ : ℕ => F t)
    tendsto_const_nhds (hl.comp (escape ht))
  exact fun n => (orbit h ht n).symm

theorem rearrange (D : ℝ → ℝ) (c : ℝ) {t : ℝ} (ht : 1 < t) :
    K D t = c ↔ D t = t + c*(t-1)^2 := by
  unfold K
  rw [div_eq_iff (pow_ne_zero _ (sub_ne_zero.mpr ht.ne'))]
  constructor <;> intro h <;> linarith

theorem quadratic {D : ℝ → ℝ} {c : ℝ} (h : ∀ s : ℝ, 1 < s → Step D s)
    (hl : Tendsto (K D) atTop (nhds c)) {t : ℝ} (ht : 1 < t) :
    D t = t + c*(t-1)^2 :=
  (rearrange D c ht).mp
    (invariant (fun s hs => (doubling D hs).mpr (h s hs)) hl ht)

theorem fromCosines {D u : ℝ → ℝ} {c : ℝ}
    (hp : ∀ s : ℝ, 1 < s → 0 < D s)
    (hu : ∀ s : ℝ, 1 < s → u s = ((1+s^2)*D s-D (s*s))/(2*s*D s))
    (hc : ∀ s : ℝ, 1 < s → (1+u s)/2 = (1+s+s^2)/(4*D s))
    (hl : Tendsto (K D) atTop (nhds c)) {t : ℝ} (ht : 1 < t) :
    D t = t + c*(t-1)^2 :=
  quadratic (fun s hs => (cosine hs (hp s hs) (hu s hs)).mp (hc s hs)) hl ht


theorem gap (x y z : ℝ) (h : |x-y| ≤ z) :
    (x^2-y^2)^2 ≤ z^2 * (2*(x^2+y^2)) := by
  have h1 : (x-y)^2 ≤ z^2 := by
    calc
      _ = |x-y|^2 := (sq_abs _).symm
      _ ≤ _ := pow_le_pow_left₀ (abs_nonneg _) h 2
  have h2 : (x+y)^2 ≤ 2*(x^2+y^2) := by nlinarith [sq_nonneg (x-y)]
  calc
    _ = (x-y)^2 * (x+y)^2 := by ring
    _ ≤ _ := mul_le_mul h1 h2 (sq_nonneg _) (sq_nonneg _)

theorem collapse (x y z : ℕ → ℝ) (p q : ℝ)
    (hx : Tendsto (fun n => (x n)^2) atTop (𝓝 p))
    (hy : Tendsto (fun n => (y n)^2) atTop (𝓝 q))
    (hz : Tendsto (fun n => (z n)^2) atTop (𝓝 0))
    (tri : ∀ n, |x n-y n| ≤ z n) : p = q := by
  have h1 := (hx.sub hy).pow 2
  have h2 := hz.mul (tendsto_const_nhds (x := (2:ℝ)) |>.mul (hx.add hy))
  have h3 : (p-q)^2 ≤ 0 * (2*(p+q)) :=
    le_of_tendsto_of_tendsto' h1 h2 (fun n => gap _ _ _ (tri n))
  rw [zero_mul] at h3
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm h3 (sq_nonneg _)))

theorem pin (A B x y z : ℕ → ℝ) (p q r : ℝ)
    (hA : Tendsto A atTop (𝓝 0)) (hB : Tendsto B atTop (𝓝 0))
    (hx : ∀ n, (x n)^2 = A n + p*(1-A n)^2)
    (hy : ∀ n, (y n)^2 = B n + q*(1-B n)^2)
    (hz : ∀ n, (z n)^2 = A n*B n + r*(A n-B n)^2)
    (tri : ∀ n, |x n-y n| ≤ z n) : p = q := by
  apply collapse x y z p q _ _ _ tri
  · simp only [hx]
    simpa using hA.add ((tendsto_const_nhds (x := p)).mul
      (((tendsto_const_nhds (x := (1:ℝ))).sub hA).pow 2))
  · simp only [hy]
    simpa using hB.add ((tendsto_const_nhds (x := q)).mul
      (((tendsto_const_nhds (x := (1:ℝ))).sub hB).pow 2))
  · simp only [hz]
    simpa using (hA.mul hB).add
      ((tendsto_const_nhds (x := r)).mul ((hA.sub hB).pow 2))

/-- The scale is t raised to the negative power 2^n. -/
def sample (t : ℝ) (n : ℕ) : ℝ := (t⁻¹)^((2:ℕ)^n)

theorem sampleLimit (t : ℝ) (ht : 1 < t) :
    Tendsto (sample t) atTop (𝓝 0) := by
  have hp : 0 < t := lt_trans zero_lt_one ht
  exact (tendsto_pow_atTop_nhds_zero_of_lt_one (inv_pos.mpr hp).le
    (inv_lt_one_of_one_lt₀ ht)).comp
    (tendsto_pow_atTop_atTop_of_one_lt (show (1:ℕ) < 2 by decide))

/-- Only the two triangle inequalities involving the long sides are used. -/
theorem pinDyadic (ell : ℝ → ℝ → ℝ) (k : ℝ → ℝ) (t s : ℝ)
    (ht : 1 < t) (hs : t < s)
    (hx : ∀ n, (ell 1 (sample t n))^2 =
      sample t n + k t*(1-sample t n)^2)
    (hy : ∀ n, (ell 1 (sample s n))^2 =
      sample s n + k s*(1-sample s n)^2)
    (hz : ∀ n, (ell (sample t n) (sample s n))^2 =
      sample t n*sample s n + k (s/t)*(sample t n-sample s n)^2)
    (left : ∀ n, ell 1 (sample t n) ≤
      ell 1 (sample s n) + ell (sample t n) (sample s n))
    (right : ∀ n, ell 1 (sample s n) ≤
      ell 1 (sample t n) + ell (sample t n) (sample s n)) :
    k t = k s := by
  refine pin (sample t) (sample s) (fun n => ell 1 (sample t n))
    (fun n => ell 1 (sample s n)) (fun n => ell (sample t n) (sample s n))
    (k t) (k s) (k (s/t)) (sampleLimit t ht) (sampleLimit s (lt_trans ht hs))
    hx hy hz ?_
  intro n
  exact abs_le.mpr ⟨by linarith [right n], by linarith [left n]⟩

/-- Scale a squared length down to a pair whose smaller entry is one. -/
def Scale (ell : ℝ → ℝ → ℝ) (D : ℝ → ℝ) : Prop :=
  ∀ a b : ℝ, 0 < b → b < a → (ell a b)^2 = b^2 * D (a/b)

theorem edge {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ} (h : Scale ell D)
    {a b : ℝ} (hb : 0 < b) (hab : b < a) :
    (ell a b)^2 = a*b + K D (a/b)*(a-b)^2 := by
  have ht := (one_lt_div₀ hb).mpr hab
  rw [h a b hb hab, (rearrange D (K D (a/b)) ht).mp rfl]
  field_simp

theorem sampleRange {s : ℝ} (hs : 1 < s) (n : ℕ) :
    0 < sample s n ∧ sample s n < 1 := by
  have hp : 0 < s := by linarith
  rw [sample,inv_pow]
  exact ⟨by positivity, inv_lt_one_of_one_lt₀ (one_lt_pow₀ hs (by positivity))⟩

theorem sampleOrder {t s : ℝ} (ht : 1 < t) (hs : t < s) (n : ℕ) :
    sample s n < sample t n := by
  have tp : 0 < t := by linarith
  have sp : 0 < s := by linarith
  unfold sample
  exact pow_lt_pow_left₀ ((inv_lt_inv₀ sp tp).mpr hs)
    (inv_pos.mpr sp).le (by positivity)

theorem sampleLong {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ}
    (scale : Scale ell D) (step : ∀ s : ℝ, 1 < s → Step D s)
    {t : ℝ} (ht : 1 < t) (n : ℕ) :
    (ell 1 (sample t n))^2 = sample t n + K D t*(1-sample t n)^2 := by
  obtain ⟨h0,h1⟩ := sampleRange ht n
  have hq : 1/sample t n = t^(2^n : ℕ) := by rw [sample, one_div, inv_pow, inv_inv]
  rw [edge scale h0 h1, one_mul, hq]
  rw [orbit (fun s hs => (doubling D hs).mpr (step s hs)) ht n]

theorem sampleShort {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ}
    (scale : Scale ell D) (step : ∀ s : ℝ, 1 < s → Step D s)
    {t s : ℝ} (ht : 1 < t) (hs : t < s) (n : ℕ) :
    (ell (sample t n) (sample s n))^2 =
      sample t n*sample s n + K D (s/t)*(sample t n - sample s n)^2 := by
  have hr := (one_lt_div₀ (lt_trans zero_lt_one ht)).mpr hs
  have hq : sample t n / sample s n = (s/t)^(2^n : ℕ) := by
    rw [sample,sample,← div_pow,inv_div_inv]
  rw [edge scale (sampleRange (lt_trans ht hs) n).1 (sampleOrder ht hs n), hq]
  rw [orbit (fun r h => (doubling D h).mpr (step r h)) hr n]

/-- Two different orbits are compared by the same triangles. -/
theorem agree {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ}
    (scale : Scale ell D) (step : ∀ s : ℝ, 1 < s → Step D s)
    (tri : ∀ a b : ℝ, 0 < b → b < a → a < 1 → |ell 1 a - ell 1 b| ≤ ell a b)
    {t s : ℝ} (ht : 1 < t) (hs : t < s) :
    K D t = K D s := by
  have H (n : ℕ) := abs_le.mp (tri _ _ (sampleRange (lt_trans ht hs) n).1
    (sampleOrder ht hs n) (sampleRange ht n).2)
  apply pinDyadic ell (K D) t s ht hs (sampleLong scale step ht)
    (sampleLong scale step (lt_trans ht hs)) (sampleShort scale step ht hs)
  · intro n
    linarith [(H n).2]
  · intro n
    linarith [(H n).1]

theorem common {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ}
    (scale : Scale ell D) (step : ∀ s : ℝ, 1 < s → Step D s)
    (tri : ∀ a b : ℝ, 0 < b → b < a → a < 1 → |ell 1 a - ell 1 b| ≤ ell a b)
    {t : ℝ} (ht : 1 < t) : K D t = K D 2 := by
  rcases lt_trichotomy t 2 with h | h | h
  · exact agree scale step tri ht h
  · rw [h]
  · exact (agree scale step tri (by norm_num) h).symm

/-- A common absolute unit is chosen so that ell 1 1 = 1. -/
def PairLaw (ell : ℝ → ℝ → ℝ) (c : ℝ) : Prop :=
  ∀ a b : ℝ, 0 < a → 0 < b → (ell a b)^2 = a*b + c*(a-b)^2

theorem scaleFromLengths {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ}
    (sym : ∀ a b : ℝ, 0 < a → 0 < b → ell a b = ell b a)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → ell (t*a) (t*b) = t*ell a b)
    (hd : ∀ s : ℝ, 0 < s → D s = (ell 1 s)^2) :
    Scale ell D := by
  intro a b hb hab
  have hq : 0 < a/b := div_pos (lt_trans hb hab) hb
  have hh := hom (a/b) 1 b hq zero_lt_one hb
  rw [mul_div_cancel₀ _ hb.ne',mul_one,sym _ _ hq zero_lt_one] at hh
  rw [hd _ hq,hh,mul_pow]

theorem triangleBound {ell : ℝ → ℝ → ℝ}
    (sym : ∀ a b : ℝ, 0 < a → 0 < b → ell a b = ell b a)
    (triangle : ∀ a b c : ℝ, 0 < a → 0 < b → 0 < c → ell a c ≤ ell a b + ell b c) :
    ∀ a b : ℝ, 0 < b → b < a → a < 1 → |ell 1 a - ell 1 b| ≤ ell a b := by
  intro a b hb hba _
  have ha := lt_trans hb hba
  have h := triangle 1 b a zero_lt_one hb ha
  rw [sym b a hb ha] at h
  exact abs_le.mpr ⟨by linarith [triangle 1 a b zero_lt_one ha hb], by linarith⟩

/-- Reduce the cosine at the middle vertex of the triple (1,s,s²). -/
theorem stepFromLengths {ell : ℝ → ℝ → ℝ} {D u : ℝ → ℝ}
    (pos : ∀ a b : ℝ, 0 < a → 0 < b → 0 < ell a b)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → ell (t*a) (t*b) = t*ell a b)
    (hd : ∀ s : ℝ, 0 < s → D s = (ell 1 s)^2)
    (hu : ∀ s : ℝ, 1 < s → u s =
      ((ell 1 s)^2+(ell s (s*s))^2-(ell 1 (s*s))^2)/(2*ell 1 s*ell s (s*s)))
    (hc : ∀ s : ℝ, 1 < s → (1+u s)/2 = (1+s+s^2)/(4*D s)) :
    ∀ s : ℝ, 1 < s → Step D s := by
  intro s hs
  have hp := lt_trans zero_lt_one hs
  have he := pos 1 s zero_lt_one hp
  have hdpos : 0 < D s := by rw [hd s hp]; positivity
  have hh := hom 1 s s zero_lt_one hp hp
  rw [mul_one] at hh
  have hq : u s = ((1+s^2)*D s-D (s*s))/(2*s*D s) := by
    rw [hu s hs, hh, hd s hp, hd _ (mul_pos hp hp)]
    congr 1 <;> ring
  exact (cosine hs hdpos hq).mp (hc s hs)

theorem allPairs {ell : ℝ → ℝ → ℝ} {D : ℝ → ℝ}
    (unit : ell 1 1 = 1)
    (sym : ∀ a b : ℝ, 0 < a → 0 < b → ell a b = ell b a)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → ell (t*a) (t*b) = t*ell a b)
    (scale : Scale ell D)
    (fix : ∀ s : ℝ, 1 < s → K D s = K D 2) :
    PairLaw ell (K D 2) := by
  have above (a b : ℝ) (hb : 0 < b) (h : b < a) :
      (ell a b)^2 = a*b + K D 2*(a-b)^2 := by
    rw [edge scale hb h, fix (a/b) ((one_lt_div₀ hb).mpr h)]
  intro a b ha hb
  rcases lt_trichotomy b a with h | h | h
  · exact above _ _ hb h
  · subst b
    have hdiag := hom 1 1 a zero_lt_one zero_lt_one ha
    rw [unit,mul_one] at hdiag
    rw [hdiag]
    ring
  · rw [sym a b ha hb, above b a ha h]
    ring

/-- Equal large inputs and a shrinking third input force a lower bound
on the free coefficient. Only the triangle inequality and the pair law enter. -/
theorem quarter {ell : ℝ → ℝ → ℝ} {c : ℝ}
    (unit : ell 1 1 = 1)
    (sym : ∀ a b : ℝ, 0 < a → 0 < b → ell a b = ell b a)
    (triangle : ∀ a b d : ℝ, 0 < a → 0 < b → 0 < d → ell a d ≤ ell a b + ell b d)
    (pairs : PairLaw ell c) : 1/4 ≤ c := by
  have ht : (1:ℝ) < 2 := by norm_num
  have ha := sampleLimit 2 ht
  have lim : Tendsto (fun n => sample 2 n + c*(1-sample 2 n)^2) atTop (𝓝 c) := by
    simpa using ha.add ((tendsto_const_nhds (x := c)).mul
      (((tendsto_const_nhds (x := (1:ℝ))).sub ha).pow 2))
  apply le_of_tendsto_of_tendsto' tendsto_const_nhds lim
  intro n
  have hp := (sampleRange ht n).1
  have ht' := triangle 1 (sample 2 n) 1 zero_lt_one hp zero_lt_one
  rw [unit,sym _ _ hp zero_lt_one] at ht'
  have hh := pairs 1 (sample 2 n) zero_lt_one hp
  rw [one_mul] at hh
  change (1:ℝ)/4 ≤ sample 2 n + c*(1-sample 2 n)^2
  rw [← hh]
  nlinarith

/-- Main theorem. The cosine relation and triangle geometry suffice at
every positive scale. Neither a tail limit nor any regularity is assumed. -/
theorem geometry {ell : ℝ → ℝ → ℝ} {D u : ℝ → ℝ}
    (unit : ell 1 1 = 1)
    (pos : ∀ a b : ℝ, 0 < a → 0 < b → 0 < ell a b)
    (sym : ∀ a b : ℝ, 0 < a → 0 < b → ell a b = ell b a)
    (hom : ∀ a b t : ℝ, 0 < a → 0 < b → 0 < t → ell (t*a) (t*b) = t*ell a b)
    (triangle : ∀ a b c : ℝ, 0 < a → 0 < b → 0 < c → ell a c ≤ ell a b + ell b c)
    (hd : ∀ s : ℝ, 0 < s → D s = (ell 1 s)^2)
    (hu : ∀ s : ℝ, 1 < s → u s =
      ((ell 1 s)^2+(ell s (s*s))^2-(ell 1 (s*s))^2)/(2*ell 1 s*ell s (s*s)))
    (hc : ∀ s : ℝ, 1 < s → (1+u s)/2 = (1+s+s^2)/(4*D s)) :
    (∀ s : ℝ, 1 < s → K D s = K D 2) ∧
    (∀ t : ℝ, 0 < t → D t = t + K D 2*(t-1)^2) ∧ PairLaw ell (K D 2) := by
  have scale := scaleFromLengths sym hom hd
  have step := stepFromLengths pos hom hd hu hc
  have fix : ∀ s : ℝ, 1 < s → K D s = K D 2 :=
    fun _ hs => common scale step (triangleBound sym triangle) hs
  have pairs := allPairs unit sym hom scale fix
  refine ⟨fix,?_,pairs⟩
  intro t ht
  rw [hd t ht,pairs 1 t zero_lt_one ht]
  ring

end

#print axioms doubling
#print axioms cosine
#print axioms orbit
#print axioms escape
#print axioms invariant
#print axioms rearrange
#print axioms quadratic
#print axioms fromCosines
#print axioms gap
#print axioms collapse
#print axioms pin
#print axioms sampleLimit
#print axioms pinDyadic
#print axioms edge
#print axioms sampleRange
#print axioms sampleOrder
#print axioms sampleLong
#print axioms sampleShort
#print axioms agree
#print axioms common
#print axioms scaleFromLengths
#print axioms triangleBound
#print axioms stepFromLengths
#print axioms allPairs
#print axioms quarter
#print axioms geometry

end Geometry334
