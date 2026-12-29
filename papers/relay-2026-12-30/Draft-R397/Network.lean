import Mathlib.Analysis.InnerProductSpace.Symmetric
import Mathlib.Tactic.NoncommRing

/-! R397. Central coefficients of the lifted questions.
The derivation and the three rows of anticommutators are explicit inputs.
No choice of eigenbasis, dimension or finite index count is needed here. -/
namespace Network397

variable {R ι : Type*} [Ring R] [DecidableEq ι]

def anti (x y : R) := x*y + y*x

def diag (R : Type*) [Ring R] (i j : ι) : R := if i = j then 1 else 0

structure Frame (ι R : Type*) [DecidableEq ι] [Ring R] where
  a : ι → R
  b : ι → R
  l : ι → R
  δ : R →+ R
  leibniz : ∀ x y, δ (x*y) = δ x * y + x * δ y
  da : ∀ i, δ (a i) = b i
  db : ∀ i, δ (b i) = l i - a i
  dl : ∀ i, δ (l i) = -(b i)
  aa : ∀ i j, anti (a i) (a j) = 2 * diag R i j
  ab : ∀ i j, anti (a i) (b j) = 0
  lb : ∀ i j, anti (l i) (b j) = 0

theorem antiSymm (x y : R) : anti x y = anti y x := add_comm _ _

theorem antiZero {x y : R} (h : anti x y = 0) : x*y = -(y*x) :=
  eq_neg_of_add_eq_zero_left h

theorem diagCommutes (i j : ι) (x : R) : diag R i j * x = x * diag R i j := by
  unfold diag
  split <;> simp

theorem oddProduct {x y z : R} (hy : anti x y = 0) (hz : anti x z = 0) :
    y*z*x = x*(y*z) := by
  rw [← mul_assoc x y z, antiZero hy, neg_mul, mul_assoc y x z, antiZero hz, mul_neg,
    neg_neg, mul_assoc]

theorem evenPair {x y z : R} (hy : anti x y = 0) (hz : anti x z = 0) :
    anti y z * x = x * anti y z := by
  unfold anti
  rw [add_mul, mul_add, oddProduct hy hz, oddProduct hz hy]

variable (F : Frame ι R)

theorem derivativeAnti (x y : R) :
    F.δ (anti x y) = anti (F.δ x) y + anti x (F.δ y) := by
  unfold anti
  rw [map_add, F.leibniz, F.leibniz]
  abel

theorem crossIdentity (i j : ι) :
    anti (F.a i) (F.l j) = 2 * diag R i j - anti (F.b i) (F.b j) := by
  have h := derivativeAnti F (F.a i) (F.b j)
  rw [F.ab, map_zero, F.da, F.db] at h
  have sub : anti (F.a i) (F.l j - F.a j) =
      anti (F.a i) (F.l j) - anti (F.a i) (F.a j) := by
    unfold anti
    noncomm_ring
  rw [sub, F.aa] at h
  calc
    _ = 2 * diag R i j - anti (F.b i) (F.b j)
      + (anti (F.b i) (F.b j) + (anti (F.a i) (F.l j) - 2 * diag R i j)) := by abel
    _ = _ := by rw [← h, add_zero]

theorem derivativeZero (i j : ι) : F.δ (anti (F.a i) (F.l j)) = 0 := by
  rw [derivativeAnti, F.da, F.dl, antiSymm (F.b i), F.lb]
  have h : anti (F.a i) (-(F.b j)) = -anti (F.a i) (F.b j) := by
    unfold anti
    rw [mul_neg, neg_mul, neg_add]
  rw [h, F.ab, neg_zero, zero_add]

theorem derivativeCommutes {x y : R} (hx : F.δ x = 0) (h : x*y = y*x) :
    x * F.δ y = F.δ y * x := by
  have hh := congrArg F.δ h
  rw [F.leibniz, F.leibniz, hx, zero_mul, mul_zero, zero_add, add_zero] at hh
  exact hh

variable [Algebra ℂ R]

noncomputable def coefficient (F : Frame ι R) (i j : ι) :=
  (2 : ℂ)⁻¹ • anti (F.a i) (F.l j)

theorem doubled (i j : ι) : coefficient F i j + coefficient F i j = anti (F.a i) (F.l j) := by
  unfold coefficient
  rw [← two_smul ℂ, smul_inv_smul₀ (by norm_num : (2 : ℂ) ≠ 0)]

theorem coefficientFormula (i j : ι) :
    coefficient F i j = diag R i j - (2 : ℂ)⁻¹ • anti (F.b i) (F.b j) := by
  unfold coefficient
  rw [crossIdentity, smul_sub, two_mul, ← two_smul ℂ, inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0)]

theorem symmetric (i j : ι) : coefficient F i j = coefficient F j i := by
  rw [coefficientFormula, coefficientFormula, antiSymm]
  simp only [diag, eq_comm]

theorem conserved (i j : ι) : F.δ (coefficient F i j) = 0 := by
  have h := derivativeZero F i j
  rw [← doubled, map_add, ← two_smul ℂ] at h
  apply_fun (fun z : R => (2 : ℂ)⁻¹ • z) at h
  simpa only [inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0), smul_zero] using h

theorem commutesA (i j k : ι) :
    coefficient F i j * F.a k = F.a k * coefficient F i j := by
  rw [coefficientFormula, sub_mul, mul_sub, smul_mul_assoc, mul_smul_comm, diagCommutes,
    evenPair (F.ab k i) (F.ab k j)]

theorem commutesB (i j k : ι) :
    coefficient F i j * F.b k = F.b k * coefficient F i j := by
  have h := derivativeCommutes F (conserved F i j) (commutesA F i j k)
  rwa [F.da] at h

theorem commutesL (i j k : ι) :
    coefficient F i j * F.l k = F.l k * coefficient F i j := by
  have h := derivativeCommutes F (conserved F i j) (commutesB F i j k)
  rw [F.db, mul_sub, sub_mul, commutesA F i j k, sub_left_inj] at h
  exact h

theorem commutesCoefficients (i j k m : ι) :
    coefficient F i j * coefficient F k m = coefficient F k m * coefficient F i j := by
  have h : Commute (coefficient F i j) (anti (F.a k) (F.l m)) := by
    have h1 : Commute (coefficient F i j) (F.a k) := commutesA F i j k
    have h2 : Commute (coefficient F i j) (F.l m) := commutesL F i j m
    exact (h1.mul_right h2).add_right (h2.mul_right h1)
  have hkm : coefficient F k m = (2:ℂ)⁻¹ • anti (F.a k) (F.l m) := rfl
  rw [hkm, smul_mul_assoc, mul_smul_comm, h.eq]

theorem zeroDiagonal (i : ι) (h : F.b i * F.b i = 1) : coefficient F i i = 0 := by
  rw [coefficientFormula, anti, h, ← two_smul ℂ,
    inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0)]
  simp [diag]

theorem terminalClifford (i j : ι) : anti (F.l i) (F.l j) = 2 * diag R i j := by
  have h := derivativeAnti F (F.l i) (F.b j)
  rw [F.lb, map_zero, F.dl, F.db] at h
  have ha : anti (-F.b i) (F.b j) = -anti (F.b i) (F.b j) := by
    unfold anti
    rw [neg_mul, mul_neg, neg_add]
  have sub : anti (F.l i) (F.l j - F.a j) =
      anti (F.l i) (F.l j) - anti (F.l i) (F.a j) := by
    unfold anti
    noncomm_ring
  rw [ha, sub, antiSymm (F.l i) (F.a j), ← doubled, ← symmetric F i j, doubled, crossIdentity] at h
  calc
    _ = 2 * diag R i j + (-anti (F.b i) (F.b j) +
      (anti (F.l i) (F.l j) - (2 * diag R i j - anti (F.b i) (F.b j)))) := by abel
    _ = _ := by rw [← h, add_zero]

theorem sumFrame (i j : ι) :
    anti (F.a i + F.l i) (F.a j + F.l j) = 4 * (diag R i j + coefficient F i j) := by
  calc
    _ = anti (F.a i) (F.a j) + anti (F.a i) (F.l j)
        + anti (F.a j) (F.l i) + anti (F.l i) (F.l j) := by unfold anti; noncomm_ring
    _ = _ := by
      rw [F.aa, terminalClifford, ← doubled, ← doubled F j i, symmetric F j i]
      noncomm_ring

theorem differenceFrame (i j : ι) :
    anti (F.a i - F.l i) (F.a j - F.l j) = 4 * (diag R i j - coefficient F i j) := by
  calc
    _ = anti (F.a i) (F.a j) - anti (F.a i) (F.l j)
        - anti (F.a j) (F.l i) + anti (F.l i) (F.l j) := by unfold anti; noncomm_ring
    _ = _ := by
      rw [F.aa, terminalClifford, ← doubled, ← doubled F j i, symmetric F j i]
      noncomm_ring

theorem crossedFrames (i j : ι) :
    anti (F.a i + F.l i) (F.a j - F.l j) = 0 := by
  calc
    _ = anti (F.a i) (F.a j) - anti (F.a i) (F.l j)
        + anti (F.a j) (F.l i) - anti (F.l i) (F.l j) := by unfold anti; noncomm_ring
    _ = _ := by
      rw [F.aa, terminalClifford, ← doubled, ← doubled F j i, symmetric F j i]
      abel

/-- A nonzero multiple of an inner commutator realizes the required conservation. -/
theorem commutesH (H : R) (z : ℂ) (hz : z ≠ 0)
    (innerLaw : ∀ x, F.δ x = z • (H*x - x*H)) (i j : ι) :
    H * coefficient F i j = coefficient F i j * H := by
  have h := conserved F i j
  rw [innerLaw] at h
  apply_fun (fun y : R => z⁻¹ • y) at h
  rw [inv_smul_smul₀ hz, smul_zero, sub_eq_zero] at h
  exact h

theorem signSquare (i : ι) : F.a i * F.a i = 1 := by
  have h := F.aa i i
  have hd : diag R i i = 1 := by simp [diag]
  rw [anti, hd, two_mul, ← two_smul ℂ, ← two_smul ℂ] at h
  apply_fun (fun z : R => (2:ℂ)⁻¹ • z) at h
  simpa only [inv_smul_smul₀ (by norm_num : (2:ℂ) ≠ 0)] using h

omit [Algebra ℂ R] in
theorem offDiagonal {i j : ι} (hij : i ≠ j) : F.a i * F.a j = -(F.a j * F.a i) := by
  apply antiZero
  rw [F.aa]
  simp [diag, hij]

/-- In the lifted representation bᵢ = i Bᵢ aᵢ. The B operators below
include the identity on the external Clifford space. -/
theorem physicalCoefficient {i j : ι} (hij : i ≠ j) (X Y : R)
    (hi : F.b i = Complex.I • (X * F.a i))
    (hj : F.b j = Complex.I • (Y * F.a j))
    (hiy : F.a i * Y = Y * F.a i) (hjx : F.a j * X = X * F.a j) :
    coefficient F i j = ((2:ℂ)⁻¹ • (X*Y - Y*X)) * (F.a i * F.a j) := by
  have prod (A B : R) : (Complex.I • A)*(Complex.I • B) = -(A*B) := by
    rw [smul_mul_assoc, mul_smul_comm, smul_smul, Complex.I_mul_I, neg_smul, one_smul]
  have hab : X * F.a i * (Y * F.a j) = X * Y * (F.a i * F.a j) := by
    rw [mul_assoc X, ← mul_assoc (F.a i) Y, hiy]; noncomm_ring
  have hba : Y * F.a j * (X * F.a i) = -(Y * X * (F.a i * F.a j)) := by
    rw [mul_assoc Y, ← mul_assoc (F.a j) X, hjx, offDiagonal F hij]; noncomm_ring
  have hzero : diag R i j = 0 := by simp [diag, hij]
  rw [coefficientFormula, hzero, zero_sub, anti, hi, hj, prod, prod, hab, hba,
    ← smul_neg, smul_mul_assoc]
  congr 1
  noncomm_ring

theorem physicalSquare {i j : ι} (hij : i ≠ j) (X Y : R)
    (hi : F.b i = Complex.I • (X * F.a i))
    (hj : F.b j = Complex.I • (Y * F.a j))
    (hix : F.a i * X = -(X * F.a i)) (hjy : F.a j * Y = -(Y * F.a j))
    (hiy : F.a i * Y = Y * F.a i) (hjx : F.a j * X = X * F.a j) :
    coefficient F i j * coefficient F i j =
        -(((2:ℂ)⁻¹ • (X*Y - Y*X)) * ((2:ℂ)⁻¹ • (X*Y - Y*X))) := by
  let J := F.a i * F.a j
  let D := (2:ℂ)⁻¹ • (X*Y - Y*X)
  have jx : anti J X = 0 := by
    unfold anti J
    rw [mul_assoc, hjx, ← mul_assoc, hix, neg_mul, mul_assoc, neg_add_cancel]
  have jy : anti J Y = 0 := by
    unfold anti J
    rw [mul_assoc, hjy, mul_neg, ← mul_assoc, hiy, mul_assoc, neg_add_cancel]
  have dj : D * J = J * D := by
    unfold D
    rw [smul_mul_assoc, mul_smul_comm, sub_mul, mul_sub, oddProduct jx jy, oddProduct jy jx]
  have jj : J*J = -1 := by
    unfold J
    rw [mul_assoc, ← mul_assoc (F.a j), offDiagonal F hij.symm, neg_mul, mul_neg,
      mul_assoc (F.a i) (F.a j), signSquare, mul_one, signSquare]
  rw [physicalCoefficient F hij X Y hi hj hiy hjx]
  change D*J*(D*J) = -(D*D)
  rw [mul_assoc D J, ← mul_assoc J D, ← dj, mul_assoc D J J, jj, mul_neg_one, mul_neg]

/-- The projection of the i-th initial sign onto the terminal frame over a finite set. -/
noncomputable def projected (F : Frame ι R) (i : ι) (s : Finset ι) :=
  ∑ j ∈ s, coefficient F i j * F.l j

theorem projectionSquare (i : ι) (s : Finset ι) :
    projected F i s * projected F i s = ∑ j ∈ s, coefficient F i j * coefficient F i j := by
  let f := fun j => coefficient F i j * F.l j
  have twiceSq : projected F i s * projected F i s + projected F i s * projected F i s =
      ∑ j ∈ s, ∑ k ∈ s, anti (f j) (f k) := by
    unfold anti projected f
    simp only [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
  have pair (j k : ι) : anti (f j) (f k) =
      coefficient F i j * coefficient F i k * (2 * diag R j k) := by
    rw [← terminalClifford]
    unfold f anti
    calc
      _ = coefficient F i j * (F.l j * coefficient F i k) * F.l k +
        coefficient F i k * (F.l k * coefficient F i j) * F.l j := by noncomm_ring
      _ = _ := by
        rw [← commutesL F i k j, ← commutesL F i j k, ← mul_assoc, ← mul_assoc
          (coefficient F i k) (coefficient F i j), commutesCoefficients F i k i j]
        noncomm_ring
  have row (j : ι) (hj : j ∈ s) :
      (∑ k ∈ s, anti (f j) (f k)) =
      coefficient F i j * coefficient F i j + coefficient F i j * coefficient F i j := by
    rw [Finset.sum_eq_single_of_mem j hj, pair, diag, ite_eq_left rfl, mul_one, mul_two]
    intro k _ hk
    rw [pair]
    simp [diag, Ne.symm hk]
  rw [Finset.sum_congr rfl row, Finset.sum_add_distrib, ← two_smul ℂ, ← two_smul ℂ] at twiceSq
  apply_fun (fun z : R => (2:ℂ)⁻¹ • z) at twiceSq
  simpa only [inv_smul_smul₀ (by norm_num : (2:ℂ) ≠ 0)] using twiceSq

theorem rowRemainder (i : ι) (s : Finset ι) :
    (F.a i - projected F i s) * (F.a i - projected F i s) =
    1 - ∑ j ∈ s, coefficient F i j * coefficient F i j := by
  have cross : F.a i * projected F i s + projected F i s * F.a i =
      (∑ j ∈ s, coefficient F i j * coefficient F i j) +
      (∑ j ∈ s, coefficient F i j * coefficient F i j) := by
    unfold projected
    rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j _
    rw [← mul_assoc (F.a i), ← commutesA, mul_assoc, mul_assoc, ← mul_add,
      ← mul_add, doubled]
    rfl
  rw [sub_mul, mul_sub, mul_sub, signSquare, projectionSquare]
  calc
    _ = 1 - (F.a i * projected F i s + projected F i s * F.a i) +
       ∑ j ∈ s, coefficient F i j * coefficient F i j := by abel
    _ = _ := by rw [cross]; abel

section Hilbert
open scoped InnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable (G : Frame ι (Module.End ℂ E))

theorem symmetricCoefficient {i j : ι} (ha : (G.a i).IsSymmetric)
    (hl : (G.l j).IsSymmetric) : (coefficient G i j).IsSymmetric := by
  intro x y
  have h : ⟪anti (G.a i) (G.l j) x, y⟫_ℂ = ⟪x, anti (G.a i) (G.l j) y⟫_ℂ := by
    unfold anti
    rw [LinearMap.add_apply, LinearMap.add_apply, mul_apply_eq_comp, mul_apply_eq_comp,
      mul_apply_eq_comp, mul_apply_eq_comp, inner_add_left, inner_add_right,
      ha, hl, hl, ha, add_comm]
  unfold coefficient
  rw [LinearMap.smul_apply, LinearMap.smul_apply, inner_smul_left, inner_smul_right, h]
  rw [map_inv₀, map_ofNat]

theorem symmetricProjection {i : ι} (ha : (G.a i).IsSymmetric)
    (hl : ∀ j, (G.l j).IsSymmetric) (s : Finset ι) : (projected G i s).IsSymmetric := by
  unfold projected
  induction s using Finset.induction_on with
  | empty =>
    rw [Finset.sum_empty]
    intro x y
    simp
  | @insert j s hj ih =>
    rw [Finset.sum_insert hj]
    apply LinearMap.IsSymmetric.add _ ih
    intro x y
    rw [mul_apply_eq_comp, symmetricCoefficient G ha (hl j), hl j,
      ← mul_apply_eq_comp (G.l j), ← commutesL]

theorem rowIdentity {i : ι} (ha : (G.a i).IsSymmetric)
    (hl : ∀ j, (G.l j).IsSymmetric) (s : Finset ι) (x : E) :
    ‖(G.a i - projected G i s) x‖ ^ 2 + (∑ j ∈ s, ‖coefficient G i j x‖ ^ 2) = ‖x‖ ^ 2 := by
  have hsum : (∑ j ∈ s, ‖coefficient G i j x‖ ^ 2) =
      RCLike.re ⟪x, (∑ j ∈ s, coefficient G i j * coefficient G i j) x⟫_ℂ := by
    rw [LinearMap.sum_apply, inner_sum, map_sum]
    apply Finset.sum_congr rfl
    intro j _
    rw [norm_sq_eq_re_inner (𝕜 := ℂ), symmetricCoefficient G ha (hl j), mul_apply_eq_comp]
  have hd := ha.sub (symmetricProjection G ha hl s)
  rw [hsum, norm_sq_eq_re_inner (𝕜 := ℂ), hd, ← mul_apply_eq_comp, rowRemainder,
    LinearMap.sub_apply, one_apply_eq_self, inner_sub_right, map_sub, sub_add_cancel,
    norm_sq_eq_re_inner (𝕜 := ℂ)]

theorem rowBound {i : ι} (ha : (G.a i).IsSymmetric)
    (hl : ∀ j, (G.l j).IsSymmetric) (s : Finset ι) (x : E) :
    (∑ j ∈ s, ‖coefficient G i j x‖ ^ 2) ≤ ‖x‖ ^ 2 := by
  rw [← rowIdentity G ha hl s x]
  exact le_add_of_nonneg_left (sq_nonneg _)
end Hilbert

end Network397
#print axioms Network397.antiSymm
#print axioms Network397.antiZero
#print axioms Network397.diagCommutes
#print axioms Network397.oddProduct
#print axioms Network397.evenPair
#print axioms Network397.derivativeAnti
#print axioms Network397.crossIdentity
#print axioms Network397.derivativeZero
#print axioms Network397.derivativeCommutes
#print axioms Network397.doubled
#print axioms Network397.coefficientFormula
#print axioms Network397.symmetric
#print axioms Network397.conserved
#print axioms Network397.commutesA
#print axioms Network397.commutesB
#print axioms Network397.commutesL
#print axioms Network397.commutesCoefficients
#print axioms Network397.zeroDiagonal
#print axioms Network397.terminalClifford
#print axioms Network397.sumFrame
#print axioms Network397.differenceFrame
#print axioms Network397.crossedFrames
#print axioms Network397.commutesH
#print axioms Network397.signSquare
#print axioms Network397.offDiagonal
#print axioms Network397.physicalCoefficient
#print axioms Network397.physicalSquare
#print axioms Network397.projectionSquare
#print axioms Network397.rowRemainder
#print axioms Network397.symmetricCoefficient
#print axioms Network397.symmetricProjection
#print axioms Network397.rowIdentity
#print axioms Network397.rowBound
