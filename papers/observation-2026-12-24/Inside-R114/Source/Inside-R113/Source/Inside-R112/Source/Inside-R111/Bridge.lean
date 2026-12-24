import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- The spacetime solution and its directed enclosures are written inputs. -/
open MeasureTheory Set
open scoped Interval
namespace BO111

theorem weak_window (a b : ℝ) (k k' k'' f f' f'' : ℝ → ℝ)
    (dk : ∀ t ∈ [[a,b]], HasDerivAt k (k' t) t)
    (dk' : ∀ t ∈ [[a,b]], HasDerivAt k' (k'' t) t)
    (df : ∀ t ∈ [[a,b]], HasDerivAt f (f' t) t)
    (df' : ∀ t ∈ [[a,b]], HasDerivAt f' (f'' t) t)
    (ki : IntervalIntegrable k' volume a b)
    (ki' : IntervalIntegrable k'' volume a b)
    (fi : IntervalIntegrable f' volume a b)
    (fi' : IntervalIntegrable f'' volume a b)
    (ka : k a=0) (kb : k b=0) (k'a : k' a=0) (k'b : k' b=0) :
    (∫ t in a..b, k t * f'' t) = ∫ t in a..b, k'' t * f t := by
  rw [intervalIntegral.integral_mul_deriv_eq_deriv_mul dk df' ki fi',
      intervalIntegral.integral_mul_deriv_eq_deriv_mul dk' df ki' fi]
  simp [ka,kb,k'a,k'b]

theorem volume_rate (A R Rd Bp Bpp k H beam : ℝ) (ha : 0 < A)
    (h : Bpp + R * Bp/A - Rd/(2*A) = k * H + beam/A) :
    R*Bp + A*Bpp - Rd/2 = k*A*H + beam := by
  field_simp at h
  linarith

theorem rescale (A root ell a c Bp R : ℝ)
    (hs : root^2=A) (he : ell ≠ 0) (hc : c ≠ 0) (ht : root ≠ 0) :
    (a*ell*Bp/root - a*ell*R/(2*root^3)) / (c*ell/root^3)
      = a/c*(A*Bp-R/2) := by
  rw [← hs]
  field_simp

theorem second_rate (A root ell a c k H beam : ℝ)
    (ha : a ≠ 0) (hc : c ≠ 0) (he : ell ≠ 0) (ht : root ≠ 0) (hk : k ≠ 0) :
    (a/c*(k*A*H+beam))/(c*ell/root^3) =
    k*(a/c)^2*(A*root^3/(a*ell)*H + beam/k*(root^3/(a*ell))) := by
  field_simp

theorem moments (n d m b slope mean : ℝ) (hd : 0 < d)
    (h : n=d*b*mean+slope*m) : n/d=b*mean+slope*(m/d) := by
  rw [h]
  field_simp

theorem cancel (x y z intercept slope diff : ℝ) (h : y ≠ z) :
    (intercept+slope*y)+(x-y)/(y-z)*((intercept+slope*y)-(intercept+slope*z))
    -(intercept+slope*x-diff) = diff := by
  field_simp [sub_ne_zero.mpr h]
  ring

theorem two_fit (x y u v : ℝ) (h : x ≠ y) :
    ∃ b m : ℝ, u=b+m*x ∧ v=b+m*y := by
  refine ⟨u-(u-v)/(x-y)*x,(u-v)/(x-y),by ring,?_⟩
  field_simp [sub_ne_zero.mpr h]
  ring

theorem propagated (r x y z e : ℝ) (hr : |r| ≤ 7)
    (h1 : |x|≤e) (h2 : |y|≤e) (h3 : |z|≤e) :
    |y + r*(y-z)-x| ≤ 16*e := by
  have hh : |y-z| ≤ 2*e := by linarith [abs_sub y z]
  have hp : |r*(y-z)| ≤ 7*(2*e) := by
    rw [abs_mul]
    exact mul_le_mul hr hh (abs_nonneg _) (by norm_num)
  linarith [abs_add_le y (r*(y-z)),abs_sub (y+r*(y-z)) x]

theorem uniform_phase (gain deficit : ℝ) (g1 : 0.8 ≤ gain) (g2 : gain ≤ 1.2)
    (h1 : 0.0004 ≤ deficit) (h2 : deficit ≤ 0.0011) :
    1.2 ≤ 3750*(gain*deficit) ∧ 3750*(gain*deficit) ≤ 4.95 := by
  have e1:=mul_le_mul g1 h1 (by norm_num) (by linarith)
  have e2:=mul_le_mul g2 h2 (by linarith) (by norm_num)
  constructor <;> linarith

theorem contact (s x t a : ℝ) (hs : s*s=1)
    (pos : x=1.5+s*(t-5)+a) : s*(x-1.5-a)=t-5 := by
  rw [pos]
  linear_combination (t-5)*hs

theorem schedule (T A : ℝ) (early : 4.984 ≤ T) (late : T ≤ 5.09)
    (lo : T ≤ A) (hi : A ≤ 4+1.08*(T-4)) :
    4.98 < A ∧ A < 5.18 := by constructor <;> linarith

theorem invisible (x y dx dy : ℝ) (hx : x=0) (hy : y=0) :
    x*y=0 ∧ dx*y+x*dy=0 := by simp [hx,hy]

theorem speed (eta T L : ℝ) (ht : T ≠ 0) (hl : L ≠ 0)
    (h : eta=T*L^4/4) : 1-eta/(T*L^4)=3/4 := by
  rw [h]
  field_simp
  ring

/- n is the second-weight integral divided by the coupling constant.
   b is a common additive background and h the deficit. -/
theorem recover (n₁ n₂ n₃ d₁ d₂ d₃ m₁ m₂ m₃ g s b h : ℝ)
    (h1 : 0 < d₁) (h2 : 0 < d₂) (h3 : 0 < d₃)
    (c1 : n₁=d₁*g*(b-h)+s*m₁) (c2 : n₂=d₂*g*b+s*m₂) (c3 : n₃=d₃*g*b+s*m₃)
    (sep : m₂/d₂ ≠ m₃/d₃) :
    n₂/d₂ + (m₁/d₁-m₂/d₂)/(m₂/d₂-m₃/d₃)*(n₂/d₂-n₃/d₃)-n₁/d₁ = g*h := by
  rw [moments _ _ _ _ _ _ h1 c1, moments _ _ _ _ _ _ h2 c2,
      moments _ _ _ _ _ _ h3 c3, show g*(b-h)+s*(m₁/d₁)=g*b+s*(m₁/d₁)-g*h by ring]
  exact cancel _ _ _ _ _ _ sep

theorem phase_margin (θ err a : ℝ)
    (stored : 1.2 ≤ θ ∧ θ ≤ 4.95) (e : |err| ≤ 0.07) (t : |a| ≤ 0.03) :
    1.1 ≤ θ+err+a ∧ θ+err+a ≤ 5.05 := by
  rw [abs_le] at e t
  constructor <;> linarith

theorem six_launch (ii ij jj z : ℝ) (h : z=(9*ii+24*ij+16*jj)/25) :
    ij=(25*z-9*ii-16*jj)/24 := by linarith


theorem transverse (signal measurement : ℝ)
    (h : 1/3 ≤ signal ∨ signal=0)
    (e : |measurement-signal|≤0.15) :
    (1/6 < measurement ↔ 1/3 ≤ signal) := by
  rw [abs_le] at e
  rcases h with h|h <;> constructor <;> intro h' <;> linarith

theorem arrival (slow fast : ℝ) (hs : 0.563 < slow) (hf : fast < 0.515) :
    0.048 < slow-fast := by linarith

theorem parameter_error (x y t d : ℝ)
    (h : |x-y|/270 ≤ |t|+2.1*|d|)
    (ht : |t| ≤ 0.001) (hd : |d| ≤ 0.00089) : |x-y| < 0.78 := by
  linarith

theorem launch (p a : ℝ) (h : (3*p)^2=1-3*a^2) :
    p^2+a^2/3=1/9 := by linarith

theorem positive_cone (T L eta : ℝ)
    (ht : 3 ≤ T) (hl : 2 ≤ L) (he : eta ≤ 12) :
    3/4 ≤ 1-eta/(T*L^4) := by
  have h4 : (2:ℝ)^4 ≤ L^4 := pow_le_pow_left₀ (by norm_num) hl _
  have h : (3:ℝ)*2^4 ≤ T*L^4 :=
    mul_le_mul ht h4 (by norm_num) (by linarith)
  have p : 0<T*L^4 := by linarith
  have e : eta/(T*L^4) ≤ 1/4 := by
    rw [div_le_iff₀ p]
    linarith
  linarith

theorem nonlinear_threshold (u correction readout : ℝ)
    (h : 1/3 ≤ u ∨ u=0)
    (hc : |correction| ≤ 1/120) (hr : |readout-(u+correction)| ≤ 0.15) :
    (1/6 < readout ↔ 1/3 ≤ u) := by
  rw [abs_le] at hc hr
  rcases h with h|h <;> constructor <;> intro h' <;> linarith
end BO111

#print axioms BO111.weak_window
#print axioms BO111.volume_rate
#print axioms BO111.rescale
#print axioms BO111.second_rate
#print axioms BO111.moments
#print axioms BO111.cancel
#print axioms BO111.two_fit
#print axioms BO111.propagated
#print axioms BO111.uniform_phase
#print axioms BO111.contact
#print axioms BO111.schedule
#print axioms BO111.invisible
#print axioms BO111.speed
#print axioms BO111.recover
#print axioms BO111.phase_margin
#print axioms BO111.six_launch
#print axioms BO111.transverse
#print axioms BO111.arrival
#print axioms BO111.parameter_error
#print axioms BO111.launch
#print axioms BO111.positive_cone
#print axioms BO111.nonlinear_threshold
