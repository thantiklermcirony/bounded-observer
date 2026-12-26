import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.LinearCombination

namespace Record228
noncomputable section
set_option maxRecDepth 8000
set_option maxHeartbeats 800000

/- Geometric density in a fixed chart. X is the measured shift in wave potential,
   J the volume per label, and C the anisotropic coefficient.
   The true count N in this chart is conserved. -/
structure Fit (x v y w s k N : ℝ) where
  mass : ℝ
  lam : ℝ
  scale : ℝ
  coeff : ℝ
  hl : 0 < lam
  hs : 0 < scale
  wave₁ : (x - mass) * v = lam / scale * N
  wave₂ : (y - mass) * w = lam / scale * N
  shear : s = coeff * k
  normalized : coeff * lam * scale = 1

variable {x v y w s k N : ℝ}

theorem bare_mass (f : Fit x v y w s k N) (h : v ≠ w) :
    f.mass = (x*v-y*w)/(v-w) := by
  apply (eq_div_iff (sub_ne_zero.mpr h)).mpr
  linear_combination f.wave₂ - f.wave₁

theorem occupancy (f : Fit x v y w s k N) (hk : k ≠ 0) :
    s/k * ((x-f.mass)*v) = N/f.scale^2 := by
  have H : s/k = f.coeff := (div_eq_iff hk).mpr f.shear
  rw [H, f.wave₁]
  have hp := f.hs.ne'
  field_simp
  linear_combination N * f.normalized

theorem count_invariant {N' : ℝ} (f : Fit x v y w s k N)
    (g : Fit x v y w s k N') (hv : v ≠ w) (hk : k ≠ 0) :
    N/f.scale^2 = N'/g.scale^2 := by
  rw [← occupancy f hk, ← occupancy g hk, bare_mass f hv, bare_mass g hv]

theorem scale_fixed (f g : Fit x v y w s k N)
    (hv : v ≠ w) (hk : k ≠ 0) (hN : N ≠ 0) :
    f.scale = g.scale := by
  have hf := f.hs
  have hg := g.hs
  have he := count_invariant f g hv hk
  field_simp at he
  nlinarith

theorem shear_is_unique (s k c d : ℝ) (h : k ≠ 0)
    (hc : s = c*k) (hd : s = d*k) : c = d := by
  exact mul_right_cancel₀ h (hc.symm.trans hd)

theorem two_moments (u v w z A B : ℝ)
    (a : A*u+B*v=0) (b : A*w+B*z=0) (r : u*z-v*w ≠ 0) :
    A = 0 ∧ B = 0 := by
  constructor
  · apply mul_right_cancel₀ r
    linear_combination z*a-v*b
  · apply mul_right_cancel₀ r
    linear_combination u*b-w*a
/- The recording Hamiltonian and its derivative in the density variable. -/
theorem balance (w d : ℝ) :
    1/2+w*(1/2-1/2)=1/2 ∧ d*(1/2-1/2)=0 ∧
    (1/2+w*(1-1/2))-(1/2+w*(0-1/2))=w := by
  constructor
  · ring
  constructor <;> ring

theorem two_eigenvalues (w : ℝ) (a : -1 ≤ w) (b : w ≤ 1) :
    0 ≤ 1/2+w*(1-1/2) ∧ 0 ≤ 1/2+w*(0-1/2) := by
  constructor <;> linarith

theorem signed_gate (a b : ℝ) (h : 0 ≤ b) (g : b ≤ a) (e : a ≤ 1) :
    -1 ≤ (6*a-13*b)/7 ∧ (6*a-13*b)/7 ≤ 1 := by
  constructor <;> linarith

/- Equality of two projected shear laws. No division at the initial
   zero of the shear. Only the second interval of attained scalar
   curvatures needs a nonzero shear observation at each value. -/
theorem common_derivative {J : Set ℝ} (op : IsOpen J) (conn : IsPreconnected J)
    (a b d : ℝ → ℝ)
    (ha : ∀ x ∈ J, HasDerivAt a (d x) x)
    (hb : ∀ x ∈ J, HasDerivAt b (d x) x)
    {x y : ℝ} (hx : x ∈ J) (hy : y ∈ J) :
    a x-b x = a y-b y := by
  have zero (u : ℝ) (hu : u ∈ J) : HasDerivAt (a-b) 0 u := by
    have h := (ha u hu).sub (hb u hu)
    rwa [sub_self] at h
  change (a-b) x = (a-b) y
  refine op.is_const_of_fderiv_eq_zero conn
    (fun u hu => (zero u hu).differentiableAt.differentiableWithinAt) ?_ hx hy
  intro u hu
  rw [(zero u hu).hasFDerivAt.fderiv]
  simp

theorem affine_on_observed {I J : Set ℝ}
    (oi : IsOpen I) (ci : IsPreconnected I)
    (oj : IsOpen J) (cj : IsPreconnected J)
    (f q R U D : ℝ → ℝ) (gain slope : ℝ) (ng : gain ≠ 0)
    (scalar : ∀ r ∈ I, HasDerivAt f (q r) r)
    (law : ∀ t ∈ J, HasDerivAt (fun u => gain * q (R u) * U u) (D t) t)
    (record : ∀ t ∈ J, HasDerivAt (fun u => slope * U u) (D t) t)
    (seen : ∀ r ∈ I, ∃ t ∈ J, R t = r ∧ U t ≠ 0)
    {a z : ℝ} (ha : a ∈ I) (hz : z ∈ closure J) (start : U z = 0)
    (cont : ContinuousAt (fun t => gain * q (R t) * U t - slope * U t) z) :
    ∃ c : ℝ, ∀ r ∈ I, f r = (slope/gain)*r + c := by
  have h (r : ℝ) (hr : r ∈ I) : q r = slope/gain := by
    obtain ⟨t,ht,e,nu⟩ := seen r hr
    have : (nhdsWithin z J).NeBot := mem_closure_iff_nhdsWithin_neBot.mp hz
    have k : gain * q (R z) * U z - slope * U z ∈
        ({gain * q (R t) * U t - slope * U t} : Set ℝ) := by
      refine isClosed_singleton.mem_of_tendsto (b := nhdsWithin z J) cont.continuousWithinAt ?_
      filter_upwards [self_mem_nhdsWithin] with x hx
      exact common_derivative oj cj _ _ D law record hx ht
    rw [Set.mem_singleton_iff,e,start,mul_zero,mul_zero,sub_self] at k
    apply (eq_div_iff ng).mpr
    rw [mul_comm]
    exact mul_right_cancel₀ nu (sub_eq_zero.mp k.symm)
  refine ⟨f a-(slope/gain)*a,?_⟩
  intro r hr
  have e := common_derivative oi ci f (fun x => slope/gain*x) (fun _ => slope/gain)
    (fun x hx => h x hx ▸ scalar x hx)
    (fun x _ => by simpa using (hasDerivAt_id' x).const_mul (slope/gain)) hr ha
  linarith

/- z n is the probability of zero dark outcomes, m n of at most one.
   These recurrences are the only statistical inputs. The individual
   probabilities may differ from tag to tag. -/
structure Trials where
  p : ℕ → ℝ
  z : ℕ → ℝ
  m : ℕ → ℝ
  hp : ∀ n, 0 ≤ p n ∧ p n ≤ 1
  z0 : z 0 = 1
  m0 : m 0 = 1
  zero : ∀ n, z (n+1) = (1-p n)*z n
  one : ∀ n, m (n+1) = (1-p n)*m n + p n*z n

theorem no_dark_lower (t : Trials) (r : ℝ) (hp : ∀ i, t.p i ≤ r)
    (n : ℕ) : 1 - n*r ≤ t.z n := by
  induction n with
  | zero => simp [t.z0]
  | succ n ih =>
    rw [t.zero]
    push_cast
    have hp₀ := (t.hp n).1
    have hr := le_trans hp₀ (hp n)
    have h := mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr (t.hp n).2)
    have ha : 0 ≤ t.p n * (n:ℝ) * r := by positivity
    linarith [hp n]

theorem two_dark_upper (t : Trials) (r : ℝ) (hp : ∀ i, t.p i ≤ r)
    (n : ℕ) : 1 - t.m n ≤ n*(n-1)*r^2/2 := by
  induction n with
  | zero => simp [t.m0]
  | succ n ih =>
    rw [t.one]
    push_cast
    have hp₀ := (t.hp n).1
    have hr := le_trans hp₀ (hp n)
    have h := mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr (t.hp n).2)
    have k := mul_le_mul_of_nonneg_left (no_dark_lower t r hp n) hp₀
    have j := mul_le_mul_of_nonneg_right (hp n) (show 0 ≤ (n:ℝ)*r by positivity)
    have ha : 0 ≤ t.p n * n * ((n:ℝ)-1) * r^2 := by
      cases n with
      | zero => simp
      | succ n => push_cast; rw [add_sub_cancel_right]; positivity
    linarith

theorem miss_upper (t : Trials) {r : ℝ} (hr : 0 ≤ r) (hp : ∀ i, r ≤ t.p i)
    (n : ℕ) :
    t.z (n+1) ≤ (1-r)^(n+1) ∧ t.m (n+1) ≤ (1-r)^n*(1+n*r) := by
  induction n with
  | zero =>
    rw [t.zero,t.one,t.z0,t.m0]
    simp
    linarith [hp 0]
  | succ n ih =>
    rw [t.zero,t.one]
    have b := (t.hp (n+1)).1
    have d := sub_nonneg.mpr (t.hp (n+1)).2
    have c := sub_nonneg.mpr (le_trans (hp (n+1)) (t.hp (n+1)).2)
    constructor
    · refine (mul_le_mul_of_nonneg_left ih.1 d).trans ?_
      rw [pow_succ (1-r) (n+1),mul_comm]
      exact mul_le_mul_of_nonneg_left (sub_le_sub_left (hp _) _) (by positivity)
    · have h := mul_le_mul_of_nonneg_left ih.2 d
      have k := mul_le_mul_of_nonneg_left ih.1 b
      have e := mul_le_mul_of_nonneg_right (hp (n+1))
        (show 0 ≤ (1-r)^n * ((n:ℝ)+1)*r by positivity)
      rw [pow_succ] at k ⊢
      push_cast
      linarith

theorem false_alarm (t : Trials) (hp : ∀ i, t.p i ≤ 1/10000) :
    1-t.m 768 < 3/1000 := by
  refine lt_of_le_of_lt (two_dark_upper t (1/10000) hp 768) ?_
  norm_num

theorem missed_signal (t : Trials) (hp : ∀ i, 899/100000 ≤ t.p i) :
    t.m 768 < 78/10000 := by
  refine lt_of_le_of_lt (miss_upper t (by norm_num : (0:ℝ) ≤ 899/100000) hp 767).2 ?_
  rw [show 767 = 32*23+31 from rfl,pow_add,pow_mul]
  norm_num

end

#print axioms bare_mass
#print axioms occupancy
#print axioms count_invariant
#print axioms scale_fixed
#print axioms shear_is_unique
#print axioms two_moments
#print axioms balance
#print axioms two_eigenvalues
#print axioms signed_gate
#print axioms common_derivative
#print axioms affine_on_observed
#print axioms no_dark_lower
#print axioms two_dark_upper
#print axioms miss_upper
#print axioms false_alarm
#print axioms missed_signal
end Record228
