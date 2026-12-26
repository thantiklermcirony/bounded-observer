import Mathlib.Analysis.Analytic.IsolatedZeros
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Filter Topology

namespace Loop
noncomputable section
variable {R : Type} [NormedRing R]

-- D G = I and H K = I with K H = I, J = G - K.
theorem clear {D G H K J : R} (dg : D*G = 1) (kh : K*H = 1)
    (jump : J = G-K) : D*(1+J*H) = H := by
  rw [jump, sub_mul, kh, add_sub_cancel, ← mul_assoc, dg, one_mul]

-- If A Q = B Q = T and A,T are units, cancellation is legitimate.
theorem cancel {A B Q T : R} (ha : IsUnit A) (ht : IsUnit T)
    (e : A*Q = T) (f : B*Q = T) : A = B := by
  obtain ⟨u,rfl⟩ := ha
  have q : Q = ↑(u⁻¹)*T := by rw [← e, ← mul_assoc, Units.inv_mul, one_mul]
  have hu : IsUnit Q := q.symm ▸ ((u⁻¹).isUnit.mul ht)
  exact hu.mul_right_cancel (e.trans f.symm)

-- T is the old inverse, S the channel integral, C the reflected inverse.
-- The path approaches an open energy from the lower half-plane.
structure Chart (R : Type) [NormedRing R] [NormedAlgebra ℂ R] where
  Ω : Set ℂ
  conn : IsPreconnected Ω
  T : ℂ → R
  S : ℂ → R
  C : ℂ → R
  path : ℕ → ℂ
  track : ∀ n, path n ∈ Ω
  old : R
  minus : R
  plus : R
  adj : R
  t : AnalyticOnNhd ℂ T Ω
  s : AnalyticOnNhd ℂ S Ω
  c : AnalyticOnNhd ℂ C Ω
  lt : Tendsto (fun n => T (path n)) atTop (𝓝 old)
  ls : Tendsto (fun n => S (path n)) atTop (𝓝 minus)
  lc : Tendsto (fun n => C (path n)) atTop (𝓝 adj)

variable [NormedAlgebra ℂ R]

def Reading (D H J : R) : Prop :=
  ∃ G K, D*G = 1 ∧ K*H = 1 ∧ J = G-K

def Compatible (p : Chart R) : Prop :=
  ∃ (J : ℂ → R) (j : R) (u : ℂ), AnalyticOnNhd ℂ J p.Ω ∧ u ∈ p.Ω ∧
    (∃ᶠ z in 𝓝[≠] u, Reading (p.T z-p.S z) (p.C z) (J z)) ∧
    Tendsto (fun n => J (p.path n)) atTop (𝓝 j) ∧
    Reading (p.old-p.plus) p.adj j

def Branch (p : Chart R) : Prop :=
  IsUnit (p.old-p.plus) ∧ IsUnit p.adj ∧ p.plus ≠ p.minus

theorem transport {p : Chart R} {J : ℂ → R} {j : R} {u : ℂ}
    (hj : AnalyticOnNhd ℂ J p.Ω) (hu : u ∈ p.Ω)
    (under : ∃ᶠ z in 𝓝[≠] u, Reading (p.T z-p.S z) (p.C z) (J z))
    (lim : Tendsto (fun n => J (p.path n)) atTop (𝓝 j)) :
    (p.old-p.minus) * (1+j*p.adj) = p.adj := by
  have hf : AnalyticOnNhd ℂ
      (fun z => (p.T z-p.S z)*(1+J z*p.C z)) p.Ω :=
    (p.t.sub p.s).mul (analyticOnNhd_const.add (hj.mul p.c))
  have eq := hf.eqOn_of_preconnected_of_frequently_eq p.c p.conn hu
    (under.mono (by
      rintro z ⟨G,K,d,k,e⟩
      exact clear d k e))
  have h : Tendsto (fun n => (p.T (p.path n) - p.S (p.path n)) *
      (1 + J (p.path n)*p.C (p.path n))) atTop (𝓝 p.adj) :=
    p.lc.congr (fun n => (eq (p.track n)).symm)
  exact tendsto_nhds_unique ((p.lt.sub p.ls).mul (tendsto_const_nhds.add (lim.mul p.lc))) h

theorem same {p : Chart R} (data : Compatible p) (ha : IsUnit (p.old-p.plus))
    (ht : IsUnit p.adj) : p.plus = p.minus := by
  obtain ⟨J,j,u,hj,hu,e,f,G,K,d,k,a⟩ := data
  have eq := cancel ha ht (clear d k a) (transport hj hu e f)
  exact sub_right_inj.mp eq

theorem visible {p : Chart R} (h : Branch p) : ¬ Compatible p :=
  fun hc => h.2.2 (same hc h.1 h.2.1)

variable {V : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable {U : Set V} {g : V → ℝ} {S : Set ℝ}

theorem regular (ho : IsOpen U) (hg : ContinuousOn g U)
    (hd : ContinuousOn (fderiv ℝ g) U) (dense : Dense S)
    (flat : ∀ p ∈ U, g p ∈ S → fderiv ℝ g p = 0) :
    Set.EqOn (fderiv ℝ g) 0 U := by
  intro x hx
  change fderiv ℝ g x = 0
  by_contra bad
  have hu := hd.isOpen_inter_preimage ho (isOpen_ne_fun continuous_id
    (continuous_const (y := (0 : V →L[ℝ] ℝ))))
  obtain ⟨r,hr,sub⟩ := Metric.isOpen_iff.mp hu x ⟨hx,bad⟩
  have image : IsPreconnected (g '' Metric.ball x r) :=
    (convex_ball x r).isPreconnected.image g (hg.mono fun _ hp => (sub hp).1)
  have le {a b : V} (ha : a ∈ Metric.ball x r) (hb : b ∈ Metric.ball x r) :
      g b ≤ g a := by
    by_contra! lt
    obtain ⟨s,hs,l,h⟩ := dense.exists_between lt
    obtain ⟨y,hy,rfl⟩ := image.ordConnected.out
      (Set.mem_image_of_mem g ha) (Set.mem_image_of_mem g hb) ⟨l.le,h.le⟩
    exact (sub hy).2 (flat y (sub hy).1 hs)
  have xx := Metric.mem_ball_self (x := x) hr
  have eq : g =ᶠ[𝓝 x] fun _ => g x := by
    filter_upwards [Metric.ball_mem_nhds x hr] with y hy
    exact le_antisymm (le xx hy) (le hy xx)
  exact bad (eq.fderiv_eq.trans (fderiv_const_apply _))

-- Each transverse point has a genuine branch in its dynamical inverse.
-- For good mass slices the measured jump has one analytic representative.
theorem boundary (ho : IsOpen U) (hc : IsPreconnected U)
    (dg : DifferentiableOn ℝ g U) (hd : ContinuousOn (fderiv ℝ g) U)
    (dense : Dense S) (chart : V → Chart R)
    (dynamics : ∀ p ∈ U, fderiv ℝ g p ≠ 0 → Branch (chart p))
    (spectrum : ∀ p ∈ U, fderiv ℝ g p ≠ 0 → g p ∈ S → Compatible (chart p))
    {x y : V} (hx : x ∈ U) (hy : y ∈ U) : g x = g y := by
  apply ho.is_const_of_fderiv_eq_zero hc dg _ hx hy
  apply regular ho dg.continuousOn hd dense
  intro p hp hs
  by_contra hn
  exact visible (dynamics p hp hn) (spectrum p hp hn hs)

end
end Loop

#print axioms Loop.clear
#print axioms Loop.cancel
#print axioms Loop.transport
#print axioms Loop.same
#print axioms Loop.visible
#print axioms Loop.regular
#print axioms Loop.boundary
