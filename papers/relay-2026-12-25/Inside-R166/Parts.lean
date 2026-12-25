import Mathlib.Analysis.Complex.Basic
import Mathlib.RingTheory.UniqueFactorizationDomain.Nat
import Mathlib.Analysis.Complex.Order
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Trace
import Mathlib.RingTheory.UniqueFactorizationDomain.Multiplicity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Matrix Kronecker
open scoped ComplexOrder

namespace Parts

def pair {ι : Type*} (A : Matrix ι ι ℂ) := A ⊗ₖ Aᴴᵀ

theorem pairMul {ι : Type*} [Fintype ι] (A B : Matrix ι ι ℂ) :
    pair (A*B) = pair A * pair B := by
  unfold pair
  rw [conjTranspose_mul, transpose_mul, mul_kronecker_mul]

theorem pairEcho {ι : Type*} (A : Matrix ι ι ℂ) :
    pair Aᴴ = (pair A)ᴴ := by
  unfold pair
  rw [conjTranspose_kronecker]
  have h : Aᴴᵀᴴ = Aᵀ := by ext; simp
  rw [conjTranspose_conjTranspose,h]

theorem pairTrace {ι : Type*} [Fintype ι] (A : Matrix ι ι ℂ) :
    (pair A).trace = A.trace * star A.trace := by
  unfold pair
  rw [trace_kronecker,trace_transpose,trace_conjTranspose]

theorem same {ι : Type*} [Fintype ι] [DecidableEq ι] (A B : Matrix ι ι ℂ)
    (h : (Aᴴ*A).trace - (Aᴴ*B).trace - ((Bᴴ*A).trace - (Bᴴ*B).trace) = 0) : A = B := by
  apply sub_eq_zero.mp
  rw [← trace_conjTranspose_mul_self_eq_zero_iff]
  rw [conjTranspose_sub,sub_mul,mul_sub,mul_sub,trace_sub,trace_sub,trace_sub]
  exact h

theorem whole {ι : Type*} [Fintype ι] [DecidableEq ι] (A : Matrix ι ι ℂ)
    (e : A*A=A) : ∃ k : ℕ, A.trace = k := by
  have idem : IsIdempotentElem A.mulVecLin := by
    change A.mulVecLin.comp A.mulVecLin = A.mulVecLin
    rw [← Matrix.mulVecLin_mul,e]
  exact ⟨_, A.trace_mulVecLin_eq.symm.trans ((LinearMap.isProj_range_iff_isIdempotentElem _).mpr idem).trace⟩

theorem average {ι G : Type*} [Fintype ι] [DecidableEq ι] [Group G] [Fintype G]
    (T : G → Matrix ι ι ℂ) (prod : ∀ g h, T g * T h = T (g*h))
    (ch : ∀ g, g ≠ 1 → (T g).trace = 0) :
    ∃ k : ℕ, (T 1).trace = (Fintype.card G:ℂ) * k := by
  classical
  let A := ∑ g, T g
  let c := (Fintype.card G:ℂ)
  have nc : c ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  have row (g : G) : T g * A = A := by
    unfold A
    rw [Finset.mul_sum]
    simp_rw [prod]
    exact Equiv.sum_comp (Equiv.mulLeft g) T
  have sq : A * A = c • A := by
    calc
      _ = ∑ g, T g * A := Finset.sum_mul _ _ _
      _ = c • A := by simp only [row,Finset.sum_const,Finset.card_univ,c,Nat.cast_smul_eq_nsmul]
  have e : (c⁻¹ • A) * (c⁻¹ • A) = c⁻¹ • A := by
    rw [smul_mul_assoc,mul_smul_comm,sq,← mul_smul c⁻¹ c,inv_mul_cancel₀ nc,one_smul]
  obtain ⟨k,h⟩ := whole _ e
  have eq : A.trace = (T 1).trace := by
    unfold A
    rw [trace_sum,Finset.sum_eq_single 1]
    · exact fun g _ gn => ch g gn
    · simp
  rw [trace_smul,eq,smul_eq_mul] at h
  refine ⟨k,?_⟩
  change _ = c * (k:ℂ)
  rw [← h,← mul_assoc,mul_inv_cancel₀ nc,one_mul]

theorem square {a b : ℕ} (h : a^2 ∣ b^2) : a ∣ b :=
  (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp h

section Table
variable {M G : Type*} [Monoid M] [StarMul M] [Group G] [Fintype G]

def power (W : M → ℂ) (x : M) := W x * star (W x)

/-- A residual built only from four squared trace readings. -/
def defect (W : M → ℂ) (x y : M) :=
  power W (star x*x) - power W (star x*y) -
  (power W (star y*x) - power W (star y*y))

theorem table {D : ℕ} (W : M → ℂ)
    (U : M →* Matrix (Fin D) (Fin D) ℂ)
    (echo : ∀ g, U (star g) = (U g)ᴴ)
    (readout : ∀ g, (U g).trace = W g)
    (f : G → M) (unit : f 1 = 1)
    (dark : ∀ g, g ≠ 1 → power W (f g)=0)
    (close : ∀ g h, defect W (f g * f h) (f (g*h)) = 0) :
    Fintype.card G ∣ D^2 := by
  let T (g : M) := pair (U g)
  have tr (g : M) : (T g).trace = power W g := by
    unfold T power
    rw [pairTrace,readout]
  have inner (x y : M) : ((T x)ᴴ * T y).trace = power W (star x*y) := by
    rw [← tr]
    unfold T
    rw [map_mul,echo,pairMul,pairEcho]
  have mul (g h : G) : T (f g) * T (f h) = T (f (g*h)) := by
    have a : T (f g) * T (f h) = T (f g * f h) := by unfold T; rw [map_mul,pairMul]
    rw [a]
    apply same
    simp only [inner]
    exact close g h
  obtain ⟨k,hk⟩ := average (fun g => T (f g)) mul (fun g ne => (tr _).trans (dark g ne))
  have w1 : W 1 = D := by rw [← readout,map_one,trace_one,Fintype.card_fin]
  rw [unit,tr,power,w1,star_natCast,← pow_two] at hk
  exact ⟨k,by exact_mod_cast hk⟩

end Table

end Parts
#print axioms Parts.pairMul
#print axioms Parts.pairEcho
#print axioms Parts.pairTrace
#print axioms Parts.same
#print axioms Parts.whole
#print axioms Parts.average
#print axioms Parts.square
#print axioms Parts.table
