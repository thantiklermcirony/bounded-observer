import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! R351. Three loading levels, observed at a common time t.
The input expansion belongs to the physical model. The algebra, limits
and invariance to a single common affine readout are proved here. -/

namespace Ratio351
noncomputable section

open Filter Topology

def ratio (p q s : ℝ → ℝ) (t : ℝ) : ℝ :=
  (5/4) * (p t - p 0) * (s t - 2*q t + p t) / (q t - p t)^2

def readout (g b : ℝ) (p : ℝ → ℝ) (t : ℝ) := g * p t + b

/-- The baseline must pass through the same readout as the three traces. -/
theorem affine (p q s : ℝ → ℝ) {g : ℝ} (hg : g ≠ 0) (b : ℝ) :
    ratio (readout g b p) (readout g b q) (readout g b s) = ratio p q s := by
  funext t
  unfold ratio readout
  rw [show 5/4 * (g*p t+b-(g*p 0+b)) * (g*s t+b-2*(g*q t+b)+(g*p t+b)) =
        g^2 * (5/4*(p t-p 0)*(s t-2*q t+p t)) by ring,
    show (g*q t+b-(g*p t+b))^2 = g^2 * (q t-p t)^2 by ring,
    mul_div_mul_left _ _ (pow_ne_zero 2 hg)]

theorem affine_defined (p q : ℝ → ℝ) {g : ℝ} (hg : g ≠ 0) (b t : ℝ) :
    readout g b q t - readout g b p t ≠ 0 ↔ q t - p t ≠ 0 := by
  unfold readout
  rw [show g*q t+b-(g*p t+b) = g*(q t-p t) by ring]
  simp [hg]

/-- Cancel the common eighth power away from zero. The separate nonvanishing
    conclusion below prevents reliance on the totalized value of division. -/
theorem cancel (p q s : ℝ → ℝ) {t a b c : ℝ} (ht : t ≠ 0)
    (ha : p t - p 0 = t^2 * a) (hb : q t - p t = t^4 * b)
    (hc : s t - 2*q t + p t = t^6 * c) :
    ratio p q s t = (5/4) * a * c / b^2 := by
  rw [ratio,ha,hb,hc,show 5/4*(t^2*a)*(t^6*c) = t^8*(5/4*a*c) by ring,
    show (t^4*b)^2 = t^8*b^2 by ring,mul_div_mul_left _ _ (pow_ne_zero 8 ht)]

theorem scaled (p q s A B C : ℝ → ℝ) {a b c : ℝ} (hb : b ≠ 0)
    (f : ∀ t, p t - p 0 = t^2 * A t) (g : ∀ t, q t - p t = t^4 * B t)
    (h : ∀ t, s t - 2*q t + p t = t^6 * C t)
    (fa : Tendsto A (𝓝[≠] 0) (𝓝 a)) (fb : Tendsto B (𝓝[≠] 0) (𝓝 b))
    (fc : Tendsto C (𝓝[≠] 0) (𝓝 c)) :
    (∀ᶠ t in 𝓝[≠] (0:ℝ), q t - p t ≠ 0) ∧
    Tendsto (ratio p q s) (𝓝[≠] 0) (𝓝 (5/4*a*c/b^2)) := by
  have nz : ∀ᶠ t in 𝓝[≠] (0:ℝ), t ≠ 0 := self_mem_nhdsWithin
  constructor
  · filter_upwards [nz,fb.eventually_ne hb] with t ht hbt
    rw [g]
    exact mul_ne_zero (pow_ne_zero 4 ht) hbt
  · have first : Tendsto (fun _ : ℝ => (5/4:ℝ)) (𝓝[≠] 0) (𝓝 (5/4)) :=
      tendsto_const_nhds
    apply (((first.mul fa).mul fc).div (fb.pow 2) (pow_ne_zero 2 hb)).congr'
    filter_upwards [nz] with t ht
    exact (cancel p q s ht (f t) (g t) (h t)).symm

variable (w h k l u v r : ℝ)

/-- R need not converge. The estimate only uses t²R(t) → 0, which includes
    every bounded remainder after factoring out t⁸. -/
def trace (j : ℝ) (R : ℝ → ℝ) (t : ℝ) :=
  1 - 2*w*t^2 + (u+w*h*k*j/12)*t^4 +
    (v+r*j-w*h^2*l*j^2/360)*t^6 + t^8*R t

def small (R : ℝ → ℝ) : Prop :=
  Tendsto (fun t => t^2*R t) (𝓝[≠] (0 : ℝ)) (𝓝 0)

theorem power_zero {n : ℕ} (hn : n ≠ 0) :
    Tendsto (fun t => t^n) (𝓝[≠] (0 : ℝ)) (𝓝 0) := by
  have t : Tendsto (fun x : ℝ => x) (𝓝[≠] 0) (𝓝 0) := tendsto_nhdsWithin_of_tendsto_nhds tendsto_id
  simpa only [zero_pow hn] using t.pow n

theorem bounded {R : ℝ → ℝ} {m : ℝ} (h : ∀ᶠ t in 𝓝[≠] (0:ℝ), |R t| ≤ m) :
    small R := by
  have c : Tendsto (fun _ : ℝ => m) (𝓝[≠] 0) (𝓝 m) := tendsto_const_nhds
  have s := (power_zero (n:=2) (by decide)).mul c
  rw [zero_mul] at s
  have both : ∀ᶠ t in 𝓝[≠] (0:ℝ), -(t^2*m) ≤ t^2*R t ∧ t^2*R t ≤ t^2*m := by
    filter_upwards [h] with t ht
    rw [← abs_le,abs_mul,abs_of_nonneg (sq_nonneg t)]
    exact mul_le_mul_of_nonneg_left ht (sq_nonneg t)
  have ns := s.neg
  rw [neg_zero] at ns
  unfold small
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' ns s
  · exact both.mono fun _ t => t.1
  · exact both.mono fun _ t => t.2

theorem from_limit {R : ℝ → ℝ} {m : ℝ} (h : Tendsto R (𝓝[≠] 0) (𝓝 m)) :
    small R := by
  unfold small
  simpa only [zero_mul] using (power_zero (n:=2) (by decide)).mul h

theorem identify (hw : 0 < w) (hh : 0 < h) (hk : 0 < k)
    {X Y Z : ℝ → ℝ} (hx : small X) (hy : small Y) (hz : small Z) :
    let p := trace w h k l u v r 0 X
    let q := trace w h k l u v r 1 Y
    let s := trace w h k l u v r 2 Z
    (∀ᶠ t in 𝓝[≠] (0:ℝ), q t - p t ≠ 0) ∧
    Tendsto (ratio p q s) (𝓝[≠] 0) (𝓝 (2*l/k^2)) := by
  let A := fun t : ℝ => -2*w + u*t^2 + v*t^4 + t^4*(t^2*X t)
  let B := fun t : ℝ => w*h*k/12 + (r-w*h^2*l/360)*t^2 + t^2*(t^2*Y t-t^2*X t)
  let C := fun t : ℝ => -(w*h^2*l/180) + (t^2*Z t-2*(t^2*Y t)+t^2*X t)
  have val : 2*l/k^2 = 5/4 * (-2*w) * (-(w*h^2*l/180)) / (w*h*k/12)^2 := by
    field_simp
    ring
  have cst (z : ℝ) : Tendsto (fun _ : ℝ => z) (𝓝[≠] 0) (𝓝 z) := tendsto_const_nhds
  have h₂ := power_zero (n:=2) (by decide)
  have h₄ := power_zero (n:=4) (by decide)
  unfold small at hx hy hz
  dsimp only
  rw [val]
  apply scaled _ _ _ A B C (by positivity)
  · intro t; unfold A trace; ring
  · intro t; unfold B trace; ring
  · intro t; unfold C trace; ring
  · simpa only [mul_zero,zero_mul,add_zero] using
      ((((cst (-2*w)).add ((cst u).mul h₂)).add ((cst v).mul h₄)).add (h₄.mul hx))
  · simpa only [mul_zero,zero_mul,add_zero] using
      (((cst (w*h*k/12)).add ((cst (r-w*h^2*l/360)).mul h₂)).add (h₂.mul (hy.sub hx)))
  · simpa only [mul_zero,sub_zero,add_zero] using
      ((cst (-(w*h^2*l/180))).add ((hz.sub ((cst 2).mul hy)).add hx))


/-- A fourth loading level isolates the cubic part of the eighth coefficient. -/
def higher (p q s z : ℝ → ℝ) (t : ℝ) : ℝ :=
  35/72 * (p t - p 0)^2 * (z t - 3*s t + 3*q t - p t) / (q t - p t)^3

theorem higher_affine (p q s z : ℝ → ℝ) {g : ℝ} (hg : g ≠ 0) (b : ℝ) :
    higher (readout g b p) (readout g b q) (readout g b s) (readout g b z) =
    higher p q s z := by
  funext t
  unfold higher readout
  rw [show 35/72 * (g*p t+b-(g*p 0+b))^2 *
        (g*z t+b-3*(g*s t+b)+3*(g*q t+b)-(g*p t+b)) =
        g^3 * (35/72*(p t-p 0)^2*(z t-3*s t+3*q t-p t)) by ring,
    show (g*q t+b-(g*p t+b))^3 = g^3 * (q t-p t)^3 by ring,
    mul_div_mul_left _ _ (pow_ne_zero 3 hg)]

variable (m d₀ d₁ d₂ : ℝ)

def tail (j : ℝ) (R : ℝ → ℝ) (t : ℝ) :=
  d₀ + d₁*j + d₂*j^2 + w*h^3*m*j^3/20160 + t^2*R t

def curve (j : ℝ) (R : ℝ → ℝ) :=
  trace w h k l u v r j (tail w h m d₀ d₁ d₂ j R)

theorem tail_limit (j : ℝ) {R : ℝ → ℝ} (hr : small R) :
    Tendsto (tail w h m d₀ d₁ d₂ j R) (𝓝[≠] 0)
      (𝓝 (d₀ + d₁*j + d₂*j^2 + w*h^3*m*j^3/20160)) := by
  unfold small at hr
  unfold tail
  rw [← add_zero (d₀ + d₁*j + d₂*j^2 + w*h^3*m*j^3/20160)]
  simpa only [add_zero] using
    ((tendsto_const_nhds (x:=d₀ + d₁*j + d₂*j^2 + w*h^3*m*j^3/20160)).add hr)

theorem third_difference (X Y Z U : ℝ → ℝ) (t : ℝ) :
    let f := curve w h k l u v r m d₀ d₁ d₂
    f 3 U t - 3*f 2 Z t + 3*f 1 Y t - f 0 X t =
      t^8 * (w*h^3*m/3360 + (t^2*U t-3*(t^2*Z t)+3*(t^2*Y t)-t^2*X t)) := by
  dsimp only [curve,trace,tail]
  ring

theorem identify_higher (hw : 0 < w) (hh : 0 < h) (hk : 0 < k)
    {X Y Z U : ℝ → ℝ} (hx : small X) (hy : small Y) (hz : small Z) (hu : small U) :
    let f := curve w h k l u v r m d₀ d₁ d₂
    Tendsto (higher (f 0 X) (f 1 Y) (f 2 Z) (f 3 U)) (𝓝[≠] 0) (𝓝 (m/k^3)) := by
  let f := curve w h k l u v r m d₀ d₁ d₂
  let X' := tail w h m d₀ d₁ d₂ 0 X
  let Y' := tail w h m d₀ d₁ d₂ 1 Y
  let A := fun t : ℝ => -2*w + u*t^2 + v*t^4 + t^4*(t^2*X' t)
  let B := fun t : ℝ => w*h*k/12 + (r-w*h^2*l/360)*t^2 + t^2*(t^2*Y' t-t^2*X' t)
  let C := fun t : ℝ => w*h^3*m/3360 + (t^2*U t-3*(t^2*Z t)+3*(t^2*Y t)-t^2*X t)
  have hx' : small X' := from_limit (tail_limit w h m d₀ d₁ d₂ 0 hx)
  have hy' : small Y' := from_limit (tail_limit w h m d₀ d₁ d₂ 1 hy)
  have cst (z : ℝ) : Tendsto (fun _ : ℝ => z) (𝓝[≠] 0) (𝓝 z) := tendsto_const_nhds
  have h₂ := power_zero (n:=2) (by decide)
  have h₄ := power_zero (n:=4) (by decide)
  unfold small at hx hy hz hu hx' hy'
  have a : Tendsto A (𝓝[≠] 0) (𝓝 (-2*w)) := by
    simpa only [mul_zero,zero_mul,add_zero] using
      ((((cst (-2*w)).add ((cst u).mul h₂)).add ((cst v).mul h₄)).add (h₄.mul hx'))
  have b : Tendsto B (𝓝[≠] 0) (𝓝 (w*h*k/12)) := by
    simpa only [mul_zero,zero_mul,add_zero] using
      (((cst (w*h*k/12)).add ((cst (r-w*h^2*l/360)).mul h₂)).add (h₂.mul (hy'.sub hx')))
  have c : Tendsto C (𝓝[≠] 0) (𝓝 (w*h^3*m/3360)) := by
    simpa only [mul_zero,sub_zero,add_zero] using
      ((cst (w*h^3*m/3360)).add (((hu.sub ((cst 3).mul hz)).add ((cst 3).mul hy)).sub hx))
  have val : m/k^3 = 35/72 * (-2*w)^2 * (w*h^3*m/3360) / (w*h*k/12)^3 := by
    field_simp
    ring
  rw [val]
  apply ((((cst (35/72)).mul (a.pow 2)).mul c).div (b.pow 3) (by positivity)).congr'
  have nz : ∀ᶠ t in 𝓝[≠] (0:ℝ), t ≠ 0 := self_mem_nhdsWithin
  filter_upwards [nz] with t ht
  have f0 : f 0 X t - f 0 X 0 = t^2*A t := by dsimp only [A,f,curve,trace,X']; ring
  have f1 : f 1 Y t - f 0 X t = t^4*B t := by dsimp only [B,f,curve,trace,X',Y']; ring
  have f3 : f 3 U t - 3*f 2 Z t + 3*f 1 Y t - f 0 X t = t^8*C t :=
    third_difference w h k l u v r m d₀ d₁ d₂ X Y Z U t
  change 35/72*(A t)^2*C t / (B t)^3 = higher (f 0 X) (f 1 Y) (f 2 Z) (f 3 U) t
  rw [higher,f0,f1,f3,show 35/72*(t^2*A t)^2*(t^8*C t) =
    t^12*(35/72*(A t)^2*C t) by ring, show (t^4*B t)^3 = t^12*(B t)^3 by ring,
    mul_div_mul_left _ _ (pow_ne_zero 12 ht)]


/-- k is the squared incident overlap, p the signed product a b d,
    and D the squared cross overlap d². Rows are triangle, path middle,
    star, path end, and a single incident load with its partner isolated. -/
def signature (K p D : ℝ) : ℝ × ℝ :=
  (2*(2*K+2*p)/K^2, ((4+D)*K+8*p)/K^3)

theorem incidence (a b d : ℝ) :
    let K := a^2+b^2
    let p := a*b*d
    (2*a^2+2*b^2+2*a*b*d = 2*K+2*p) ∧
    ((2*a+d*b)^2+(d*a+2*b)^2 = (4+d^2)*K+8*p) := by
  constructor <;> ring

theorem table :
    signature 2 (-1) 1 = (1,1/4) ∧ signature 2 0 0 = (2,1) ∧
    signature 2 1 1 = (3,9/4) ∧ signature 1 0 1 = (4,5) ∧
    signature 1 0 0 = (4,4) := by
  norm_num [signature]

/-- For two separately addressable neighbours the mixed coefficient
    cancels unequal actuator magnitudes. Any constant and single-actuator
    terms in the sixth-order coefficient are included in D and H.
    The common gain g and clock scale τ need only be nonzero. -/
theorem mixed {w f g h τ : ℝ} (hw : 0 < w) (hf : 0 < f) (hh : 0 < h)
    (hg : g ≠ 0) (ht : τ ≠ 0) (p u : ℝ) (D H : ℝ → ℝ) :
    let A := g*τ^2*(-2*w)
    let B := fun x y : ℝ => g*τ^4*(u+w*(f*x+h*y)/12)
    let C := fun x y : ℝ => g*τ^6*(D x+H y-w*p*f*h*x*y/180)
    (B 1 0 - B 0 0 ≠ 0) ∧ (B 0 1 - B 0 0 ≠ 0) ∧
    (5/8)*A*(C 1 1-C 1 0-C 0 1+C 0 0)/((B 1 0-B 0 0)*(B 0 1-B 0 0)) = p := by
  let B := fun x y : ℝ => g*τ^4*(u+w*(f*x+h*y)/12)
  let C := fun x y : ℝ => g*τ^6*(D x+H y-w*p*f*h*x*y/180)
  have a : B 1 0-B 0 0 = g*τ^4*w*f/12 := by unfold B; ring
  have b : B 0 1-B 0 0 = g*τ^4*w*h/12 := by unfold B; ring
  have c : C 1 1-C 1 0-C 0 1+C 0 0 = -(g*τ^6*w*p*f*h/180) := by unfold C; ring
  change (B 1 0-B 0 0 ≠ 0) ∧ (B 0 1-B 0 0 ≠ 0) ∧
    (5/8)*(g*τ^2*(-2*w))*(C 1 1-C 1 0-C 0 1+C 0 0)/((B 1 0-B 0 0)*(B 0 1-B 0 0)) = p
  rw [a,b,c]
  constructor
  · exact div_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero hg (pow_ne_zero 4 ht))
      hw.ne') hf.ne') (by norm_num)
  constructor
  · exact div_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero hg (pow_ne_zero 4 ht))
      hw.ne') hh.ne') (by norm_num)
  · field_simp
    ring

end
end Ratio351
#print axioms Ratio351.affine
#print axioms Ratio351.affine_defined
#print axioms Ratio351.cancel
#print axioms Ratio351.scaled
#print axioms Ratio351.power_zero
#print axioms Ratio351.bounded
#print axioms Ratio351.from_limit
#print axioms Ratio351.identify
#print axioms Ratio351.higher_affine
#print axioms Ratio351.tail_limit
#print axioms Ratio351.third_difference
#print axioms Ratio351.identify_higher
#print axioms Ratio351.incidence
#print axioms Ratio351.table
#print axioms Ratio351.mixed
