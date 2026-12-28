import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith

/-!
R340. A record shared through one encoding.

One injective encoding is used for both readers. The Hilbert-space
step uses the compression of one effect at a time. Only marginal
covariance for the tested effects enters. There is no assumed joint
action intertwining the encoding itself.
-/

namespace Sharing340
noncomputable section

section Functions

variable {H K : Type*}

def records (J : H → K) (P : H → H) (M : K → K) : Prop :=
  ∀ x, M (J x) = J (P x)

theorem compose {J : H → K} {P Q : H → H} {M N : K → K}
    (hp : records J P M) (hq : records J Q N) :
    records J (P ∘ Q) (M ∘ N) := by
  intro x
  rw [Function.comp_apply, hq, hp, Function.comp_apply]

/-- It suffices that the two readouts commute on the encoded vectors. -/
theorem shared {J : H → K} {P Q : H → H} {M N : K → K}
    (hj : Function.Injective J) (hp : records J P M) (hq : records J Q N)
    (hc : ∀ x, M (N (J x)) = N (M (J x))) :
    Function.Commute P Q := by
  intro x
  apply hj
  exact (compose hp hq x).symm.trans ((hc x).trans (compose hq hp x))

end Functions

open scoped InnerProductSpace

variable {H K : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [NormedAddCommGroup K] [InnerProductSpace ℂ K]

/-- The compression of a perfect binary readout in matrix elements. -/
def reads (J : H →ₗᵢ[ℂ] K) (P : H →ₗ[ℂ] H) (M : K →ₗ[ℂ] K) : Prop :=
  ∀ x y, ⟪J x, M (J y)⟫_ℂ = ⟪x, P y⟫_ℂ

/-- The quadratic estimate supplied by an effect with M² ≤ M. -/
def effectBound (M : K →ₗ[ℂ] K) : Prop :=
  ∀ z, ‖M z‖^2 ≤ RCLike.re ⟪z, M z⟫_ℂ

def sharp (P : H →ₗ[ℂ] H) : Prop :=
  (∀ x, P (P x) = P x) ∧ ∀ x y, ⟪P x, y⟫_ℂ = ⟪x, P y⟫_ℂ

def rotate (U : H ≃ₗᵢ[ℂ] H) (P : H →ₗ[ℂ] H) (x : H) : H :=
  U (P (U.symm x))

/-- For an input change U, the rotated decoder N has the same marginal
matrix elements on rotated inputs as the original decoder M. -/
def covariant (J : H →ₗᵢ[ℂ] K) (U : H ≃ₗᵢ[ℂ] H) (M N : K →ₗ[ℂ] K) : Prop :=
  ∀ x y, ⟪J (U x), N (J (U y))⟫_ℂ = ⟪J x, M (J y)⟫_ℂ

variable {J : H →ₗᵢ[ℂ] K} {P Q : H →ₗ[ℂ] H} {M N : K →ₗ[ℂ] K}

/-- A perfect effect on a sharp question automatically intertwines. -/
theorem intertwines (hp : sharp P) (hm : effectBound M) (hr : reads J P M) :
    records J P M := by
  intro x
  have h := hm (J x)
  have hi : ⟪x, P x⟫_ℂ = ⟪P x, P x⟫_ℂ := by rw [hp.2, hp.1]
  rw [hr, hi, inner_self_eq_norm_sq] at h
  have hz : ‖J (P x) - M (J x)‖^2 = 0 := by
    apply le_antisymm _ (sq_nonneg _)
    rw [@norm_sub_sq ℂ, J.norm_map, hr, inner_self_eq_norm_sq]
    linarith
  exact (sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hz))).symm

theorem rotate_sharp (hp : sharp P) (U : H ≃ₗᵢ[ℂ] H) :
    (∀ x, rotate U P (rotate U P x) = rotate U P x) ∧
    ∀ x y, ⟪rotate U P x, y⟫_ℂ = ⟪x, rotate U P y⟫_ℂ := by
  constructor
  · intro x
    simp [rotate, hp.1]
  · intro x y
    obtain ⟨a, rfl⟩ := U.surjective x
    obtain ⟨b, rfl⟩ := U.surjective y
    simp [rotate, U.inner_map_map, hp.2]

theorem orbit_record {U : H ≃ₗᵢ[ℂ] H} (hp : sharp P) (hr : reads J P M)
    (hc : covariant J U M N) (hn : effectBound N) :
    records J (rotate U P) N := by
  let R := U.toLinearEquiv.toLinearMap.comp (P.comp U.symm.toLinearEquiv.toLinearMap)
  have hs : sharp R := rotate_sharp hp U
  have ht : reads J R N := by
    intro x y
    obtain ⟨a, rfl⟩ := U.surjective x
    obtain ⟨b, rfl⟩ := U.surjective y
    change _ = ⟪U a, rotate U P (U b)⟫_ℂ
    rw [hc, hr, rotate, U.symm_apply_apply, U.inner_map_map]
  exact intertwines hs hn ht

/-- Use the left reader at word w and the right reader at word v.
The seed questions may coincide. The index types can describe any
two collections of words, including complete command groups. -/
theorem orbit_commutes {I L : Type*}
    (U : I → H ≃ₗᵢ[ℂ] H) (W : L → H ≃ₗᵢ[ℂ] H)
    (left : I → K →ₗ[ℂ] K) (right : L → K →ₗ[ℂ] K)
    (hp : sharp P) (hq : sharp Q) (hr : reads J P M) (hs : reads J Q N)
    (hl : ∀ w, covariant J (U w) M (left w))
    (hk : ∀ v, covariant J (W v) N (right v))
    (he : ∀ w, effectBound (left w)) (hf : ∀ v, effectBound (right v))
    (hc : ∀ w v x, left w (right v (J x)) = right v (left w (J x))) :
    ∀ w v, Function.Commute (rotate (U w) P) (rotate (W v) Q) :=
  fun w v => shared J.injective (orbit_record hp hr (hl w) (he w))
    (orbit_record hq hs (hk v) (hf v)) (hc w v)

end

#print axioms compose
#print axioms shared
#print axioms intertwines
#print axioms rotate_sharp
#print axioms orbit_record
#print axioms orbit_commutes

end Sharing340
