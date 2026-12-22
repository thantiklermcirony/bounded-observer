import Mathlib
open Topology Filter
namespace Transport

/-- A running rate is needed only locally and may be chosen anew at each point. -/
theorem propagate {X : Type*} [TopologicalSpace X] [PreconnectedSpace X]
    (flux : X → ℝ) (hcont : Continuous flux) (start : X) (hzero : flux start = 0)
    (run : ∀ x, ∃ weight : X → ℝ, ∀ᶠ y in 𝓝 x, 0 < weight y ∧
        weight y * flux y = weight x * flux x) (z : X) : flux z = 0 := by
  let s := {x | flux x = 0}
  have hc : IsClosed s := isClosed_eq hcont continuous_const
  have ho : IsOpen s := by
    apply isOpen_iff_mem_nhds.mpr
    intro x hx
    change flux x = 0 at hx
    obtain ⟨w, hw⟩ := run x
    show ∀ᶠ y in 𝓝 x, flux y = 0
    filter_upwards [hw] with y hy
    have a := hy.2
    rw [hx, mul_zero] at a
    exact (mul_eq_zero.mp a).resolve_left hy.1.ne'
  have h : IsClopen s := ⟨hc, ho⟩
  have hs := h.eq_univ ⟨start,hzero⟩
  change z ∈ s
  rw [hs]
  trivial

theorem probe (u v w x : ℝ) (h : u*w^2 = v*x^2) (hy : v = 0) (hw : w ≠ 0) :
    u = 0 := by
  rw [hy,zero_mul] at h
  exact (mul_eq_zero.mp h).resolve_right (pow_ne_zero 2 hw)

theorem counterexample (q W a : ℝ) (ha : a > 0) (hW : W > 0) :
    (q+a*W)*(1+a*(q+a*W))-q > 0 := by
  have e : (q+a*W)*(1+a*(q+a*W))-q = a*(W+(q+a*W)^2) := by ring
  rw [e]
  positivity

theorem zeroJet (N L dN divL : ℝ) (hN : N ≠ 0) (hl : L = 0)
    (hp : 2*L*dN + N*divL = 0) : divL = 0 := by
  rw [hl,mul_zero,zero_mul,zero_add] at hp
  exact (mul_eq_zero.mp hp).resolve_left hN

#print axioms propagate
#print axioms probe
#print axioms counterexample
#print axioms zeroJet
end Transport
