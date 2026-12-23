import Mathlib

/-!
R50Light. Local Maxwell algebra in conformal coordinates.
E_i = F_{0i}, B = curl A and signature (-,+,+,+). The tensor below
uses the lowered component T_{0i} = (E × B)_i. The contravariant
energy flux has the opposite sign. The six contributions are independent
Maxwell fields, so we sum their stresses. Metric scale factors are omitted.
-/

namespace R50Light
noncomputable section

@[ext] structure V where
  x : ℝ
  y : ℝ
  z : ℝ

def V.rot (v : V) : V := ⟨v.z, v.x, v.y⟩
def V.plus (v w : V) : V := ⟨v.x + w.x, v.y + w.y, v.z + w.z⟩
def V.dot (v w : V) : ℝ := v.x*w.x + v.y*w.y + v.z*w.z
def V.cross (v w : V) : V :=
  ⟨v.y*w.z-v.z*w.y, v.z*w.x-v.x*w.z, v.x*w.y-v.y*w.x⟩

/-- The off-diagonal entries are ordered yz, zx, xy. -/
@[ext] structure Stress where
  energy : ℝ
  mixed : V
  pressure : V
  shear : V

def Stress.rot (t : Stress) : Stress :=
  ⟨t.energy, t.mixed.rot, t.pressure.rot, t.shear.rot⟩

def Stress.plus (t u : Stress) : Stress :=
  ⟨t.energy+u.energy, t.mixed.plus u.mixed, t.pressure.plus u.pressure,
    t.shear.plus u.shear⟩

def density (E B : V) : ℝ := (E.dot E + B.dot B)/2

def tensor (E B : V) : Stress :=
  ⟨density E B, E.cross B,
    ⟨density E B-E.x^2-B.x^2, density E B-E.y^2-B.y^2, density E B-E.z^2-B.z^2⟩,
    ⟨-E.y*E.z-B.y*B.z, -E.z*E.x-B.z*B.x, -E.x*E.y-B.x*B.y⟩⟩

theorem cycle_axes (E B : V) : tensor E.rot B.rot = (tensor E B).rot := by
  have h : density E.rot B.rot = density E B := by
    simp only [density, V.dot, V.rot]
    ring
  unfold tensor
  rw [h]
  rfl

abbrev Pol := ℝ × ℝ
def power (p : Pol) : ℝ := p.1^2+p.2^2
def electric (p : Pol) : V := ⟨0,p.1,p.2⟩
def magnetic (ε : ℝ) (p : Pol) : V := ⟨0,-ε*p.2,ε*p.1⟩
def beam (ε : ℝ) (p : Pol) : Stress := tensor (electric p) (magnetic ε p)

theorem null_invariants (ε : ℝ) (p : Pol) (he : ε^2 = 1) :
    (electric p).dot (electric p) = power p ∧
    (magnetic ε p).dot (magnetic ε p) = power p ∧
    (electric p).dot (magnetic ε p) = 0 := by
  rcases sq_eq_one_iff.mp he with h | h <;> subst ε <;>
    simp only [V.dot, electric, magnetic, power] <;> constructor
  all_goals first | ring1 | constructor <;> ring

/-- Null radiation along the x axis. All transverse stresses vanish. -/
theorem beam_stress (ε : ℝ) (p : Pol) (he : ε^2 = 1) :
    beam ε p =
    ⟨power p, ⟨ε*power p,0,0⟩, ⟨power p,0,0⟩, ⟨0,0,0⟩⟩ := by
  obtain ⟨hE,hB,_⟩ := null_invariants ε p he
  have hρ : density (electric p) (magnetic ε p) = power p := by
    unfold density
    rw [hE,hB]
    ring
  unfold beam tensor
  rw [hρ]
  ext <;> simp [V.cross, electric, magnetic, power, mul_pow, he]
  all_goals rcases sq_eq_one_iff.mp he with h | h <;> subst ε <;> ring

def pair (p q : Pol) : Stress := (beam 1 p).plus (beam (-1) q)

/-- Opposite beams can have unrelated polarization angles. -/
theorem balance (p q : Pol) (a : ℝ) (hp : power p = a) (hq : power q = a) :
    pair p q = ⟨2*a, ⟨0,0,0⟩, ⟨2*a,0,0⟩, ⟨0,0,0⟩⟩ := by
  unfold pair
  rw [beam_stress 1 p (by norm_num), beam_stress (-1) q (by norm_num), hp, hq]
  ext <;> simp [Stress.plus, V.plus] <;> ring

/-- Pointwise isotropy, with pressure equal to one third of the energy. -/
theorem six_fields (p q r t u v : Pol) (a : ℝ)
    (hp : power p = a) (hq : power q = a) (hr : power r = a)
    (ht : power t = a) (hu : power u = a) (hv : power v = a) :
    ((pair p q).plus (pair r t).rot).plus (pair u v).rot.rot =
    ⟨6*a, ⟨0,0,0⟩, ⟨2*a,2*a,2*a⟩, ⟨0,0,0⟩⟩ := by
  rw [balance p q a hp hq, balance r t a hr ht, balance u v a hu hv]
  ext <;> simp [Stress.plus, Stress.rot, V.plus, V.rot]
  ring

/-- The four transverse Maxwell equations for dependence on s,x only.
The two longitudinal components vanish identically for our beams. -/
def transverse (Ey Ez By Bz : ℝ → ℝ → ℝ) (s x : ℝ) : Prop :=
  deriv (fun u => Ey u x) s = deriv (Bz s) x ∧
  deriv (fun u => Ez u x) s = -deriv (By s) x ∧
  deriv (fun u => By u x) s = -deriv (Ez s) x ∧
  deriv (fun u => Bz u x) s = deriv (Ey s) x

theorem travelling_profile (y z : ℝ → ℝ) (ε s x : ℝ) (he : ε^2 = 1)
    (hy : DifferentiableAt ℝ y (s+ε*x)) (hz : DifferentiableAt ℝ z (s+ε*x)) :
    transverse (fun u r => y (u+ε*r)) (fun u r => z (u+ε*r))
      (fun u r => -ε*z (u+ε*r)) (fun u r => ε*y (u+ε*r)) s x := by
  have hs := (hasDerivAt_id' s).add_const (ε*x)
  have hx := ((hasDerivAt_id' x).const_mul ε).const_add s
  have ys := hy.hasDerivAt.comp s hs
  have zs := hz.hasDerivAt.comp s hs
  have yx := hy.hasDerivAt.comp x hx
  have zx := hz.hasDerivAt.comp x hx
  unfold transverse
  simp only [Function.comp_def] at ys zs yx zx
  rw [ys.deriv, (yx.const_mul ε).deriv, zs.deriv, (zx.const_mul (-ε)).deriv,
    (zs.const_mul (-ε)).deriv, zx.deriv, (ys.const_mul ε).deriv, yx.deriv]
  rcases sq_eq_one_iff.mp he with h | h <;> subst ε <;> simp

/-- In a real curl eigenmode the skew part contributes no power.
j is the source in the electric equation. -/
theorem mode_work (E B : ℝ → ℝ) (s k j : ℝ)
    (he : HasDerivAt E (-k*B s+j) s) (hb : HasDerivAt B (k*E s) s) :
    HasDerivAt (fun t => (E t ^ 2 + B t ^ 2)/2) (E s*j) s := by
  convert ((he.pow 2).add (hb.pow 2)).div_const 2 using 1
  ring

/-- Both propagation senses, full aperture and both time windows. -/
theorem phase_windows (ε R x s : ℝ) (he : ε^2 = 1) (hR : R ≤ 1/2)
    (hx : |x| ≤ R) :
    (s ∈ Set.Icc 0 (3*R/5) → s+ε*x ∈ Set.Icc (-(1/2)) (4/5)) ∧
    (s ∈ Set.Icc (13/5-3*R/5) (13/5) → s+ε*x ∈ Set.Icc (9/5) (31/10)) := by
  have hab : |ε*x| ≤ R := by
    rcases sq_eq_one_iff.mp he with h | h <;> simpa [h] using hx
  obtain ⟨hl,hu⟩ := abs_le.mp hab
  constructor <;> rintro ⟨ha,hb⟩ <;> constructor <;> linarith

theorem mean_gain (b : ℝ) (hb : 1 ≤ b) (ht : b ≤ 126/100) : 950 < 1200/b := by
  rw [lt_div_iff₀ (by linarith : 0 < b)]
  linarith

/-- A sign-coded plateau in the incident field survives the gain factor. -/
theorem plateau_read (d R b a : ℝ) (hd : d^2 = 1) (hR : 0 < R)
    (hb : 1 ≤ b) (ht : b ≤ 126/100) (ha : a = d * (1200/R^2)) :
    950/R^2 < d * (a/b) := by
  have H := div_lt_div_of_pos_right (mean_gain b hb ht) (sq_pos_of_pos hR)
  rw [ha, ← mul_div_assoc, ← mul_assoc, ← sq, hd, one_mul, div_right_comm]
  exact H

/-- The two signs may be chosen separately. The result concerns conditional means
in the specified plateaus, without any stochastic or digitization assumptions. -/
theorem two_labels (Y : ℝ → ℝ) (ε R x s t b c d e : ℝ)
    (he : ε^2 = 1) (hR : 0 < R) (hR' : R ≤ 1/2) (hx : |x| ≤ R)
    (hs : s ∈ Set.Icc 0 (3*R/5)) (ht : t ∈ Set.Icc (13/5-3*R/5) (13/5))
    (hb : b ∈ Set.Icc 1 (126/100)) (hc : c ∈ Set.Icc 1 (126/100))
    (hd : d^2 = 1) (hf : e^2 = 1)
    (h₁ : ∀ u ∈ Set.Icc (-(1/2)) (4/5), Y u = d*(1200/R^2))
    (h₂ : ∀ u ∈ Set.Icc (9/5) (31/10), Y u = e*(1200/R^2)) :
    950/R^2 < d * (Y (s+ε*x)/b) ∧ 950/R^2 < e * (Y (t+ε*x)/c) := by
  exact ⟨plateau_read d R b _ hd hR hb.1 hb.2 (h₁ _ ((phase_windows ε R x s he hR' hx).1 hs)),
    plateau_read e R c _ hf hR hc.1 hc.2 (h₂ _ ((phase_windows ε R x t he hR' hx).2 ht))⟩

end
end R50Light

#print axioms R50Light.cycle_axes
#print axioms R50Light.null_invariants
#print axioms R50Light.beam_stress
#print axioms R50Light.balance
#print axioms R50Light.six_fields
#print axioms R50Light.travelling_profile
#print axioms R50Light.mode_work
#print axioms R50Light.phase_windows
#print axioms R50Light.mean_gain
#print axioms R50Light.plateau_read
#print axioms R50Light.two_labels
