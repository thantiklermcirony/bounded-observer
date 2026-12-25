import Routes
open Routes Filter Set
open scoped Topology
noncomputable section
namespace Phase
set_option maxHeartbeats 1400000

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

theorem first (p : ℝ → Cov V) (energy clock : ℝ → ℝ)
    (q : Cov V) (u v : V)
    (dp : HasDerivAt p q 0) (de : HasDerivAt energy (q v) 0)
    (dg : HasDerivAt clock 0 0)
    (law : ∀ᶠ s in 𝓝 (0:ℝ), energy s = clock s + s * p s u) :
    q v = p 0 u := by
  have du := dp.clm_apply (hasDerivAt_const (0:ℝ) u)
  have dh := dg.add ((hasDerivAt_id' (0:ℝ)).mul du)
  simpa using de.unique (dh.congr_of_eventuallyEq law)

theorem second (p dp : ℝ → Cov V) (v : ℝ → V) (tick : ℝ → ℝ)
    (r : Cov V) (w u : V) (a : ℝ)
    (p1 : HasDerivAt p (dp 0) 0) (p2 : HasDerivAt dp r 0)
    (dv : HasDerivAt v w 0) (dt : HasDerivAt tick a 0)
    (law : ∀ᶠ s in 𝓝 (0:ℝ), dp s (v s) = tick s + p s u + s * dp s u) :
    r (v 0) + dp 0 w = a + 2 * dp 0 u := by
  have du := hasDerivAt_const (0:ℝ) u
  have dh := (dt.add (p1.clm_apply du)).add
    ((hasDerivAt_id' (0:ℝ)).mul (p2.clm_apply du))
  have e := (p2.clm_apply dv).unique (dh.congr_of_eventuallyEq law)
  simp only [map_zero, zero_mul, one_mul, add_zero] at e
  linarith

theorem support (p dp : ℝ → Cov V) (z dz : ℝ → V)
    (q : Cov V) (w : V)
    (p1 : HasDerivAt p (dp 0) 0) (p2 : HasDerivAt dp q 0)
    (z1 : HasDerivAt z (dz 0) 0) (z2 : HasDerivAt dz w 0)
    (still : dz 0 = 0)
    (flat : HasDerivAt (fun s => dp s (z s) + p s (dz s)) 0 0) :
    q (z 0) + p 0 w = 0 := by
  simpa only [still, map_zero, add_zero, zero_add] using
    ((p2.clm_apply z1).add (p1.clm_apply z2)).unique flat

variable {R : Type*} [AddCommGroup R] [Module ℝ R]
variable (D : Bench V R)

-- Each Ray carries the measured jet of an on-shell transverse ray.
structure Ray (ω a c : ℝ) (u : V) where
  leg : R
  deriv₁ : Cov V
  deriv₂ : Cov V
  H : Cov V →ₗ[ℝ] V
  beta : ℝ
  transverse : D.slope leg u = 0
  tangentTest : tangent D (D.travel leg) H
  slope₁ : deriv₁ (D.travel leg) = D.slope leg u
  slope₂ : deriv₂ (D.travel leg) + deriv₁ (H deriv₁) = -ω*a + 2*deriv₁ u
  direction : H deriv₁ = u + beta • D.travel leg
  readout : deriv₂ (D.travel leg) + c = 0

theorem response (h : nullTest D) {ω a c : ℝ} {u : V} (r : Ray D ω a c u) :
    calibrate D u u - ω*a + c = 0 := by
  have perp := r.slope₁.trans r.transverse
  have e := along D h _ _ r.tangentTest r.deriv₁ perp
  rw [r.direction, map_add, map_smul, recover D h] at e
  have f := congrArg (fun p : Cov V => p u) e
  change calibrate D u u + r.beta • D.slope r.leg u = r.deriv₁ u at f
  rw [r.transverse, smul_zero, add_zero] at f
  have b := r.slope₂
  rw [r.direction, map_add, map_smul, perp, smul_zero, add_zero] at b
  linarith [r.readout]

def pairTest (ω : ℝ) (G : Form V) : Prop := ∀ u : V, u ≠ 0 →
  ∃ c l : ℝ, l^2 ≠ 1 ∧ Nonempty (Ray D ω (G u u) c u) ∧
    Nonempty (Ray D ω (G u u) (l^2*c) u)

variable {ω : ℝ} {G : Form V}

theorem diagonal (h : nullTest D) (test : pairTest D ω G) (u : V) :
    calibrate D u u = ω * G u u := by
  by_cases hz : u = 0
  · simp [hz]
  obtain ⟨c,l,hl,⟨r⟩,⟨s⟩⟩ := test u hz
  have e := response D h r
  have z : (l^2-1)*c = 0 := by linarith [response D h s]
  have g := (mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr hl)
  linarith

theorem factor (h : nullTest D) (a : probe D)
    (test : pairTest D ω G) (sym : ∀ y z, G y z = G z y) (v w : V) :
    calibrate D v w = ω * G v w := by
  have e := diagonal D h test (v+w)
  rw [map_add (calibrate D), map_add G] at e
  change calibrate D v (v+w) + calibrate D w (v+w) =
    ω * (G v (v+w) + G w (v+w)) at e
  rw [map_add, map_add, map_add, map_add, symmetric D h a w v, sym w v] at e
  rw [diagonal D h test v, diagonal D h test w] at e
  linarith

theorem carrier (h : nullTest D) (a : probe D)
    (test : pairTest D ω G) (sym : ∀ y z, G y z = G z y) (x : R) :
    D.slope x = ω • G (D.travel x) := by
  rw [← recover D h]
  ext w
  exact factor D h a test sym _ _

end Phase
#print axioms Phase.first
#print axioms Phase.second
#print axioms Phase.support
#print axioms Phase.response
#print axioms Phase.diagonal
#print axioms Phase.factor
#print axioms Phase.carrier
