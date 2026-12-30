import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Rank444

-- Store the latest bit at the head internally. The public rank and weight
-- functions below take histories in chronological order.
def countRev : List Bool → ℕ
  | [] => 0
  | false :: w => countRev w
  | true :: w => countRev w + 1

def rankRev : List Bool → ℕ
  | [] => 0
  | false :: w => rankRev w
  | true :: w => rankRev w + w.length.choose (countRev w + 1)

theorem countLe (w : List Bool) : countRev w ≤ w.length := by
  induction w with
  | nil => exact le_rfl
  | cons b w ih =>
    cases b <;> simp only [countRev, List.length_cons] <;> omega

theorem boundRev (w : List Bool) : rankRev w < w.length.choose (countRev w) := by
  induction w with
  | nil => simp [countRev, rankRev]
  | cons b w ih =>
    cases b with
    | false => exact ih.trans_le (Nat.choose_le_succ _ _)
    | true =>
      simp only [rankRev, countRev, List.length_cons, Nat.choose_succ_succ']
      omega

-- Last bit zero and last bit one occupy disjoint consecutive intervals.
theorem uniqueRev (u v : List Bool) (len : u.length = v.length)
    (cnt : countRev u = countRev v) (eq : rankRev u = rankRev v) : u = v := by
  induction u generalizing v with
  | nil => exact (List.length_eq_zero_iff.mp len.symm).symm
  | cons a u ih =>
    cases v with
    | nil => simp at len
    | cons b v =>
      have hl := Nat.succ.inj len
      cases a <;> cases b
      · exact congrArg (List.cons false) (ih v hl cnt eq)
      · have h := boundRev u
        change countRev u = countRev v + 1 at cnt
        rw [hl, cnt] at h
        simp only [rankRev] at eq
        omega
      · have h := boundRev v
        change countRev u + 1 = countRev v at cnt
        rw [← hl, ← cnt] at h
        simp only [rankRev] at eq
        omega
      · have hc := Nat.succ.inj cnt
        simp only [rankRev, hc, hl] at eq
        exact congrArg (List.cons true) (ih v hl hc (Nat.add_right_cancel eq))

theorem ontoRev (j k r : ℕ) (hr : r < j.choose k) :
    ∃ w : List Bool, w.length = j ∧ countRev w = k ∧ rankRev w = r := by
  induction j generalizing k r with
  | zero =>
    cases k with
    | zero =>
      simp only [Nat.choose_zero_right] at hr
      exact ⟨[], rfl, rfl, by simp [rankRev, show r = 0 by omega]⟩
    | succ k => simp at hr
  | succ j ih =>
    by_cases h : r < j.choose k
    · obtain ⟨u, hl, hc, he⟩ := ih k r h
      exact ⟨false :: u, by simp [hl], hc, he⟩
    cases k with
    | zero =>
      simp at h hr
      omega
    | succ k =>
      rw [Nat.choose_succ_succ] at hr
      simp only [Nat.succ_eq_add_one] at hr h
      obtain ⟨u, hl, hc, he⟩ := ih k (r - j.choose (k+1)) (by omega)
      refine ⟨true :: u, by simp [hl], by simp [countRev, hc], ?_⟩
      rw [rankRev, hl, hc, he]
      omega

def weight (w : List Bool) := countRev w.reverse
def rank (w : List Bool) := rankRev w.reverse

theorem appendZero (w : List Bool) :
    weight (w ++ [false]) = weight w ∧ rank (w ++ [false]) = rank w := by
  simp [weight, rank, countRev, rankRev]

theorem appendOne (w : List Bool) :
    weight (w ++ [true]) = weight w + 1 ∧
    rank (w ++ [true]) = rank w + w.length.choose (weight w + 1) := by
  simp [weight, rank, countRev, rankRev]

theorem bound (w : List Bool) : rank w < w.length.choose (weight w) := by
  simpa only [rank, weight, List.length_reverse] using boundRev w.reverse

theorem unique (u v : List Bool) (len : u.length = v.length)
    (cnt : weight u = weight v) (eq : rank u = rank v) : u = v := by
  have h := uniqueRev u.reverse v.reverse (by simpa using len) cnt eq
  simpa using congrArg List.reverse h

theorem onto (j k r : ℕ) (hr : r < j.choose k) :
    ∃ w : List Bool, w.length = j ∧ weight w = k ∧ rank w = r := by
  obtain ⟨u, hl, hc, he⟩ := ontoRev j k r hr
  exact ⟨u.reverse, by simp [hl], by simp [weight, hc], by simp [rank, he]⟩

theorem productBound (i j k l : ℕ) :
    i.choose k * j.choose l ≤ (i+j).choose (k+l) := by
  rw [Nat.add_choose_eq]
  have hm : (k,l) ∈ Finset.antidiagonal (k+l) := Finset.mem_antidiagonal.mpr rfl
  exact Finset.single_le_sum
    (f := fun a : ℕ × ℕ => i.choose a.1 * j.choose a.2) (fun _ _ => Nat.zero_le _) hm

theorem zeroGrowth (j k : ℕ) (hk : k ≤ j) :
    (j+1).choose k ≤ (j+1) * j.choose k := by
  rw [Nat.mul_comm (j+1), Nat.choose_mul_succ_eq]
  exact Nat.le_mul_of_pos_right _ (by omega)

theorem oneGrowth (j k : ℕ) :
    (j+1).choose (k+1) ≤ (j+1) * j.choose k := by
  rw [Nat.add_one_mul_choose_eq]
  exact Nat.le_mul_of_pos_right _ (Nat.succ_pos _)

theorem stepGrowth (w : List Bool) (b : Bool) (N : ℕ) (hl : w.length ≤ N) :
    (w ++ [b]).length.choose (weight (w ++ [b])) ≤ (N+1) * w.length.choose (weight w) := by
  apply le_trans _ (Nat.mul_le_mul_right _ (Nat.succ_le_succ hl))
  cases b with
  | false =>
    rw [(appendZero w).1, List.length_append, List.length_singleton]
    exact zeroGrowth _ _ (by simpa only [weight, List.length_reverse] using countLe w.reverse)
  | true =>
    rw [(appendOne w).1, List.length_append, List.length_singleton]
    exact oneGrowth _ _

end Rank444

#print axioms Rank444.countLe
#print axioms Rank444.boundRev
#print axioms Rank444.uniqueRev
#print axioms Rank444.ontoRev
#print axioms Rank444.appendZero
#print axioms Rank444.appendOne
#print axioms Rank444.bound
#print axioms Rank444.unique
#print axioms Rank444.onto
#print axioms Rank444.productBound
#print axioms Rank444.zeroGrowth
#print axioms Rank444.oneGrowth
#print axioms Rank444.stepGrowth
