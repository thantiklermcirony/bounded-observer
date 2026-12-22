import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

noncomputable section
open Finset
namespace SplitPath

def fall (d : ℕ) (t x : ℝ) := ∏ j ∈ range d, (t+(j:ℝ)-x)
def stay (d : ℕ) (x z : ℝ) := (1+x-z)/(d+1)

theorem forward (d : ℕ) (t x : ℝ) :
    fall (d+1) t x = fall d t x * (t+d-x) := by
  rw [fall,prod_range_succ,fall]

theorem jump (d : ℕ) (t x : ℝ) :
    fall (d+1) t (x+1) = fall d t x * (t-x-1) := by
  rw [fall,prod_range_succ',fall]
  congr 1
  · apply prod_congr rfl
    intro j _
    push_cast
    ring
  · push_cast
    ring

theorem multiply (d : ℕ) (t x z : ℝ) :
    stay d x z * fall (d+1) t x + (1-stay d x z) * fall (d+1) t (x+1) =
    fall d t x * (t-z) := by
  rw [forward,jump,stay]
  have hn : (d:ℝ)+1 ≠ 0 := by have := Nat.cast_nonneg (α:=ℝ) d; linarith
  field_simp
  ring

-- b factors start at one node. After r splits the sites are a,...,a+r.
theorem chances (b r i : ℕ) (a z : ℝ) (hi : i ≤ r)
    (lo : a-b < z) (up : z < a+1) :
    0 < stay (b+r) (a+i) z ∧ stay (b+r) (a+i) z < 1 := by
  have hi' : (i:ℝ) ≤ r := by exact_mod_cast hi
  have : (0:ℝ) ≤ i := Nat.cast_nonneg _
  have hb : (0:ℝ) ≤ b := Nat.cast_nonneg _
  unfold stay
  push_cast
  constructor
  · exact div_pos (by linarith) (by linarith)
  · exact (div_lt_one (by linarith : (0:ℝ) < b+r+1)).mpr (by linarith)

def split (r : ℕ) (p w : ℕ → ℝ) (i : ℕ) :=
  (if i ≤ r then w i * p i else 0) +
  (if i = 0 then 0 else w (i-1) * (1-p (i-1)))

theorem transfer (r : ℕ) (p w f : ℕ → ℝ) :
    (∑ i ∈ range (r+2), split r p w i * f i) =
    ∑ i ∈ range (r+1), w i * (p i * f i + (1-p i)*f (i+1)) := by
  simp only [split,add_mul,sum_add_distrib]
  rw [sum_range_succ _ (r+1),sum_range_succ' _ (r+1)]
  simp only [Nat.not_succ_le_self, ↓reduceIte, zero_mul,add_zero,Nat.succ_ne_zero,
    Nat.add_sub_cancel]
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  rw [ite_eq_left (Nat.le_of_lt_succ (mem_range.mp hi))]
  ring

theorem positive (r : ℕ) (p w : ℕ → ℝ)
    (hp : ∀ i ≤ r, 0 < p i ∧ p i < 1)
    (hw : ∀ i ≤ r, 0 < w i) (i : ℕ) (hi : i ≤ r+1) :
    0 < split r p w i := by
  cases i with
  | zero => simpa [split] using mul_pos (hw 0 (by omega)) (hp 0 (by omega)).1
  | succ j =>
    have hj : j ≤ r := by omega
    have h := mul_pos (hw j hj) (sub_pos.mpr (hp j hj).2)
    simp only [split,Nat.succ_ne_zero, ↓reduceIte, Nat.succ_sub_one]
    split_ifs with hh
    · exact add_pos (mul_pos (hw _ hh) (hp _ hh).1) h
    · simpa using h

-- Any list of roots in the open interval gives strictly positive probabilities.
theorem construct (b : ℕ) (a : ℝ) (l : List ℝ)
    (h : ∀ z ∈ l, a-b < z ∧ z < a+1) :
    ∃ w : ℕ → ℝ, (∀ j ≤ l.length, 0 < w j) ∧
      (∑ j ∈ range (l.length+1), w j) = 1 ∧
      ∀ t : ℝ, (∑ j ∈ range (l.length+1), w j * fall (b+l.length) t (a+j)) =
        fall b t a * (l.map (fun z => t-z)).prod := by
  induction l with
  | nil =>
    refine ⟨fun _ => 1, ?_, ?_, ?_⟩ <;> simp
  | cons z l ih =>
    obtain ⟨w,hw,hm,hf⟩ := ih (fun z hz => h _ (List.mem_cons_of_mem _ hz))
    let p : ℕ → ℝ := fun j => stay (b+l.length) (a+j) z
    have hz := h z (by simp)
    have ph : ∀ i ≤ l.length, 0 < p i ∧ p i < 1 :=
      fun i hi => chances _ _ _ _ _ hi hz.1 hz.2
    refine ⟨split l.length p w, ?_, ?_, ?_⟩
    · exact positive _ _ _ ph hw
    · have norm := transfer l.length p w (fun _ => 1)
      simpa [hm] using norm
    · intro t
      simp only [List.length_cons,List.map_cons,List.prod_cons]
      rw [transfer,← Nat.add_assoc b l.length 1]
      have aux : ∀ i : ℕ,
          p i * fall (b+l.length+1) t (a+i) +
          (1-p i) * fall (b+l.length+1) t (a+((i+1:ℕ):ℝ)) =
            fall (b+l.length) t (a+i) * (t-z) := by
        intro i
        rw [Nat.cast_add, Nat.cast_one,← add_assoc a]
        exact multiply _ _ _ _
      simp only [aux,← mul_assoc,← sum_mul]
      rw [hf]
      ring

end SplitPath

#print axioms SplitPath.forward
#print axioms SplitPath.jump
#print axioms SplitPath.multiply
#print axioms SplitPath.chances
#print axioms SplitPath.transfer
#print axioms SplitPath.positive

#print axioms SplitPath.construct

