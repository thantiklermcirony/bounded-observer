import Mathlib

/-! Universal sector lower bounds, independently of the particular hardware. -/
namespace Reserve361
noncomputable section
open Module

variable {V E : Type*} [AddCommGroup V] [Module ℂ V]
  [AddCommGroup E] [Module ℂ E] [FiniteDimensional ℂ E]

theorem needs_room (T : V →ₗ[ℂ] E) (positive : ∀ v, v ≠ 0 → T v ≠ 0) :
    finrank ℂ V ≤ finrank ℂ E := by
  have inj : Function.Injective T := by
    intro u v h
    by_contra bad
    exact positive (u-v) (sub_ne_zero.mpr bad) (by rw [map_sub,h,sub_self])
  exact LinearMap.finrank_le_finrank_of_injective inj

theorem transcripts {ι : Type*} [Fintype ι] (T : ι → V →ₗ[ℂ] E)
    (P : ι → Submodule ℂ E) (hits : ∀ i v, T i v ∈ P i)
    (positive : ∀ i v, v ≠ 0 → T i v ≠ 0)
    (capacity : (∑ i, finrank ℂ (P i)) ≤ finrank ℂ E) :
    Fintype.card ι * finrank ℂ V ≤ finrank ℂ E := by
  have each (i : ι) : finrank ℂ V ≤ finrank ℂ (P i) := by
    apply needs_room ((T i).codRestrict (P i) (hits i))
    intro v hv h
    apply positive i v hv
    exact congrArg (fun x : P i => (x : E)) h
  have sum : (∑ _i : ι, finrank ℂ V) ≤ ∑ i, finrank ℂ (P i) :=
    Finset.sum_le_sum fun i _ => each i
  simpa using (sum.trans capacity)

variable [FiniteDimensional ℂ V]
theorem readable {ι : Type*} [Fintype ι] (T : ι → V →ₗ[ℂ] E)
    (P : ι → E →ₗ[ℂ] E) (own : ∀ i v, P i (T i v) = T i v)
    (off : ∀ i j, i ≠ j → ∀ v, P i (T j v) = 0)
    (positive : ∀ i v, v ≠ 0 → T i v ≠ 0) :
    Fintype.card ι * finrank ℂ V ≤ finrank ℂ E := by
  classical
  let L : (ι → V) →ₗ[ℂ] E :=
    { toFun := fun v => ∑ i, T i (v i)
      map_add' := by intros; simp [Finset.sum_add_distrib]
      map_smul' := by intros; simp [Finset.smul_sum] }
  have bound := needs_room L (by
    intro v hv h
    apply hv
    funext i
    by_contra hi
    apply positive i (v i) hi
    have hh : ∑ j, T j (v j) = 0 := h
    have g := congrArg (P i) hh
    rw [map_sum,map_zero,Finset.sum_eq_single i,own] at g
    · exact g
    · exact fun j _ ne => off i j (Ne.symm ne) (v j)
    · simp)
  simpa [Module.finrank_pi_fintype] using bound

theorem full_input {d n : ℕ} (positive : 0 < d) (many : 1 < n)
    (rank : n*d ≤ d) : False := by nlinarith

theorem gap {g e p : ℝ} (hg : 0 < g) (cost : g*(1-p) ≤ e) (cold : 20*e ≤ g) :
    19/20 ≤ p := by
  by_contra! h
  nlinarith

theorem average {p good bad : ℝ} (mix : 19/20 ≤ p) (le : p ≤ 1)
    (w : 9/320 ≤ good) (non : 0 ≤ bad) :
    171/6400 ≤ p*good+(1-p)*bad := by
  nlinarith [mul_nonneg (show 0 ≤ p by linarith) (sub_nonneg.mpr w),
    mul_nonneg (sub_nonneg.mpr le) non]

end
end Reserve361

#print axioms Reserve361.needs_room
#print axioms Reserve361.transcripts
#print axioms Reserve361.readable
#print axioms Reserve361.full_input
#print axioms Reserve361.gap
#print axioms Reserve361.average
