import Counts

namespace Bridge
open Counts
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

-- One coarse bit, after an independent two-valued choice of sign branch.
def probability (M : E →ₗ[ℂ] E) (x y : E) : ℝ :=
  (1 + (signed M x y 1 - signed M x y (-1))/4)/2

structure Trial (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E] where
  M : E →ₗ[ℂ] E
  sa : ∀ u v, inner ℂ (M u) v = inner ℂ u (M v)
  iso : ∀ u, ‖M u‖ = ‖u‖
  g : E
  inv : M (M g) = g
  x : Bool → E
  y : Bool → E
  con : ∀ i, ‖x i‖ ≤ 1

def bit (t : Trial E) (i : Bool) : ℝ := probability t.M (t.x i) (t.y i)

theorem finite (t : Trial E) (i : Bool) (z : ℂ) :
    |2*bit t i - 1 - z.re| ≤
      ‖t.y i - t.M t.g‖ + ‖inner ℂ (t.x i) t.g - z‖ := by
  have r := reference t.M (t.x i) (t.y i) t.g (t.con i) t.sa t.iso t.inv
  let b := reconstruct (signed t.M (t.x i) (t.y i))
  have f : 2*bit t i - 1 = b.re := by
    unfold bit probability
    dsimp [b,reconstruct]
    ring
  rw [f, ← Complex.sub_re]
  exact (Complex.abs_re_le_norm (b-z)).trans
    ((norm_sub_le_norm_sub_add_norm_sub b (inner ℂ (t.x i) t.g) z).trans
      (add_le_add_left r _))

-- For each tolerance the same sign projection and comparison packet
-- work in both worlds. The field-theoretic proof supplies approximable.
def approximable (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (z : Bool → ℂ) (D : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ t : Trial E,
    |bit t true - bit t false| ≤ D ∧
    (∀ i, ‖t.y i - t.M t.g‖ ≤ ε) ∧
    (∀ i, ‖inner ℂ (t.x i) t.g - z i‖ ≤ ε)

theorem limit {z : Bool → ℂ} {D : ℝ} (h : approximable E z D) :
    (z true).re - (z false).re ≤ 2*D := by
  by_contra! bad
  let ε := ((z true).re - (z false).re - 2*D)/8
  have pe : 0 < ε := by unfold ε; linarith
  obtain ⟨t,dist,miss,shell⟩ := h ε pe
  have tr := abs_le.mp ((finite t true (z true)).trans (add_le_add (miss true) (shell true)))
  have fa := abs_le.mp ((finite t false (z false)).trans (add_le_add (miss false) (shell false)))
  have d := (abs_le.mp dist).2
  unfold ε at tr fa
  linarith

theorem separation {δ D : ℝ}
    (probes : ∀ b : ℝ, b < δ → ∃ z : Bool → ℂ,
      b < (z true).re - (z false).re ∧ approximable E z D) :
    δ/2 ≤ D := by
  by_contra! bad
  obtain ⟨z,gap,trial⟩ := probes (2*D) (by linarith)
  exact (not_lt_of_ge (limit trial)) gap

end
end Bridge

#print axioms Bridge.finite
#print axioms Bridge.limit
#print axioms Bridge.separation
