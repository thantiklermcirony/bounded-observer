import Slice
open Filter Topology
noncomputable section
namespace Material
variable {I V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

theorem zeroRate {n : ℝ → ℝ} {r : ℝ}
    (d : HasDerivAt n r 0)
    (fixed : ∀ᶠ t in 𝓝 (0:ℝ), n t = 1) : r = 0 := by
  have h := (hasDerivAt_const (0:ℝ) (1:ℝ)).congr_of_eventuallyEq fixed
  exact d.unique h

theorem gradient (n m b x r : ℝ → ℝ) (u w v k g z : ℝ)
    (dn : HasDerivAt n u 0) (dm : HasDerivAt m w 0)
    (db : HasDerivAt b v 0) (dx : HasDerivAt x k 0)
    (dr : HasDerivAt r g 0)
    (base : ∀ᶠ t in 𝓝 (0:ℝ), n t * b t = 1)
    (modified : ∀ᶠ t in 𝓝 (0:ℝ), m t * (b t + x t * r t) = 1)
    (origin : x 0 = 0) (response : r 0 ≠ 0)
    (c : 2*u + n 0*z = 0) (d : 2*w + m 0*z = 0) : k = 0 := by
  have j := zeroRate (dn.mul db) base
  have l := zeroRate (dm.mul (db.add (dx.mul dr))) modified
  have f := base.self_of_nhds
  have h := modified.self_of_nhds
  rw [origin,zero_mul,add_zero] at h
  have nz : n 0 ≠ 0 := by intro e; rw [e,zero_mul] at f; exact zero_ne_one f
  have bz : b 0 ≠ 0 := by intro e; rw [e,mul_zero] at f; exact zero_ne_one f
  have p : m 0 = n 0 := mul_right_cancel₀ bz (h.trans f.symm)
  rw [p] at d
  have q : w = u := by linarith
  change w * (b 0 + x 0 * r 0) + m 0 * (v + (k*r 0+x 0*g)) = 0 at l
  rw [origin,q,p] at l
  have r0 : n 0 * (k * r 0) = 0 := by linarith
  exact (mul_eq_zero.mp ((mul_eq_zero.mp r0).resolve_left nz)).resolve_right response

theorem four (J : V) (B : I → V →L[ℝ] ℝ)
    (span : ∀ v, (∀ i, B i v = 0) → v = 0)
    (n b : ℝ → ℝ) (m x r : I → ℝ → ℝ)
    (u v z : ℝ) (w g : I → ℝ)
    (dn : HasDerivAt n u 0) (db : HasDerivAt b v 0)
    (dm : ∀ i, HasDerivAt (m i) (w i) 0)
    (dx : ∀ i, HasDerivAt (x i) (B i J) 0)
    (dr : ∀ i, HasDerivAt (r i) (g i) 0)
    (base : ∀ᶠ t in 𝓝 (0:ℝ), n t * b t = 1)
    (modif : ∀ i, ∀ᶠ t in 𝓝 (0:ℝ), m i t * (b t + x i t * r i t) = 1)
    (origin : ∀ i, x i 0 = 0) (response : ∀ i, r i 0 ≠ 0)
    (c : 2*u + n 0*z = 0) (d : ∀ i, 2*w i + m i 0*z = 0) : J = 0 := by
  apply span
  intro i
  exact gradient n (m i) b (x i) (r i) u (w i) v (B i J) (g i) z
    dn (dm i) db (dx i) (dr i) base (modif i) (origin i) (response i) c (d i)

end Material
#print axioms Material.zeroRate
#print axioms Material.gradient
#print axioms Material.four
