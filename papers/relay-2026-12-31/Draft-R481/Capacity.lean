import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace Capacity481

variable {K : Type*} [Field K] {J : Type*} [Fintype J] {m : ℕ}

theorem pack (d : J → ℕ)
    (E : ∀ j, (Fin (d j) → K) →ₗ[K] (Fin m → K))
    (L : ∀ j, (Fin m → K) →ₗ[K] (Fin (d j) → K))
    (ok : ∀ j x, L j (E j x)=x)
    (other : ∀ j k, k≠j → ∀ x, L j (E k x)=0) :
    ∑ j, d j ≤ m := by
  classical
  let A : ((j : J) → Fin (d j) → K) →ₗ[K] (Fin m → K) :=
    ∑ j, (E j).comp (LinearMap.proj j)
  have coord (x : (j : J) → Fin (d j) → K) (j : J) : L j (A x) = x j := by
    simp only [A, LinearMap.sum_apply, LinearMap.comp_apply, LinearMap.proj_apply, map_sum]
    rw [Finset.sum_eq_single j]
    · exact ok j _
    · exact fun k _ h => other j k h _
    · exact fun f => False.elim (f (Finset.mem_univ j))
  have inj : Function.Injective A := by
    intro x y e
    funext j
    rw [← coord x j, ← coord y j, e]
  have h := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi_fintype] at h
  simpa only [Module.finrank_pi, Fintype.card_fin] using h

theorem equal_size (d : ℕ) (pos : 0<d)
    (E : J → (Fin d → K) →ₗ[K] (Fin m → K))
    (L : J → (Fin m → K) →ₗ[K] (Fin d → K))
    (ok : ∀ j x, L j (E j x)=x)
    (other : ∀ j k, k≠j → ∀ x, L j (E k x)=0) :
    Fintype.card J ≤ m / d := by
  rw [Nat.le_div_iff_mul_le pos]
  simpa using pack (fun _ : J => d) E L ok other

theorem combine {I : Type*} [Fintype I] (d : ℕ) (jobs seats : I → ℕ)
    (room : ∀ i, jobs i ≤ seats i / d) :
    ∑ i, jobs i ≤ ∑ i, seats i / d :=
  Finset.sum_le_sum fun i _ => room i

theorem worst (w v : J → ℝ) (l b : ℝ)
    (pos : ∀ j, 0 ≤ w j) (total : ∑ j, w j = 1)
    (lower : ∀ j, l ≤ v j) (upper : ∑ j, w j*v j ≤ b) : l ≤ b := by
  calc
    _ = ∑ j, w j*l := by rw [← Finset.sum_mul,total,one_mul]
    _ ≤ ∑ j, w j*v j := Finset.sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_left (lower j) (pos j)
    _ ≤ b := upper

omit [Fintype J] in
theorem realization {X Y : Type*} (P : X → X) (run : J → X → X)
    (fixed : ∀ j x, P (run j x)=P x) (f : X → Y) (j : J) :
    (f ∘ P) ∘ run j = f ∘ P := by
  funext x
  exact congrArg f (fixed j x)

theorem clock_class (D m N : ℕ) (hm : 0<m) :
    N/m ≤ D ↔ N ≤ m*(D+1)-1 := by
  have p : m≤m*(D+1) := by rw [Nat.mul_add,Nat.mul_one]; omega
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hm, Nat.mul_comm]
  change N < m*(D+1) ↔ N ≤ m*(D+1)-1
  generalize m*(D+1)=x at *
  omega

theorem examples :
    ((2*20-1)/3:ℕ)=13 ∧ ((2*40-1)/3:ℕ)=26 ∧
    ((2*20-1)/6:ℕ)=6 ∧ ((2*40-1)/6:ℕ)=13 := by decide

end Capacity481

#print axioms Capacity481.pack
#print axioms Capacity481.equal_size
#print axioms Capacity481.combine
#print axioms Capacity481.worst
#print axioms Capacity481.realization
#print axioms Capacity481.clock_class
#print axioms Capacity481.examples
