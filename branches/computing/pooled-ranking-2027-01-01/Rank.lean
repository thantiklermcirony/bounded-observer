import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Data.Sym.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Field.Rat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Order
import Mathlib.Data.Fintype.Card

open Finset
namespace InsideRank
variable {K : Type} [Fintype K] [LinearOrder K]

def total (h : K → ℕ) : ℕ := ∑ i, h i
def put (h : K → ℕ) (i : K) (j : K) : ℕ := h j + if i = j then 1 else 0
def score (i j : K) : ℕ := if j < i then 2 else if i = j then 1 else 0
def lo (n : K → ℕ) (i : K) : ℕ := ∑ j, n j * score i j
def hi (p : K → ℕ) (j : K) : ℕ := ∑ i, p i * score i j
def wins (p n : K → ℕ) : ℕ := ∑ i, p i * lo n i
def auc (p n : K → ℕ) : ℚ := ↑(wins p n) / ↑(2 * total p * total n)

theorem transpose (p n : K → ℕ) : wins p n = ∑ j, n j * hi p j := by
  unfold wins hi lo
  simp only [mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => mul_left_comm _ _ _

theorem put_total (p : K → ℕ) (i : K) : total (put p i) = total p + 1 := by
  simp [put, total, sum_add_distrib]

theorem put_pos (p n : K → ℕ) (i : K) :
    wins (put p i) n = wins p n + lo n i := by
  simp [put, wins, add_mul, ite_mul, sum_add_distrib]

theorem put_neg (p n : K → ℕ) (j : K) :
    wins p (put n j) = wins p n + hi p j := by
  rw [transpose, transpose p n]
  simp [put, add_mul, ite_mul, sum_add_distrib]

theorem lo_inj (n n' : K → ℕ) (eq : ∀ i, lo n i = lo n' i) : n = n' := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    have e := eq i
    unfold lo at e
    rw [← add_sum_erase _ _ (mem_univ i), ← add_sum_erase _ (fun j => n' j * score i j) (mem_univ i)] at e
    have rest : ∑ j ∈ univ.erase i, n j * score i j = ∑ j ∈ univ.erase i, n' j * score i j := by
      refine sum_congr rfl fun j h => ?_
      by_cases lt : j < i
      · rw [ih j lt]
      · simp [score, lt, Ne.symm (mem_erase.mp h).1]
    rw [rest] at e
    simpa [score] using (Nat.add_right_cancel e)

theorem hi_inj (p p' : K → ℕ) (eq : ∀ j, hi p j = hi p' j) : p = p' := by
  funext j
  induction j using WellFoundedGT.induction with
  | ind j ih =>
    have e := eq j
    unfold hi at e
    rw [← add_sum_erase _ _ (mem_univ j), ← add_sum_erase _ (fun i => p' i * score i j) (mem_univ j)] at e
    have rest : ∑ i ∈ univ.erase j, p i * score i j = ∑ i ∈ univ.erase j, p' i * score i j := by
      refine sum_congr rfl fun i h => ?_
      by_cases lt : j < i
      · rw [ih i lt]
      · simp [score, lt, (mem_erase.mp h).1]
    rw [rest] at e
    simpa [score] using (Nat.add_right_cancel e)

/-- Compare two histories by appending one row in each class at each level.
The two mixed products telescope, recovering the original twice-win sum. -/
theorem recover (p n q m : K → ℕ)
    (u : ∀ i, wins (put p i) n = wins (put q i) m)
    (v : ∀ j, wins p (put n j) = wins q (put m j)) :
    p = q ∧ n = m := by
  simp only [put_pos] at u
  simp only [put_neg] at v
  have a : total p * wins p n + wins p n = total p * wins q m + wins p m := by
    have s := sum_congr (s₁ := univ) rfl fun i _ => congrArg (p i * ·) (u i)
    simp only [mul_add, sum_add_distrib, ← sum_mul] at s
    simpa only [total, wins] using s
  have b : total m * wins p n + wins p m = total m * wins q m + wins q m := by
    have s := sum_congr (s₁ := univ) rfl fun j _ => congrArg (m j * ·) (v j)
    simp only [mul_add, sum_add_distrib, ← sum_mul] at s
    simpa only [total, ← transpose] using s
  have W : wins p n = wins q m := by
    apply Nat.eq_of_mul_eq_mul_left (Nat.succ_pos (total p + total m))
    simp only [Nat.succ_eq_add_one, add_mul, one_mul]
    omega
  rw [W] at u v
  exact ⟨hi_inj p q (fun j => Nat.add_left_cancel (v j)),
    lo_inj n m (fun i => Nat.add_left_cancel (u i))⟩

theorem cancel (p n q m : K → ℕ) (hp : total p = total q)
    (hn : total n = total m) (pp : 0 < total p) (nn : 0 < total n)
    (h : auc p n = auc q m) : wins p n = wins q m := by
  unfold auc at h
  rw [← hp, ← hn] at h
  have pos := Nat.mul_pos (Nat.mul_pos (by decide : 0 < 2) pp) nn
  exact Nat.cast_injective (R := ℚ)
    ((div_left_inj₀ (Nat.cast_ne_zero.mpr (Nat.ne_of_gt pos))).mp h)

/-- All the one-row answers suffice. No current answer is needed. -/
theorem one_more (p n q m : K → ℕ)
    (hp : total p = total q) (hn : total n = total m)
    (pp : 0 < total p) (nn : 0 < total n)
    (u : ∀ i, auc (put p i) n = auc (put q i) m)
    (v : ∀ j, auc p (put n j) = auc q (put m j)) :
    p = q ∧ n = m := by
  apply recover
  · intro i
    exact cancel _ _ _ _ (by simpa only [put_total] using congrArg (· + 1) hp)
      hn (by rw [put_total]; omega) nn (u i)
  · intro j
    exact cancel _ _ _ _ hp (by simpa only [put_total] using congrArg (· + 1) hn)
      pp (by rw [put_total]; omega) (v j)

variable {P N : ℕ}

def hist (s : Sym K P) (i : K) : ℕ := Multiset.count i s.val

theorem hist_total (s : Sym K P) : total (hist s) = P := by
  unfold total hist
  exact (Multiset.sum_count_eq_card fun _ _ => mem_univ _).trans s.property

omit [Fintype K] in
theorem hist_inj : Function.Injective (hist (K := K) (P := P)) := by
  intro x y h
  exact Sym.ext (Multiset.ext' fun i => congrFun h i)

variable {S : Type}

/-- The state determines both one-row answers for every score. -/
def exactNext (state : Sym K P × Sym K N → S) (pos neg : S → K → ℚ) : Prop :=
  ∀ h i, pos (state h) i = auc (put (hist h.1) i) (hist h.2) ∧
         neg (state h) i = auc (hist h.1) (put (hist h.2) i)

theorem state_inj (pp : 0 < P) (nn : 0 < N)
    (state : Sym K P × Sym K N → S) (pos neg : S → K → ℚ)
    (ok : exactNext state pos neg) : Function.Injective state := by
  intro a b same
  have eq := one_more (hist a.1) (hist a.2) (hist b.1) (hist b.2)
    (by rw [hist_total, hist_total]) (by rw [hist_total, hist_total])
    (by rwa [hist_total]) (by rwa [hist_total])
    (fun i => by rw [← (ok a i).1, ← (ok b i).1, same])
    (fun i => by rw [← (ok a i).2, ← (ok b i).2, same])
  exact Prod.ext (hist_inj eq.1) (hist_inj eq.2)

theorem enough :
    ∃ pos neg : (Sym K P × Sym K N) → K → ℚ, exactNext id pos neg :=
  ⟨fun h j => auc (put (hist h.1) j) (hist h.2),
   fun h j => auc (hist h.1) (put (hist h.2) j), fun _ _ => ⟨rfl, rfl⟩⟩

theorem needed [Fintype S] (pp : 0 < P) (nn : 0 < N)
    (state : Sym K P × Sym K N → S) (pos neg : S → K → ℚ)
    (ok : exactNext state pos neg) :
    (Fintype.card K + P - 1).choose P * (Fintype.card K + N - 1).choose N ≤
    Fintype.card S := by
  have h := Fintype.card_le_of_injective state (state_inj pp nn state pos neg ok)
  rwa [Fintype.card_prod, Sym.card_sym_eq_choose, Sym.card_sym_eq_choose] at h

theorem bits {b : ℕ} (pp : 0 < P) (nn : 0 < N)
    (state : Sym K P × Sym K N → Fin b → Bool) (pos neg : (Fin b → Bool) → K → ℚ)
    (ok : exactNext state pos neg) :
    (Fintype.card K + P - 1).choose P * (Fintype.card K + N - 1).choose N ≤ 2 ^ b := by
  simpa only [Fintype.card_pi_const, Fintype.card_bool] using needed pp nn state pos neg ok

/-- The product of the reported AUC and the new denominator is strictly
    within half an integer of the true numerator. -/
def near (r : ℚ) (D W : ℕ) : Prop :=
  (W : ℚ) < r * D + 1/2 ∧ r * D < (W : ℚ) + 1/2

theorem unique {r : ℚ} {D W V : ℕ} (w : near r D W) (v : near r D V) : W = V := by
  have step : ∀ a b : ℕ, near r D a → near r D b → a ≤ b := by
    intro a b ha hb
    by_contra h
    have e : b + 1 ≤ a := Nat.lt_of_not_ge h
    have t : (b : ℚ) + 1 ≤ (a : ℚ) := by
      simpa only [Nat.cast_add, Nat.cast_one] using (Nat.cast_le (α := ℚ)).mpr e
    linarith only [ha.1, hb.2, t]
  exact le_antisymm (step W V w v) (step V W v w)

def nearNext (state : Sym K P × Sym K N → S) (pos neg : S → K → ℚ) : Prop :=
  ∀ h i, near (pos (state h) i) (2*(P+1)*N) (wins (put (hist h.1) i) (hist h.2)) ∧
         near (neg (state h) i) (2*P*(N+1)) (wins (hist h.1) (put (hist h.2) i))

theorem near_inj (state : Sym K P × Sym K N → S) (pos neg : S → K → ℚ)
    (ok : nearNext state pos neg) : Function.Injective state := by
  intro a b same
  have e := recover (hist a.1) (hist a.2) (hist b.1) (hist b.2)
    (fun i => unique (by rw [← same]; exact (ok a i).1) (ok b i).1)
    (fun i => unique (by rw [← same]; exact (ok a i).2) (ok b i).2)
  exact Prod.ext (hist_inj e.1) (hist_inj e.2)

theorem near_bits {b : ℕ}
    (state : Sym K P × Sym K N → Fin b → Bool) (pos neg : (Fin b → Bool) → K → ℚ)
    (ok : nearNext state pos neg) :
    (Fintype.card K + P - 1).choose P * (Fintype.card K + N - 1).choose N ≤ 2 ^ b := by
  have h := Fintype.card_le_of_injective state (near_inj state pos neg ok)
  simpa only [Fintype.card_prod, Sym.card_sym_eq_choose, Fintype.card_pi_const,
    Fintype.card_bool] using h

/-- The strict accuracy requirement cannot generally be made weak.
    Both histories have one positive and one negative at a common level,
    either zero or one. Query order is positive then negative. -/
theorem midpoint :
    ∃ p q : Fin 2 → ℕ, p ≠ q ∧ total p = 1 ∧ total q = 1 ∧
    ∃ a b : Fin 2 → ℚ, ∀ i, ∀ h ∈ ({p, q} : Finset (Fin 2 → ℕ)),
      (↑(wins (put h i) h) ≤ a i * 4 + 1/2 ∧ a i * 4 ≤ ↑(wins (put h i) h) + 1/2) ∧
      (↑(wins h (put h i)) ≤ b i * 4 + 1/2 ∧ b i * 4 ≤ ↑(wins h (put h i)) + 1/2) := by
  refine ⟨(fun j => if j = 0 then 1 else 0), (fun j => if j = 0 then 0 else 1),
    ?_, ?_, ?_, (fun j => if j = 0 then 3/8 else 5/8),
    (fun j => if j = 0 then 5/8 else 3/8), ?_⟩
  · intro h
    have e := congrFun h 0
    contradiction
  · decide
  · decide
  · intro i h mem
    simp only [mem_insert, mem_singleton] at mem
    have cases : i = 0 ∨ i = 1 := by omega
    rcases mem with rfl | rfl <;> rcases cases with rfl | rfl <;> decide +kernel

end InsideRank

#print axioms InsideRank.transpose
#print axioms InsideRank.put_total
#print axioms InsideRank.put_pos
#print axioms InsideRank.put_neg
#print axioms InsideRank.lo_inj
#print axioms InsideRank.hi_inj
#print axioms InsideRank.recover
#print axioms InsideRank.cancel
#print axioms InsideRank.one_more
#print axioms InsideRank.hist_total
#print axioms InsideRank.hist_inj
#print axioms InsideRank.state_inj
#print axioms InsideRank.enough
#print axioms InsideRank.needed
#print axioms InsideRank.bits
#print axioms InsideRank.unique
#print axioms InsideRank.near_inj
#print axioms InsideRank.near_bits
#print axioms InsideRank.midpoint
