import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Inside540

set_option maxRecDepth 3000
set_option maxHeartbeats 3000000

def H (k t j : ℕ) : ℕ := t.choose j * (13-t).choose (k-j)

def project (k : ℕ) (w : List ℕ) (j : ℕ) : ℕ :=
  ((List.range 14).map fun t => w[t]! * H k t j).sum

def mass (k j : ℕ) : ℕ := k.choose j * 27^j * 101^(k-j)

def score (k t : ℕ) (g : List ℤ) : ℤ :=
  ((List.range (k+1)).map fun j => (H k t j : ℤ) * g[j]!).sum

def reference (k : ℕ) (g : List ℤ) : ℤ :=
  ((List.range (k+1)).map fun j => (mass k j : ℤ) * g[j]!).sum

def weights7 : List ℕ :=
  [49515004105703,126656176491117,347192749993635,88070145794631,
   319420192336245,0,41655494024001,12641717091861,0,0,0,0,0,10938650103]
def weights8 : List ℕ :=
  [3334536314943817,11313980063208342,19235548144690956,16342302596677200,
   14635968235051878,3404657972620476,3562735863345516,0,210912101632089,
   16952745757662,0,0,0,0]
def dual7 : List ℤ := [245,-210,245,-392,882,-2500,8250,0]
def dual8 : List ℤ := [168,-105,90,-105,168,-378,1260,-5929,43120]
def test8 : List ℤ := [161,70,135,70,161,0,315,0,273]

theorem seven_matches : ∀ j : Fin 8, project 7 weights7 j.val * 128^7 =
    weights7.sum * (13:ℕ).choose 7 * mass 7 j.val := by decide

theorem eight_matches : ∀ j : Fin 9, project 8 weights8 j.val * 128^8 =
    weights8.sum * (13:ℕ).choose 8 * mass 8 j.val := by decide

theorem seven_bounds : ∀ t : Fin 14, score 7 t.val dual7 ≥
    if t.val = 0 then 245 * ((13:ℕ).choose 7 : ℤ) else 0 := by decide

theorem eight_bounds : ∀ t : Fin 14, score 8 t.val dual8 ≥
    if t.val = 0 then 168 * ((13:ℕ).choose 8 : ℤ) else 0 := by decide

theorem seven_sharp :
    reference 7 dual7 * (weights7.sum : ℤ) = 245 * 128^7 * (weights7[0]! : ℤ) ∧
    20 * weights7[0]! > weights7.sum ∧ weights7.sum = 985162418487296 := by decide

theorem eight_sharp :
    reference 8 dual8 * (weights8.sum : ℤ) = 168 * 128^8 * (weights8[0]! : ℤ) ∧
    20 * weights8[0]! < weights8.sum ∧ weights8.sum = 72057594037927936 := by decide

theorem noisy_rows : ∀ t : Fin 14, score 8 t.val test8 ≥
    (if t.val = 0 then 161 else 105) * ((13:ℕ).choose 8 : ℤ) := by decide

theorem noisy_mean : reference 8 test8 * 202661983231672320 =
    69274404111000977 * 315 * 128^8 := by decide

theorem noisy_threshold (q a v : ℝ) (witness : 1/3 + (8/45)*q ≤ a)
    (error : a ≤ 69274404111000977/202661983231672320 + v)
    (budget : v < 405150752523307/1013309916158361600) :
    1 - q/2 > 39/40 := by
  linarith

def test9 : List ℤ := [210,0,105,30,105,12,138,0,112,210]

theorem ninth_rows : ∀ t : Fin 14, 13 * score 9 t.val test9 ≥
    (if t.val = 0 then 13 else 4) * 210 * ((13:ℕ).choose 9 : ℤ) := by decide

theorem ninth_mean : reference 9 test9 * 9223372036854775808 =
    3136083354938557601 * 210 * 128^9 := by decide

theorem ninth_threshold (q a v : ℝ) (witness : 4/13 + (9/13)*q ≤ a)
    (error : a ≤ 3136083354938557601/9223372036854775808 + v)
    (budget : v < 1374609749012517663/599519182395560427520) :
    1 - q/2 > 39/40 := by
  linarith

open Finset

theorem score_bound {n m : ℕ} (w : Fin (n+1) → ℝ) (h : Fin (n+1) → Fin m → ℝ)
    (g : Fin m → ℝ) (p : Fin m → ℝ) (a b : ℝ)
    (nn : ∀ x, 0 ≤ w x) (total : ∑ x, w x = 1)
    (law : ∀ j, p j = ∑ x, w x * h x j)
    (rows : ∀ x, a + (if x = 0 then b else 0) ≤ ∑ j, h x j * g j) :
    a + w 0 * b ≤ ∑ j, p j * g j := by
  calc
    _ = ∑ x, w x * (a + (if x = 0 then b else 0)) := by
      simp [mul_add, sum_add_distrib, ← sum_mul, total, mul_ite]
    _ ≤ ∑ x, w x * ∑ j, h x j * g j :=
      sum_le_sum (fun x _ => mul_le_mul_of_nonneg_left (rows x) (nn x))
    _ = _ := by
      simp_rw [mul_sum, ← mul_assoc, law, sum_mul]
      rw [sum_comm]

theorem tv_bound {n : ℕ} (p r g : Fin n → ℝ) (lo : ∀ j, 0 ≤ g j)
    (hi : ∀ j, g j ≤ 1) :
    ∑ j, p j * g j ≤ (∑ j, r j * g j) + ∑ j, max (p j - r j) 0 := by
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro j _
  have u := mul_le_mul_of_nonneg_right (le_max_left (p j - r j) 0) (lo j)
  have v := mul_le_mul_of_nonneg_left (hi j) (le_max_right (p j - r j) 0)
  linarith

theorem averaged_bound (q s b e : ℝ) (bound : q ≤ b)
    (performance : 1 - q/2 - e ≤ s) : 1 - b/2 - e ≤ s := by
  linarith

theorem selector_fill (q p : ℝ) (survival : 0 < 1-q) (hp : 0 ≤ p)
    (budget : p ≤ 1-q) : 0 ≤ p/(1-q) ∧ p/(1-q) ≤ 1 ∧
    (1-q)*(p/(1-q)) = p := by
  refine ⟨div_nonneg hp survival.le, (div_le_one survival).2 budget, ?_⟩
  exact mul_div_cancel₀ p survival.ne'

theorem selector_break : 1 - (101/128:ℝ)^8 / 2 < 39/40 := by norm_num

end Inside540

#print axioms Inside540.seven_matches
#print axioms Inside540.eight_matches
#print axioms Inside540.seven_bounds
#print axioms Inside540.eight_bounds
#print axioms Inside540.seven_sharp
#print axioms Inside540.eight_sharp
#print axioms Inside540.noisy_rows
#print axioms Inside540.noisy_mean
#print axioms Inside540.noisy_threshold
#print axioms Inside540.ninth_rows
#print axioms Inside540.ninth_mean
#print axioms Inside540.ninth_threshold
#print axioms Inside540.score_bound
#print axioms Inside540.tv_bound
#print axioms Inside540.averaged_bound
#print axioms Inside540.selector_fill
#print axioms Inside540.selector_break
