import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Record312
noncomputable section

/- A block has p long cells, m short cells and z ordinary cells.
The visible length is their arithmetic mean. The second visible
number is the lapse averaged with inverse-cube weights. -/
def visibleLength (n : ℕ) (x : ℝ) (p m z : ℕ) : ℝ :=
  (p * (1+x) + m * (1-x) + (z : ℝ)) / n

def weight (n : ℕ) (x : ℝ) (p m z : ℕ) : ℝ :=
  (p * ((1+x)^3)⁻¹ + m * ((1-x)^3)⁻¹ + (z : ℝ)) / n

def increment (n : ℕ) (x : ℝ) : ℝ :=
  (((1-x)^3)⁻¹ + ((1+x)^3)⁻¹ - 2) / n

def symmetricWeight (n : ℕ) (x : ℝ) (j : ℕ) : ℝ :=
  weight n x j j (n-2*j)

/-- The comparison block has the same size, all lengths one and lapse two. -/
def joined (n : ℕ) (x : ℝ) (j : ℕ) : ℝ :=
  (symmetricWeight n x j + 2) / (symmetricWeight n x j + 1)

def response (a : ℝ) (j : ℕ) : ℝ := 1 + 1 / (2 + (j : ℝ) * a)

theorem increment_positive (n : ℕ) (x : ℝ)
    (hn : 0 < n) (hx : 0 < x) (hu : x < 1) : 0 < increment n x := by
  have hm : 0 < 1 - x := sub_pos.mpr hu
  have hp : 0 < 1 + x := by positivity
  have factor : ((1-x)^3)⁻¹ + ((1+x)^3)⁻¹ - 2 =
      2*x^2*(3 + 3*(1-x)*(1+x) + x^4) / ((1-x)^3*(1+x)^3) := by
    field_simp
    ring
  unfold increment
  rw [factor]
  positivity

theorem length_formula (n p m z : ℕ) (x : ℝ) (hn : 0 < n)
    (total : p+m+z=n) :
    visibleLength n x p m z = 1 + ((p : ℝ) - m) * x / n := by
  have hr : (p : ℝ) + m + z = n := by exact_mod_cast total
  unfold visibleLength
  field_simp
  linarith

/-- All symmetric multisets have the same visible mean length. -/
theorem symmetric_length (n j : ℕ) (x : ℝ) (hn : 0 < n)
    (hj : j < n/2+1) : visibleLength n x j j (n-2*j) = 1 := by
  rw [length_formula n j j (n-2*j) x hn (by omega)]
  simp

theorem symmetric_weight (n j : ℕ) (x : ℝ) (hn : 0 < n)
    (hj : j < n/2+1) :
    symmetricWeight n x j = 1 + (j : ℝ) * increment n x := by
  have hr : (↑(n-2*j) : ℝ) = (n : ℝ) - 2*j := by
    rw [Nat.cast_sub (show 2*j ≤ n by omega)]
    push_cast
    rfl
  unfold symmetricWeight weight increment
  rw [hr]
  have hn' : (n : ℝ) ≠ 0 := by positivity
  rw [← mul_div_assoc, div_eq_iff hn', add_mul, div_mul_cancel₀ _ hn']
  ring

/-- The weighted average of the identical unit lapses is one. -/
theorem symmetric_lapse (n j : ℕ) (x : ℝ) (hn : 0 < n) (hx : 0 < x)
    (hu : x < 1) (hj : j < n/2+1) :
    symmetricWeight n x j / symmetricWeight n x j = 1 := by
  rw [symmetric_weight n j x hn hj]
  have ha := increment_positive n x hn hx hu
  exact div_self (by positivity)

theorem joined_formula (n j : ℕ) (x : ℝ) (hn : 0 < n) (hx : 0 < x)
    (hu : x < 1) (hj : j < n/2+1) :
    joined n x j = response (increment n x) j := by
  unfold joined response
  rw [symmetric_weight n j x hn hj]
  have ha := increment_positive n x hn hx hu
  rw [show 1 + (j : ℝ) * increment n x + 1 = 2 + j * increment n x by ring]
  field_simp
  ring

theorem response_difference (a : ℝ) (ha : 0 < a) (j k : ℕ) :
    response a j - response a k =
    (((k : ℝ) - j)*a) / ((2 + j*a)*(2 + k*a)) := by
  unfold response
  field_simp
  ring

theorem adjacent_spacing (a : ℝ) (ha : 0 < a) (j : ℕ) :
    response a j - response a (j+1) = a / ((2 + j*a)*(2 + (j+1 : ℝ)*a)) := by
  rw [response_difference a ha]
  push_cast
  ring

theorem response_strict (a : ℝ) (ha : 0 < a) : StrictAnti (response a) := by
  intro j k hj
  apply sub_pos.mp
  rw [response_difference a ha]
  have h : 0 < (k : ℝ) - j := sub_pos.mpr (by exact_mod_cast hj)
  positivity

theorem joined_injective (n : ℕ) (x : ℝ) (hn : 0 < n)
    (hx : 0 < x) (hu : x < 1) :
    Function.Injective (fun j : Fin (n/2+1) => joined n x j.val) := by
  intro j k h
  change joined n x j.val = joined n x k.val at h
  rw [joined_formula n j.val x hn hx hu j.isLt,
      joined_formula n k.val x hn hx hu k.isLt] at h
  exact Fin.ext ((response_strict _ (increment_positive n x hn hx hu)).injective h)

/-- Any label sufficient for this one continuation must distinguish every j. -/
theorem hidden_count (n : ℕ) (x : ℝ) (hn : 0 < n) (hx : 0 < x) (hu : x < 1)
    {Label : Type*} [Fintype Label] (encode : Fin (n/2+1) → Label)
    (decode : Label → ℝ) (correct : ∀ j, decode (encode j) = joined n x j.val) :
    n/2+1 ≤ Fintype.card Label := by
  have hi : Function.Injective encode := by
    intro j k h
    apply joined_injective n x hn hx hu
    change joined n x j.val = joined n x k.val
    rw [← correct j, ← correct k, h]
  simpa using Fintype.card_le_of_injective encode hi

/-- The observed mean determines the signed difference for known n and x. -/
theorem length_difference (n p m z : ℕ) (x : ℝ) (hn : 0 < n) (hx : 0 < x)
    (total : p+m+z=n) :
    (visibleLength n x p m z - 1) * n / x = (((p : ℤ) - m : ℤ) : ℝ) := by
  rw [length_formula n p m z x hn total]
  push_cast
  field_simp
  ring

theorem index_range (n p m z : ℕ) (total : p+m+z=n) :
    min p m < n/2+1 := by omega

def recover (n : ℕ) (d : ℤ) (j : Fin (n/2+1)) : ℕ × ℕ × ℕ :=
  (j.val + d.toNat, j.val + (-d).toNat, n - (2*j.val + d.natAbs))

/-- The visible difference and a label of exactly the stated size recover
the three multiplicities. The ordering of cells is not reconstructed. -/
theorem recover_exact (n p m z : ℕ) (total : p+m+z=n) :
    recover n ((p : ℤ) - m) ⟨min p m, index_range n p m z total⟩ = (p,m,z) := by
  simp only [recover, Prod.mk.injEq]
  omega

/-- One decoder works for every admissible multiset. It only sees the
arithmetic mean and the finite label, with n and x fixed in advance. -/
theorem hidden_suffices (n : ℕ) (x : ℝ) (hn : 0 < n) (hx : 0 < x) :
    ∃ decode : ℝ → Fin (n/2+1) → ℕ × ℕ × ℕ,
      ∀ (p m z : ℕ) (total : p+m+z=n),
        decode (visibleLength n x p m z) ⟨min p m, index_range n p m z total⟩ = (p,m,z) := by
  classical
  let read : ℝ → ℤ := fun y =>
    if h : ∃ d : ℤ, (y-1)*n/x = (d : ℝ) then Classical.choose h else 0
  refine ⟨fun y j => recover n (read y) j, ?_⟩
  intro p m z total
  have hd := length_difference n p m z x hn hx total
  have h : ∃ d : ℤ, (visibleLength n x p m z - 1)*n/x = (d : ℝ) := ⟨_, hd⟩
  have read_ok : read (visibleLength n x p m z) = (p : ℤ) - m := by
    dsimp only [read]
    rw [dite_eq_left h]
    exact Int.cast_injective (α := ℝ) ((Classical.choose_spec h).symm.trans hd)
  dsimp only
  rw [read_ok]
  exact recover_exact n p m z total

#print axioms increment_positive
#print axioms length_formula
#print axioms symmetric_length
#print axioms symmetric_weight
#print axioms symmetric_lapse
#print axioms joined_formula
#print axioms response_difference
#print axioms adjacent_spacing
#print axioms response_strict
#print axioms joined_injective
#print axioms hidden_count
#print axioms length_difference
#print axioms index_range
#print axioms recover_exact
#print axioms hidden_suffices

end
end Record312
