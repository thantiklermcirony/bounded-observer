import Readings

namespace Copies
open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {κ : Type*}

-- The part of the integrated matrix-unit law needed by the observation.
structure Packet (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] (κ : Type*) where
  q : κ → κ → H →L[ℂ] H
  mul : ∀ i j k x, q i j (q j k x) = q i k x
  adj : ∀ i j x y, ⟪q i j x,y⟫_ℂ = ⟪x,q j i y⟫_ℂ

variable (E : Packet H κ)
def sub (a : κ) := LinearMap.range (E.q a a).toLinearMap

noncomputable def transfer (i j : κ) : H →ₗ[ℂ] sub E i :=
  (E.q i j).toLinearMap.codRestrict (sub E i) (fun x =>
    ⟨E.q i j x, E.mul i i j x⟩)

theorem image (i j : κ) (x : H) : (transfer E i j x : H) = E.q i j x := rfl

theorem fixed (i : κ) (x : sub E i) : E.q i i x = (x : H) := by
  obtain ⟨x, y, rfl⟩ := x
  exact E.mul i i i y

theorem rows (i j : κ) (x y : H) :
    ⟪x,E.q j j y⟫_ℂ = ⟪transfer E i j x,transfer E i j y⟫_ℂ := by
  change _ = ⟪E.q i j x,E.q i j y⟫_ℂ
  rw [E.adj, E.mul]

noncomputable def move (i j : κ) : sub E j ≃ₗ[ℂ] sub E i :=
  { (transfer E i j).comp (sub E j).subtype with
    invFun := fun x => transfer E j i x
    left_inv := by
      intro x
      apply Subtype.ext
      exact (E.mul j i j x).trans (fixed E j x)
    right_inv := by
      intro x
      apply Subtype.ext
      exact (E.mul i j i x).trans (fixed E i x) }

theorem same (i j : κ) : Module.finrank ℂ (sub E j) = Module.finrank ℂ (sub E i) :=
  (move E i j).finrank_eq

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
theorem observations (i j : κ) [FiniteDimensional ℂ (sub E i)] (D : H →L[ℂ] H)
    (u : ι → H) (unit : ∀ k, ‖u k‖ ≤ 1)
    (M L : Matrix ι ι ℂ) {e : ℝ} (op : ‖E.q j j-D‖ ≤ e)
    (err : ι → ι → ℝ) (sample : ∀ k l, ‖⟪u k,D (u l)⟫_ℂ - M k l‖ ≤ err k l)
    (pass : RankTest.Pass (L * M) (RankTest.cost L (fun k l => e+err k l))) :
    Fintype.card ι ≤ Module.finrank ℂ (sub E i) :=
  Readings.certify (E.q j j) D (transfer E i j) (rows E i j)
    u unit M L op err sample pass

end Copies

#print axioms Copies.image
#print axioms Copies.fixed
#print axioms Copies.rows
#print axioms Copies.same
#print axioms Copies.observations
