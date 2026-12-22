import Sectors
namespace Prefixes
open Sectors

abbrev Bits := Fin 2 × Fin 2
abbrev Word (I : Type) := Bits × (I → Bits)

def digits (b : Bits) : ℤ := (b.1.val : ℤ) + b.2.val

def encode (d : ℤ) : Bits := if d = 0 then (0,0) else if d = 1 then (0,1) else (1,1)

theorem inverse (d : ℤ) (lo : 0 ≤ d) (hi : d ≤ 2) : digits (encode d) = d := by
  interval_cases d <;> decide

variable {I : Type} [Fintype I]

def energy (v : I → ℤ) (w : ℤ) (x : Word I) : ℤ :=
  (∑ i, digits (x.2 i) * v i) + digits x.1 * w

def mark (x : Word I) : ℤ := if digits x.1 = 1 then -1 else 1

def Pass (v : I → ℤ) (w : ℤ) : Prop :=
  ∀ c : I → ℤ, (∀ i, -2 ≤ c i ∧ c i ≤ 2) → w ≠ ∑ i, c i * v i

omit [Fintype I] in
theorem binary (x : Word I) : mark x = 1 ∨ mark x = -1 := by
  unfold mark
  split <;> simp

theorem difference (x y : Bits) : -2 ≤ digits x - digits y ∧ digits x - digits y ≤ 2 := by
  unfold digits
  omega

theorem excluded {v : I → ℤ} {w : ℤ} (h : Pass v w) (x y : I → Bits) :
    w ≠ (∑ i, digits (x i) * v i) - ∑ i, digits (y i) * v i := by
  have a := h (fun i => digits (x i) - digits (y i)) (fun i => difference _ _)
  simp_rw [sub_mul, Finset.sum_sub_distrib] at a
  exact a

theorem equivalent (v : I → ℤ) (w : ℤ) :
    Pass v w ↔ Safe (energy v w) mark := by
  rw [criterion binary]
  constructor
  · rintro h ⟨x,y,he,hx,hy⟩
    have a : digits x.1 ≠ 1 := by simpa [mark] using hx
    have b : digits y.1 = 1 := by simpa [mark] using hy
    have either : digits x.1 = 0 ∨ digits x.1 = 2 := by unfold digits at *; omega
    unfold energy at he
    rw [b] at he
    rcases either with eq|eq
    · rw [eq] at he
      exact excluded h x.2 y.2 (by linarith)
    · rw [eq] at he
      exact excluded h y.2 x.2 (by linarith)
  · intro no c range eq
    let x : Word I := ((0,0),fun i => encode (max (c i) 0))
    let y : Word I := ((0,1),fun i => encode (max (-c i) 0))
    have key (i : I) : c i = digits (x.2 i) - digits (y.2 i) := by
      have := range i
      dsimp only [x,y]
      rw [inverse _ (by omega) (by omega),inverse _ (by omega) (by omega)]
      omega
    apply no
    refine ⟨x,y,?_,rfl,rfl⟩
    have h : w = ∑ i, (digits (x.2 i) - digits (y.2 i)) * v i := by
      rw [eq]
      exact Finset.sum_congr rfl (fun i _ => congrArg (· * v i) (key i))
    simp_rw [sub_mul, Finset.sum_sub_distrib] at h
    unfold energy
    rw [show digits x.1 = 0 by rfl, show digits y.1 = 1 by rfl]
    linarith

theorem equal_readings [DecidableEq I] {v : I → ℤ} {w : ℤ} (h : Pass v w)
    (R : Word I → Word I → ℂ) (station : Stationary (energy v w) R) :
    (∑ x, ∑ y, (mark x : ℂ)*R x y*(mark y : ℂ)) = ∑ x, ∑ y, R x y :=
  endpoint binary ((equivalent v w).mp h) R station

theorem flipped_readings [DecidableEq I] {v : I → ℤ} {w : ℤ} (h : ¬ Pass v w) :
    ∃ i j, i ≠ j ∧ Stationary (energy v w) (pair i j 1) ∧
      Stationary (energy v w) (pair i j (-1)) ∧
      (∑ x, ∑ y, pair i j 1 x y) = 4 ∧ (∑ x, ∑ y, pair i j (-1) x y) = 0 ∧
      (∑ x, ∑ y, (mark x : ℂ)*pair i j 1 x y*(mark y : ℂ)) = 0 ∧
      (∑ x, ∑ y, (mark x : ℂ)*pair i j (-1) x y*(mark y : ℂ)) = 4 := by
  apply witness
  by_contra no
  exact h ((equivalent v w).mpr ((criterion binary).mpr no))

end Prefixes

#print axioms Prefixes.inverse
#print axioms Prefixes.binary
#print axioms Prefixes.difference
#print axioms Prefixes.excluded
#print axioms Prefixes.equivalent
#print axioms Prefixes.equal_readings
#print axioms Prefixes.flipped_readings
