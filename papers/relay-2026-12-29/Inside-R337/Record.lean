import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Logic.Equiv.Fin.Rotate
import Mathlib.Tactic.Abel

/-!
R337. Reversible registration of a commuting projection.

A pair (x,y) lists the amplitudes at memory labels zero and one.
Its Hilbert pairing is the sum over labels. The ordinary product
norm on Lean pairs is not used. All energy operators below act
identically at every bit and clock label, representing degeneracy.
-/

namespace Record337
noncomputable section
open scoped InnerProductSpace

section Bit

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

def pairing (x y : V × V) : ℂ := ⟪x.1, y.1⟫_ℂ + ⟪x.2, y.2⟫_ℂ

def lift (H : V →ₗ[ℂ] V) (x : V × V) : V × V := (H x.1, H x.2)

/-- The two block rows of (I-P) ⊗ I + P ⊗ X. -/
def write (P : V →ₗ[ℂ] V) : (V × V) →ₗ[ℂ] (V × V) where
  toFun x := (x.1 - P x.1 + P x.2, x.2 - P x.2 + P x.1)
  map_add' x y := by
    apply Prod.ext <;> simp only [Prod.fst_add, Prod.snd_add, map_add] <;> abel
  map_smul' c x := by
    apply Prod.ext <;> simp [smul_add, smul_sub]

variable {P H : V →ₗ[ℂ] V}

theorem blocks (P : V →ₗ[ℂ] V) (x : V × V) :
    write P x = (x.1 - P x.1 + P x.2, x.2 - P x.2 + P x.1) := rfl

theorem twice (hp : ∀ x, P (P x) = P x) (x : V × V) :
    write P (write P x) = x := by
  rw [blocks, blocks]
  apply Prod.ext <;> simp only [map_add, map_sub, hp] <;> abel

def gate (P : V →ₗ[ℂ] V) (hp : ∀ x, P (P x) = P x) : (V × V) ≃ₗ[ℂ] (V × V) where
  toLinearMap := write P
  invFun := write P
  left_inv := twice hp
  right_inv := twice hp

theorem symmetric (hs : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ) (x y : V × V) :
    pairing (write P x) y = pairing x (write P y) := by
  simp only [pairing, blocks, inner_add_left, inner_sub_left, inner_add_right,
    inner_sub_right, hs]
  abel

theorem unitary (hp : ∀ x, P (P x) = P x)
    (hs : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ) (x y : V × V) :
    pairing (write P x) (write P y) = pairing x y := by
  rw [symmetric hs, twice hp]

theorem norm_sq (hp : ∀ x, P (P x) = P x)
    (hs : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ) (x : V × V) :
    ‖(write P x).1‖^2 + ‖(write P x).2‖^2 = ‖x.1‖^2 + ‖x.2‖^2 := by
  have h := congrArg (RCLike.re : ℂ → ℝ) (unitary hp hs x x)
  simpa only [pairing, map_add, inner_self_eq_norm_sq] using h

theorem commute (hc : ∀ x, P (H x) = H (P x)) (x : V × V) :
    write P (lift H x) = lift H (write P x) := by
  simp only [lift, blocks, map_add, map_sub, hc]

theorem energy (hp : ∀ x, P (P x) = P x)
    (hs : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ) (hc : ∀ x, P (H x) = H (P x))
    (x : V × V) :
    pairing (write P x) (lift H (write P x)) = pairing x (lift H x) := by
  rw [← commute hc, unitary hp hs]

theorem fresh (P : V →ₗ[ℂ] V) (x : V) :
    write P (x, 0) = (x - P x, P x) := by simp [blocks]

theorem sector_zero {x : V} (hx : P x = 0) : write P (x, 0) = (x, 0) := by
  simp [fresh, hx]

theorem sector_one {x : V} (hx : P x = x) : write P (x, 0) = (0, x) := by
  simp [fresh, hx]

/-- Ignoring the bit replaces B by (I-P) B (I-P) + P B P. -/
theorem dephase (hs : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ)
    (B : V →ₗ[ℂ] V) (x y : V) :
    pairing (write P (x, 0)) (lift B (write P (y, 0))) =
      ⟪x, B (y - P y) - P (B (y - P y)) + P (B (P y))⟫_ℂ := by
  simp only [pairing, lift, fresh, inner_sub_left, hs, inner_add_right, inner_sub_right]

/-- Commuting observations retain all their matrix elements on a fresh bit. -/
theorem undisturbed (hp : ∀ x, P (P x) = P x)
    (hs : ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ)
    {B : V →ₗ[ℂ] V} (hc : ∀ x, P (B x) = B (P x)) (x y : V) :
    pairing (write P (x, 0)) (lift B (write P (y, 0))) = ⟪x, B y⟫_ℂ := by
  rw [← commute hc, unitary hp hs]
  simp [pairing, lift]

end Bit

section Clock

variable {J W : Type*} [AddCommGroup W] [Module ℂ W]

/-- The same reversible linear operator is used at each tick.
Gate j acts before moving that amplitude to label σ j. -/
def clock (σ : Equiv.Perm J) (G : J → W ≃ₗ[ℂ] W) : (J → W) ≃ₗ[ℂ] (J → W) where
  toFun x j := G (σ.symm j) (x (σ.symm j))
  invFun y j := (G j).symm (y (σ j))
  map_add' x y := by funext j; simp
  map_smul' c x := by funext j; simp
  left_inv x := by funext j; simp
  right_inv y := by funext j; simp

theorem tick (σ : Equiv.Perm J) (G : J → W ≃ₗ[ℂ] W) (x : J → W) (j : J) :
    clock σ G x (σ j) = G j (x j) := by
  change G (σ.symm (σ j)) (x (σ.symm (σ j))) = _
  rw [Equiv.symm_apply_apply]

theorem cyclic {m : ℕ} [NeZero m] (G : Fin m → W ≃ₗ[ℂ] W) (x : Fin m → W)
    (j : Fin m) : clock (finRotate m) G x (j + 1) = G j (x j) := by
  simpa only [finRotate_apply] using tick (finRotate m) G x j

theorem clock_commute (σ : Equiv.Perm J) {G : J → W ≃ₗ[ℂ] W} {H : W → W}
    (hc : ∀ j x, G j (H x) = H (G j x)) (x : J → W) :
    clock σ G (H ∘ x) = H ∘ (clock σ G x) := by
  funext j
  obtain ⟨i, rfl⟩ := σ.surjective j
  rw [Function.comp_apply, tick, tick, Function.comp_apply, hc]

variable [Fintype J]

def total (B : W → W → ℂ) (x y : J → W) : ℂ := ∑ j, B (x j) (y j)

theorem clock_unitary (σ : Equiv.Perm J) {G : J → W ≃ₗ[ℂ] W} {B : W → W → ℂ}
    (hu : ∀ j x y, B (G j x) (G j y) = B x y) (x y : J → W) :
    total B (clock σ G x) (clock σ G y) = total B x y := by
  unfold total
  rw [← Equiv.sum_comp σ (fun j => B (clock σ G x j) (clock σ G y j))]
  simp only [tick, hu]

theorem clock_energy (σ : Equiv.Perm J) {G : J → W ≃ₗ[ℂ] W} {B : W → W → ℂ}
    {H : W → W} (hu : ∀ j x y, B (G j x) (G j y) = B x y)
    (hc : ∀ j x, G j (H x) = H (G j x)) (x : J → W) :
    total B (clock σ G x) (H ∘ (clock σ G x)) = total B x (H ∘ x) := by
  rw [← clock_commute σ hc, clock_unitary σ hu]

end Clock

/-- Each scheduled projection commutes with the energy operator. One
reversible law acts on system, bit and clock. It reuses the same bit,
so a later write need not encounter a freshly prepared memory. -/
theorem autonomous_record {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    {m : ℕ} [NeZero m] (P : Fin m → V →ₗ[ℂ] V) (H : V →ₗ[ℂ] V)
    (hp : ∀ j x, P j (P j x) = P j x)
    (hs : ∀ j x y, ⟪P j x, y⟫_ℂ = ⟪x, P j y⟫_ℂ)
    (hc : ∀ j x, P j (H x) = H (P j x)) :
    ∃ U : (Fin m → V × V) ≃ₗ[ℂ] (Fin m → V × V),
      (∀ x j, U x (j + 1) = write (P j) (x j)) ∧
      (∀ x y, total pairing (U x) (U y) = total pairing x y) ∧
      (∀ x, U (lift H ∘ x) = lift H ∘ U x) ∧
      (∀ x, total pairing (U x) (lift H ∘ U x) = total pairing x (lift H ∘ x)) := by
  let G := fun j => gate (P j) (hp j)
  have hu : ∀ j x y, pairing (G j x) (G j y) = pairing x y :=
    fun j => unitary (hp j) (hs j)
  have hh : ∀ j x, G j (lift H x) = lift H (G j x) := fun j => commute (hc j)
  exact ⟨clock (finRotate m) G, cyclic G, clock_unitary _ hu,
    clock_commute _ hh, clock_energy _ hu hh⟩

end

#print axioms blocks
#print axioms twice
#print axioms symmetric
#print axioms unitary
#print axioms norm_sq
#print axioms commute
#print axioms energy
#print axioms fresh
#print axioms sector_zero
#print axioms sector_one
#print axioms dephase
#print axioms undisturbed
#print axioms tick
#print axioms cyclic
#print axioms clock_commute
#print axioms clock_unitary
#print axioms clock_energy
#print axioms autonomous_record

end Record337
