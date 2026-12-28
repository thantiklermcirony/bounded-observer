import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Tactic.Linarith

/-! R356. Finitely many return words. Apply to the direct sum of two
    traceless state spaces, with the difference of the readouts. -/
namespace Window356
open Module
noncomputable section
variable {F V I : Type*} [Field F] [AddCommGroup V] [Module F V]
variable (T : I → V →ₗ[F] V) (x : V)

def play : List I → V
  | [] => x
  | i :: w => T i (play w)

def seen (m : ℕ) : Submodule F V :=
  Submodule.span F {v | ∃ w : List I, w.length ≤ m ∧ play T x w = v}

theorem available {m : ℕ} {w : List I} (h : w.length ≤ m) :
    play T x w ∈ seen T x m :=
  Submodule.subset_span ⟨w,h,rfl⟩

theorem start (m : ℕ) : x ∈ seen T x m :=
  available T x (w := []) (Nat.zero_le m)

theorem grows {m k : ℕ} (h : m ≤ k) : seen T x m ≤ seen T x k := by
  apply Submodule.span_le.mpr
  rintro _ ⟨w,hw,rfl⟩
  exact available T x (hw.trans h)

theorem extend (i : I) (m : ℕ) {v : V} (h : v ∈ seen T x m) :
    T i v ∈ seen T x (m+1) := by
  suffices a : seen T x m ≤ (seen T x (m+1)).comap (T i) from a h
  apply Submodule.span_le.mpr
  rintro _ ⟨w,hw,rfl⟩
  exact available T x (w := i::w) (Nat.succ_le_succ hw)

theorem outputs (f : V →ₗ[F] F) (m : ℕ)
    (h : ∀ w, List.length w ≤ m → f (play T x w) = 0) :
    seen T x m ≤ LinearMap.ker f := by
  apply Submodule.span_le.mpr
  rintro _ ⟨w,hw,rfl⟩
  exact LinearMap.mem_ker.mpr (h w hw)

variable [FiniteDimensional F V]
theorem plateau (m : ℕ) (hx : x ≠ 0) (dim : finrank F V ≤ m+1) :
    ∃ k ≤ m, seen T x k = seen T x (k+1) := by
  by_contra! bad
  have chain (j : ℕ) (hj : j ≤ m+1) :
      j+1 ≤ finrank F (seen T x j) := by
    induction j with
    | zero =>
      have g : (Submodule.span F {x}) ≤ seen T x 0 :=
        (Submodule.span_singleton_le_iff_mem x _).mpr (start T x 0)
      have r := Submodule.finrank_mono g
      rw [finrank_span_singleton hx] at r
      exact r
    | succ j ih =>
      have jle : j ≤ m := Nat.le_of_succ_le_succ hj
      have lt : finrank F (seen T x j) < finrank F (seen T x (j+1)) :=
        lt_of_not_ge fun h => bad j jle
          (Submodule.eq_of_le_of_finrank_le (grows T x (Nat.le_succ _)) h)
      exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih (jle.trans (Nat.le_succ _))) lt)
  have b := (chain (m+1) le_rfl).trans ((seen T x (m+1)).finrank_le.trans dim)
  exact Nat.not_succ_le_self _ b

theorem inverse_closed (S : Submodule F V) (L B : V →ₗ[F] V)
    (left : ∀ v, B (L v) = v) (cl : ∀ v ∈ S, L v ∈ S) :
    ∀ v ∈ S, B v ∈ S := by
  have h : S.map L ≤ S := by
    intro y hy
    obtain ⟨v,hv,rfl⟩ := Submodule.mem_map.mp hy
    exact cl v hv
  have l : S ≤ (S.map L).map B := by
    intro v hv
    exact Submodule.mem_map.mpr ⟨L v,Submodule.mem_map.mpr ⟨v,hv,rfl⟩,left v⟩
  have e : S.map L = S :=
    Submodule.eq_of_le_of_finrank_le h
      ((Submodule.finrank_mono l).trans (Submodule.finrank_map_le B _))
  intro v hv
  have hm : v ∈ S.map L := by rwa [e]
  obtain ⟨u,hu,rfl⟩ := Submodule.mem_map.mp hm
  rw [left]
  exact hu

/-- none stands for the generator in units of the event rate.
    A labelled switch i is recovered by undoing the averaged wait. -/
def latent (B : V →ₗ[F] V) : Option I → V →ₗ[F] V
  | none => LinearMap.id - B
  | some i => B.comp (T i)

theorem timed_to_instant (idle : I) (B : V →ₗ[F] V)
    (left : ∀ v, B (T idle v) = v)
    (f : V →ₗ[F] F) (m : ℕ) (hx : x ≠ 0) (dim : finrank F V ≤ m+1)
    (small : ∀ w, List.length w ≤ m → f (play T x w) = 0) :
    ∀ w, f (play (latent T B) x w) = 0 := by
  obtain ⟨k,hk,e⟩ := plateau T x m hx dim
  have cl (i : I) (v : V) (hv : v ∈ seen T x k) : T i v ∈ seen T x k :=
    e.ge (extend T x i k hv)
  have inv := inverse_closed (seen T x k) (T idle) B left (cl idle)
  have all (w) : play (latent T B) x w ∈ seen T x k := by
    induction w with
    | nil => exact start T x k
    | cons c w ih =>
      cases c with
      | none => exact (seen T x k).sub_mem ih (inv _ ih)
      | some i => exact inv _ (cl i _ ih)
  intro w
  exact LinearMap.mem_ker.mp (outputs T x f m small (grows T x hk (all w)))

end
end Window356

#print axioms Window356.available
#print axioms Window356.start
#print axioms Window356.grows
#print axioms Window356.extend
#print axioms Window356.outputs
#print axioms Window356.plateau
#print axioms Window356.inverse_closed
#print axioms Window356.timed_to_instant
