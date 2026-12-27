import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record279
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

section
variable {D : ℕ} {X Y Z : Type}
variable (E : X → Fin (D+1)) (F : Y → Fin (D+1)) (G : Z → Fin (D+1))
local notation "B" => Fin (2*D+1)
def pos (t e : Fin (D+1)) : B := ⟨D + t.val - e.val, by omega⟩

theorem pos_total (t e : Fin (D+1)) : e.val + (pos t e).val = D + t.val := by
  simp only [pos]
  omega

theorem pos_determines (t e : Fin (D+1)) (b : B) :
    (e.val + b.val = D+t.val) ↔ b = pos t e := by
  have hp := pos_total t e
  exact ⟨fun h => Fin.ext (by omega),fun h => h ▸ hp⟩

def charged (A : Matrix Y X ℂ) : Matrix (Y × B) (X × B) ℂ :=
  Matrix.of fun y x =>
    if (F y.1).val + y.2.val = (E x.1).val + x.2.val ∧
      D ≤ (E x.1).val + x.2.val ∧ (E x.1).val + x.2.val ≤ 2*D
    then A y.1 x.1 else 0

theorem conserves (A : Matrix Y X ℂ) (y : Y × B) (x : X × B)
    (h : charged E F A y x ≠ 0) :
    (F y.1).val + y.2.val = (E x.1).val + x.2.val := by
  simp only [charged,Matrix.of_apply] at h
  split at h
  · exact (by assumption : (F y.1).val + y.2.val = (E x.1).val + x.2.val ∧
        D ≤ (E x.1).val + x.2.val ∧ (E x.1).val + x.2.val ≤ 2*D).1
  · contradiction

theorem column (A : Matrix Y X ℂ) (t : Fin (D+1)) (x : X) (y : Y) (b : B) :
    charged E F A (y,b) (x,pos t (E x)) = if b = pos t (F y) then A y x else 0 := by
  have hl : D ≤ D+t.val := by omega
  have hu : D+t.val ≤ 2*D := by omega
  simp only [charged, Matrix.of_apply, pos_total,hl,hu,and_true,pos_determines]

theorem encoded (A : Matrix Y X ℂ) (t : Fin (D+1)) (x : X) (y : Y) :
    charged E F A (y,pos t (F y)) (x,pos t (E x)) = A y x := by
  rw [column, ite_eq_left rfl]

theorem runs [Fintype Y] (A : Matrix Y X ℂ) (C : Matrix Z Y ℂ) (t : Fin (D+1)) (x : X) (z : Z) (b : B) :
    (charged F G C * charged E F A) (z,b) (x,pos t (E x)) =
    charged E G (C*A) (z,b) (x,pos t (E x)) := by
  rw [Matrix.mul_apply,Fintype.sum_prod_type,column]
  simp only [column,mul_ite,mul_zero,Finset.sum_ite_eq',Finset.mem_univ,ite_true]
  split <;> simp_all [Matrix.mul_apply]

theorem all_sectors [Fintype Y] (A : Matrix Y X ℂ) (C : Matrix Z Y ℂ) :
    charged F G C * charged E F A = charged E G (C*A) := by
  ext ⟨z,b⟩ ⟨x,a⟩
  by_cases band : D ≤ (E x).val+a.val ∧ (E x).val+a.val ≤ 2*D
  · let t : Fin (D+1) := ⟨(E x).val+a.val-D,by omega⟩
    have ha : a = pos t (E x) := (pos_determines _ _ _).mp (by simp only [t]; omega)
    rw [ha]
    exact runs E F G A C t x z b
  · simp only [Matrix.mul_apply,charged,Matrix.of_apply,band,and_false,ite_false,
      mul_zero,Finset.sum_const_zero]

theorem echo (A : Matrix Y X ℂ) :
    (charged E F A)ᴴ = charged F E Aᴴ := by
  ext ⟨x,a⟩ ⟨y,b⟩
  simp only [Matrix.conjTranspose_apply,charged,Matrix.of_apply,apply_ite,star_zero]
  split_ifs <;> first | rfl | omega

theorem preserves [Fintype Y] (A : Matrix Y X ℂ) [DecidableEq X] (h : Aᴴ * A = 1) :
    (charged E F A)ᴴ * charged E F A = charged E E 1 := by
  rw [echo,all_sectors,h]
end

section
variable {I H : Type} [Fintype I] [Fintype H]
def quad (M : I → I → ℝ) (x : I → ℝ) : ℝ := ∑ i, ∑ j, M i j * x i * x j
def defect (M : I → I → ℝ) (a r : I → ℝ) : ℝ :=
  ∑ i, ∑ j, M i j * a i * a j * (r i - r j)^2

theorem rows (M : I → I → ℝ) (a r : I → ℝ) (ha : ∀ i, ∑ j, M i j * a j = a i) :
    ∑ i, ∑ j, M i j * a i * a j * (r i)^2 = ∑ i, (a i * r i)^2 := by
  apply Finset.sum_congr rfl
  intro i _
  calc
   _ = (∑ j, M i j * a j) * (a i * (r i)^2) := by
     rw [Finset.sum_mul]
     apply Finset.sum_congr rfl
     intro j _
     ring
   _ = _ := by rw [ha]; ring

theorem loss (M : I → I → ℝ) (a r : I → ℝ) (ha : ∀ i, ∑ j, M i j * a j = a i)
    (hs : ∀ i j, M i j = M j i) :
    defect M a r = 2 * ((∑ i, (a i * r i)^2) - quad M (fun i => a i * r i)) := by
  have h := rows M a r ha
  have k : ∑ i, ∑ j, M i j * a i * a j * (r j)^2 = ∑ i, (a i * r i)^2 := by
    rw [Finset.sum_comm,← h]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    rw [hs j i]
    ring
  calc
   _ = (∑ i, ∑ j, M i j * a i * a j * (r i)^2) +
       (∑ i, ∑ j, M i j * a i * a j * (r j)^2) -
       2 * quad M (fun i => a i * r i) := by
     unfold defect quad
     simp only [Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
     apply Finset.sum_congr rfl
     intro i _
     apply Finset.sum_congr rfl
     intro j _
     ring
   _ = _ := by rw [h,k]; ring

theorem defect_nonneg (M : I → I → ℝ) (a r : I → ℝ) (hm : ∀ i j, 0 ≤ M i j)
    (hp : ∀ i, 0 < a i) : 0 ≤ defect M a r := by
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
    mul_nonneg (mul_nonneg (mul_nonneg (hm i j) (hp i).le) (hp j).le) (sq_nonneg _)

theorem spectral (M : I → I → ℝ) (a x : I → ℝ) (ha : ∀ i, ∑ j, M i j * a j = a i)
    (hs : ∀ i j, M i j = M j i) (hm : ∀ i j, 0 ≤ M i j)
    (hp : ∀ i, 0 < a i) : quad M x ≤ ∑ i, (x i)^2 := by
  let r := fun i => x i / a i
  have h : ∀ i, a i * r i = x i := fun i => mul_div_cancel₀ _ (hp i).ne'
  have eq := loss M a r ha hs
  simp only [h] at eq
  linarith [defect_nonneg M a r hm hp]

theorem certificate (M : I → I → ℝ) (a x : I → ℝ) (ha : ∀ i, ∑ j, M i j * a j = a i)
    (hs : ∀ i j, M i j = M j i) (hm : ∀ i j, 0 ≤ M i j)
    (hp : ∀ i, 0 < a i) (unit : ∑ i, (x i)^2 = 1)
    (w c : H → ℝ) (coeff : ∀ g, 0 ≤ w g)
    (mix : ∑ g, w g * c g = quad M x) (v : ℝ) (lower : ∀ g, v ≤ c g) :
    (∑ g, w g) * v ≤ 1 := by
  rw [Finset.sum_mul,← unit]
  refine le_trans ?_ (spectral M a x ha hs hm hp)
  rw [← mix]
  exact Finset.sum_le_sum fun g _ => mul_le_mul_of_nonneg_left (lower g) (coeff g)

theorem dual_next (w u v : I → ℝ) (hw : ∀ i, 0 ≤ w i) (hv : ∀ i, u i ≤ v i)
    {b : ℝ} (h : ∑ i, w i * v i < b) : 0 < b - ∑ i, w i * u i := by
  exact sub_pos.mpr (lt_of_le_of_lt
    (Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hv i) (hw i)) h)
end

section
open Finset
def bin : ℕ → ℝ
| 0 => 1
| n+1 => ((n:ℝ)+1/2)*bin n / (n+1:ℝ)

theorem bin_pos (n : ℕ) : 0 < bin n := by
  induction n with
  | zero => simp [bin]
  | succ n h => rw [bin]; positivity

theorem bin_rec (n : ℕ) : ((n:ℝ)+1)*bin (n+1) = ((n:ℝ)+1/2)*bin n := by
  rw [bin, mul_div_cancel₀ _ (by positivity)]

theorem bin_down : StrictAnti bin := by
  apply strictAnti_nat_of_succ_lt
  intro n
  apply lt_of_mul_lt_mul_left _ (by positivity : (0:ℝ) ≤ (n:ℝ)+1)
  rw [bin_rec]
  linarith [bin_pos n]

def convolution (n : ℕ) : ℝ := ∑ p ∈ antidiagonal n, bin p.1 * bin p.2
theorem step_conv (n : ℕ) : ((n:ℝ)+1)*convolution (n+1) = ((n:ℝ)+1)*convolution n := by
  unfold convolution
  calc
   _ = (∑ p ∈ antidiagonal (n+1), (p.1:ℝ)*bin p.1 * bin p.2) +
      (∑ p ∈ antidiagonal (n+1), (p.2:ℝ)*bin p.2 * bin p.1) := by
     rw [Finset.mul_sum,← Finset.sum_add_distrib]
     apply Finset.sum_congr rfl
     intro p hp
     have he : (p.1:ℝ) + p.2 = (n:ℝ)+1 := by exact_mod_cast Finset.mem_antidiagonal.mp hp
     rw [← he]
     ring
   _ = _ := by
     rw [Finset.Nat.sum_antidiagonal_succ, Finset.Nat.sum_antidiagonal_succ']
     simp only [Nat.cast_zero, zero_mul, zero_add,Nat.cast_add,Nat.cast_one,bin_rec]
     rw [Finset.mul_sum,← Finset.sum_add_distrib]
     apply Finset.sum_congr rfl
     intro p hp
     have he : (p.1:ℝ) + p.2 = (n:ℝ) := by exact_mod_cast Finset.mem_antidiagonal.mp hp
     rw [← he]
     ring

theorem unit_conv (n : ℕ) : convolution n = 1 := by
  induction n with
  | zero => simp [convolution, bin]
  | succ n h =>
    exact (mul_left_cancel₀ (by positivity : (n:ℝ)+1 ≠ 0) (step_conv n)).trans h

def mirror (L i : ℕ) := bin (min i (L-i))
theorem floor_all (L r : ℕ) :
    1 ≤ ∑ p ∈ antidiagonal r, mirror L p.1 * mirror L p.2 := by
  rw [← unit_conv r]
  apply Finset.sum_le_sum
  intro p _
  exact mul_le_mul (bin_down.antitone (min_le_left _ _))
    (bin_down.antitone (min_le_left _ _)) (bin_pos _).le (bin_pos _).le

theorem flat_long (L r : ℕ) (h : 2*r ≤ L) :
    ∑ p ∈ antidiagonal r, mirror L p.1 * mirror L p.2 = 1 := by
  rw [← unit_conv r]
  apply Finset.sum_congr rfl
  intro p hp
  have he := Finset.mem_antidiagonal.mp hp
  have h1 : p.1 ≤ L-p.1 := by omega
  have h2 : p.2 ≤ L-p.2 := by omega
  rw [mirror, mirror,min_eq_left h1, min_eq_left h2]
end

end

#print axioms pos_total
#print axioms pos_determines
#print axioms conserves
#print axioms column
#print axioms encoded
#print axioms runs
#print axioms all_sectors
#print axioms echo
#print axioms preserves
#print axioms rows
#print axioms loss
#print axioms defect_nonneg
#print axioms spectral
#print axioms certificate
#print axioms dual_next
#print axioms bin_pos
#print axioms bin_rec
#print axioms bin_down
#print axioms step_conv
#print axioms unit_conv
#print axioms floor_all
#print axioms flat_long
end Record279
