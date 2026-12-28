import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Algebra.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/-!
R340. An exchange commuting with a sum of quadratic generators.

A and B belong to the same associative algebra. Their mutual commutation
and their scalar squares are inputs. V may be any element, with no
assumption of invertibility or self-adjointness.
-/

namespace Exchange340
noncomputable section

variable {R : Type*} [Ring R]

def D (A V : R) : R := A * V - V * A

theorem D_add (A V W : R) : D A (V+W) = D A V + D A W := by
  simp only [D, mul_add, add_mul]
  abel

theorem sum_D (A B V : R) : D (A+B) V = D A V + D B V := by
  simp only [D, mul_add, add_mul]
  abel

theorem D_mul (A V : R) : D A (A * V) = A * D A V := by
  simp only [D, mul_sub, mul_assoc]

variable {A B V : R}

theorem commute_D (h : A * B = B * A) (V : R) : D A (D B V) = D B (D A V) := by
  have h₁ : A * (B * V) = B * (A * V) := by rw [← mul_assoc, h, mul_assoc]
  simp only [D, mul_sub, sub_mul, mul_assoc, h₁, h]
  abel

theorem sum_cubes (h : A * B = B * A) (V : R) :
    let W := D A V + D B V
    D A (D A W) - D A (D B W) + D B (D B W) =
      D A (D A (D A V)) + D B (D B (D B V)) := by
  simp only [D_add, commute_D h]
  abel

variable [Algebra ℂ R] {a b : ℂ}

theorem D_smul (A V : R) (s : ℂ) : D A (s • V) = s • D A V := by
  rw [D, mul_smul_comm, smul_mul_assoc, ← smul_sub, ← D]

theorem anti (ha : A^2 = a • (1 : R)) (V : R) : A * D A V = -(D A V * A) := by
  have h : A * (A * V) = V * (A * A) := by
    rw [← mul_assoc, ← sq, ha, smul_mul_assoc, mul_smul_comm, one_mul, mul_one]
  simp only [D, mul_sub, sub_mul, mul_assoc, h]
  abel

theorem twice (ha : A^2 = a • (1 : R)) (V : R) :
    D A (D A V) = (2 : ℂ) • (A * D A V) := by
  change A * D A V - D A V * A = _
  rw [two_smul ℂ, anti ha V]
  abel

theorem cubic (ha : A^2 = a • (1 : R)) (V : R) :
    D A (D A (D A V)) = (4*a) • D A V := by
  rw [twice ha V, D_smul, D_mul, twice ha V, mul_smul_comm, ← mul_assoc,
      ← sq, ha, smul_mul_assoc, one_mul, smul_smul, smul_smul]
  congr 1
  ring

/-- Exact residual before imposing conservation. -/
theorem residual (ha : A^2 = a • (1 : R)) (hb : B^2 = b • (1 : R))
    (h : A * B = B * A) (V : R) :
    let W := D A V + D B V
    D A (D A W) - D A (D B W) + D B (D B W) - (4*b) • W =
      (4*(a-b)) • D A V := by
  dsimp only
  rw [sum_cubes h V, cubic ha, cubic hb, smul_add, mul_sub, sub_smul]
  abel

theorem cancel {s : ℂ} {X : R} (hs : s ≠ 0) (h : s • X = 0) : X = 0 := by
  calc
    X = (s⁻¹*s) • X := by rw [inv_mul_cancel₀ hs, one_smul]
    _ = 0 := by rw [mul_smul, h, smul_zero]

theorem conserved (ha : A^2 = a • (1 : R)) (hb : B^2 = b • (1 : R))
    (h : A * B = B * A) (hv : D A V + D B V = 0) :
    (a-b) • D A V = 0 := by
  have he := residual ha hb h V
  dsimp only at he
  rw [hv, mul_smul (4 : ℂ) (a-b)] at he
  have hz (X : R) : D X 0 = 0 := by simp [D]
  simp only [hz, sub_zero, add_zero, smul_zero] at he
  exact cancel (by norm_num : (4 : ℂ) ≠ 0) he.symm

theorem active (ha : A^2 = a • (1 : R)) (hb : B^2 = b • (1 : R))
    (h : A * B = B * A) (hv : D A V + D B V = 0) (hon : D A V ≠ 0) : a = b := by
  by_contra hn
  exact hon (cancel (sub_ne_zero.mpr hn) (conserved ha hb h hv))

omit [Algebra ℂ R] in
theorem difference_D (A B V : R) : D (A-B) V = D A V - D B V := by
  simp only [D, mul_sub, sub_mul]
  abel

omit [Algebra ℂ R] in
theorem parallelogram (A B : R) : (A+B)^2 + (A-B)^2 = A^2 + A^2 + (B^2 + B^2) := by
  simp only [sq, mul_add, add_mul, mul_sub, sub_mul]
  abel

omit [Algebra ℂ R] in
theorem polarize (A B : R) : A*B + B*A = (A+B)^2 - A^2 - B^2 := by
  simp only [sq, mul_add, add_mul]
  abel

theorem scalar_unique (hon : D A V ≠ 0) (h : a • (1 : R) = b • (1 : R)) : a = b := by
  by_contra hn
  have hz : (a-b) • (1 : R) = 0 := by rw [sub_smul, h, sub_self]
  have hu := cancel (sub_ne_zero.mpr hn) hz
  have hv : V = 0 := by
    calc
      V = 1 * V := (one_mul _).symm
      _ = 0 := by rw [hu, zero_mul]
  exact hon (by simp [hv, D])

theorem scaled (ha : A^2 = a • (1 : R)) (hb : B^2 = b • (1 : R))
    (h : A * B = B * A) (s t : ℂ)
    (hv : s • D A V + t • D B V = 0) :
    (s^2*a - t^2*b) • (s • D A V) = 0 := by
  have hs (X : R) (x u : ℂ) (hx : X^2 = x • (1 : R)) :
      (u • X)^2 = (u^2*x) • (1 : R) := by
    rw [sq, smul_mul_assoc, mul_smul_comm, ← sq X, hx, smul_smul, smul_smul, sq u]
  have hd (X : R) (u : ℂ) : D (u • X) V = u • D X V := by
    rw [D, smul_mul_assoc, mul_smul_comm, ← smul_sub, ← D]
  have hc : (s • A) * (t • B) = (t • B) * (s • A) := by
    rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc, mul_smul_comm,
      h, smul_smul, smul_smul, mul_comm s t]
  rw [← hd A s]
  exact conserved (hs A a s ha) (hs B b t hb) hc (by rw [hd, hd]; exact hv)

section Family

variable {M : Type*} [AddGroup M] {X Y : M →+ R} {q r : M → ℂ}

/-- One active direction fixes the squares even on inactive directions.
Only additivity of the generator lists is required. No regularity or
quadratic assumption on q and r is needed beyond the scalar squares. -/
theorem family (hx : ∀ i, (X i)^2 = q i • (1 : R))
    (hy : ∀ i, (Y i)^2 = r i • (1 : R))
    (hc : ∀ i, X i * Y i = Y i * X i)
    (hv : ∀ i, D (X i) V + D (Y i) V = 0)
    {i : M} (hon : D (X i) V ≠ 0) : q = r := by
  have he (k : M) (hk : D (X k) V ≠ 0) : q k = r k :=
    active (hx k) (hy k) (hc k) (hv k) hk
  have hp (k : M) (hk : D (X k) V ≠ 0) : (X k)^2 = (Y k)^2 := by
    rw [hx, hy, he k hk]
  funext j
  by_cases hj : D (X j) V = 0
  · have h₁ := hp (i+j) (by rw [map_add, sum_D, hj, add_zero]; exact hon)
    have h₂ := hp (i-j) (by rw [map_sub, difference_D, hj, sub_zero]; exact hon)
    have ht := congrArg₂ (· + ·) h₁ h₂
    rw [map_add, map_add, map_sub, map_sub, parallelogram, parallelogram,
        hp i hon] at ht
    have hd := add_left_cancel ht
    have hz : (2 : ℂ) • ((X j)^2 - (Y j)^2) = 0 := by
      rw [smul_sub, two_smul ℂ, two_smul ℂ, hd, sub_self]
    have hs := sub_eq_zero.mp (cancel (by norm_num : (2 : ℂ) ≠ 0) hz)
    rw [hx, hy] at hs
    exact scalar_unique hon hs
  · exact he j hj

/-- All paired Jordan products agree inside the common algebra. -/
theorem jordan (hx : ∀ i, (X i)^2 = q i • (1 : R))
    (hy : ∀ i, (Y i)^2 = r i • (1 : R))
    (hc : ∀ i, X i * Y i = Y i * X i)
    (hv : ∀ i, D (X i) V + D (Y i) V = 0)
    {i : M} (hon : D (X i) V ≠ 0) (j k : M) :
    X j * X k + X k * X j = Y j * Y k + Y k * Y j := by
  have he := family hx hy hc hv hon
  rw [polarize, polarize (Y j), ← map_add, ← map_add, hx, hx, hx, hy, hy, hy, he]

end Family
end

#print axioms D_add
#print axioms sum_D
#print axioms D_mul
#print axioms commute_D
#print axioms sum_cubes
#print axioms D_smul
#print axioms anti
#print axioms twice
#print axioms cubic
#print axioms residual
#print axioms cancel
#print axioms conserved
#print axioms active
#print axioms difference_D
#print axioms parallelogram
#print axioms polarize
#print axioms scalar_unique
#print axioms scaled
#print axioms family
#print axioms jordan

end Exchange340
