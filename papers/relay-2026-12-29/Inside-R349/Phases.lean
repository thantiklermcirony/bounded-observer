import Mathlib.Analysis.SpecialFunctions.Pow.Complex
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Data.Int.GCD

/-!
# R349 · Consistent phases on a finite frequency set

Pair tests use the exponents after cancelling each pair's gcd. Integer
Bézout coefficients on the entire support give a phase at its gcd.
A complex root supplies one phase for all frequencies simultaneously.
-/
namespace Phases349
noncomputable section

def compatible (S : Finset ℕ) (r : ℕ → ℂ) : Prop :=
  ∀ j ∈ S, ∀ k ∈ S, r j ^ (k / j.gcd k) = r k ^ (j / j.gcd k)

theorem bezout (S : Finset ℕ) :
    ∃ a : ℕ → ℤ, ∑ j ∈ S, (j : ℤ) * a j = ((S.gcd id : ℕ) : ℤ) := by
  induction S using Finset.induction_on with
  | empty => exact ⟨fun _ => 0,by simp⟩
  | @insert j S hj ih =>
    obtain ⟨a,ha⟩ := ih
    let d := S.gcd id
    let b := Nat.gcdB j d
    let c := Nat.gcdA j d
    refine ⟨fun i => if i = j then c else a i * b,?_⟩
    simp only [Finset.sum_insert hj, ↓reduceIte, Finset.gcd_insert]
    change (j : ℤ) * c + _ = (Nat.gcd j d : ℤ)
    rw [Nat.gcd_eq_gcd_ab]
    have hd : (d : ℤ) * b = ∑ i ∈ S, (i : ℤ) * (if i = j then c else a i * b) := by
      change ((S.gcd id : ℕ) : ℤ) * b = _
      rw [← ha,Finset.sum_mul]
      refine Finset.sum_congr rfl fun i hi => ?_
      have h : i ≠ j := fun eq => hj (eq ▸ hi)
      rw [ite_eq_right h,mul_assoc]
    rw [← hd]

theorem div_chain {d g k : ℕ} (hd : d ≠ 0) (dg : d ∣ g) (gk : g ∣ k) :
    k / g * (g / d) = k / d := by
  apply Nat.eq_div_of_mul_eq_left hd
  rw [mul_assoc,Nat.div_mul_cancel dg,Nat.div_mul_cancel gk]

theorem powers_sum (S : Finset ℕ) (z : ℂ) (nz : z ≠ 0) (f a : ℕ → ℤ) :
    (∏ j ∈ S, (z ^ (f j)) ^ (a j)) = z ^ (∑ j ∈ S, f j * a j) := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert j S hj ih =>
    rw [Finset.prod_insert hj,Finset.sum_insert hj,ih,zpow_add₀ nz,zpow_mul]

variable {S : Finset ℕ} {r : ℕ → ℂ}

theorem normalized_sum {d : ℕ} (hd : d ≠ 0) (div : ∀ j ∈ S, d ∣ j)
    {a : ℕ → ℤ} (ha : ∑ j ∈ S, (j : ℤ) * a j = (d : ℤ)) :
    ∑ j ∈ S, ((j / d : ℕ) : ℤ) * a j = 1 := by
  apply mul_left_cancel₀ (Nat.cast_ne_zero (R := ℤ).mpr hd)
  rw [mul_one,Finset.mul_sum]
  refine Eq.trans ?_ ha
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [← mul_assoc,← Nat.cast_mul,Nat.mul_div_cancel' (div j hj)]

theorem assemble {d : ℕ} (hd : d ≠ 0) (div : ∀ j ∈ S, d ∣ j)
    {a : ℕ → ℤ} (ha : ∑ j ∈ S, (j : ℤ) * a j = (d : ℤ))
    (compat : compatible S r) {k : ℕ} (hk : k ∈ S) (nz : r k ≠ 0) :
    (∏ j ∈ S, r j ^ a j) ^ (k/d) = r k := by
  rw [← Finset.prod_pow]
  calc
    _ = ∏ j ∈ S, ((r k) ^ ((j / d : ℕ) : ℤ)) ^ (a j) := by
      refine Finset.prod_congr rfl fun j hj => ?_
      have dg := Nat.dvd_gcd (div j hj) (div k hk)
      have cross : r j ^ (k/d) = r k ^ (j/d) := by
        rw [← div_chain hd dg (Nat.gcd_dvd_right j k),
            ← div_chain hd dg (Nat.gcd_dvd_left j k),
            pow_mul,pow_mul,compat j hj k hk]
      rw [← zpow_natCast,← zpow_mul,zpow_mul',zpow_natCast,cross,zpow_natCast]
    _ = r k := by
      rw [powers_sum S (r k) nz (fun j => ((j / d : ℕ) : ℤ)) a,
          normalized_sum hd div ha,zpow_one]

theorem match_phases (hne : S.Nonempty) (positive : ∀ j ∈ S, 0 < j)
    (unit : ∀ j ∈ S, ‖r j‖ = 1) (compat : compatible S r) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ ∀ k ∈ S, z ^ k = r k := by
  let d := S.gcd id
  have div : ∀ j ∈ S, d ∣ j := fun j hj => Finset.gcd_dvd hj
  obtain ⟨i,hi⟩ := hne
  have hd : d ≠ 0 := Nat.ne_of_gt (Nat.pos_of_dvd_of_pos (div i hi) (positive i hi))
  obtain ⟨a,ha⟩ := bezout S
  let q := ∏ j ∈ S, r j ^ a j
  let z := q ^ ((d : ℂ)⁻¹)
  have root : z ^ d = q := Complex.cpow_nat_inv_pow q hd
  have result (k : ℕ) (hk : k ∈ S) : z ^ k = r k := by
    have nz : r k ≠ 0 := norm_ne_zero_iff.mp (by rw [unit k hk]; exact one_ne_zero)
    calc
      _ = z ^ (d * (k/d)) := by rw [Nat.mul_div_cancel' (div k hk)]
      _ = r k := by rw [pow_mul,root]; exact assemble hd div ha compat hk nz
  refine ⟨z,?_,result⟩
  apply (pow_eq_one_iff_of_nonneg (norm_nonneg z) (positive i hi).ne').mp
  rw [← norm_pow,result i hi,unit i hi]

theorem match_iff (hne : S.Nonempty) (positive : ∀ j ∈ S, 0 < j)
    (unit : ∀ j ∈ S, ‖r j‖ = 1) :
    compatible S r ↔ ∃ z : ℂ, ‖z‖ = 1 ∧ ∀ k ∈ S, z ^ k = r k := by
  refine ⟨match_phases hne positive unit,?_⟩
  rintro ⟨z,_,hz⟩ j hj k hk
  have eq : j * (k / j.gcd k) = k * (j / j.gcd k) := by
    let g := j.gcd k
    calc
      _ = (g * (j / g)) * (k / g) := by rw [Nat.mul_div_cancel' (Nat.gcd_dvd_left j k)]
      _ = (g * (k / g)) * (j / g) := mul_right_comm _ _ _
      _ = _ := by rw [Nat.mul_div_cancel' (Nat.gcd_dvd_right j k)]
  rw [← hz j hj,← hz k hk,← pow_mul,← pow_mul,eq]

/-- The undetectable freedom is equality at the common gcd, including
when the support consists of only one frequency. -/
theorem same_powers {x y : ℂ} (nx : x ≠ 0) (ny : y ≠ 0) :
    (∀ j ∈ S, x ^ j = y ^ j) ↔ x ^ (S.gcd id) = y ^ (S.gcd id) := by
  constructor
  · intro h
    obtain ⟨a,ha⟩ := bezout S
    have eval (z : ℂ) (nz : z ≠ 0) :
        (∏ j ∈ S, (z ^ j) ^ a j) = z ^ (S.gcd id) := by
      have hz := powers_sum S z nz (fun j => (j : ℤ)) a
      simpa only [ha,zpow_natCast] using hz
    rw [← eval x nx,← eval y ny]
    exact Finset.prod_congr rfl fun j hj => by rw [h j hj]
  · intro h j hj
    obtain ⟨k,hk⟩ := Finset.gcd_dvd (f := id) hj
    change j = _ at hk
    rw [hk,pow_mul,pow_mul,h]

end
end Phases349
#print axioms Phases349.bezout
#print axioms Phases349.div_chain
#print axioms Phases349.powers_sum
#print axioms Phases349.normalized_sum
#print axioms Phases349.assemble
#print axioms Phases349.match_phases
#print axioms Phases349.match_iff
#print axioms Phases349.same_powers

