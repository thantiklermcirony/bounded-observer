import Mathlib.Data.Fin.Basic

/-!
The middle L value m in one supported LLL triple forces two distinct
interior S labels on either side. The two witnesses on opposite sides
can come from different supported triples. No coupling of different
setting distributions is required for this counting step.
-/

namespace OrderedLabels334

theorem slots {n m a b c d : ℕ} (ha : 0 < a) (hb : 0 < b)
    (ham : a < m) (hbm : b < m) (hab : a ≠ b)
    (hmc : m < c) (hmd : m < d) (hc : c+1 < n) (hd : d+1 < n) (hcd : c ≠ d) :
    7 ≤ n := by omega

def Pair (n x y : ℕ) : Prop :=
  ∃ s, x < s ∧ s < y ∧
    (∃ r, x < r ∧ r+1 < n ∧ r ≠ s) ∧
    (∃ l, 0 < l ∧ l < y ∧ l ≠ s)

theorem minimum {n x m y : ℕ} (hy : y < n) (lo : Pair n x m) (hi : Pair n m y) :
    7 ≤ n := by
  obtain ⟨a,hxa,ham,_,b,hb,hbm,hba⟩ := lo
  obtain ⟨c,hmc,hcy,⟨d,hmd,hd,hdc⟩,_⟩ := hi
  exact slots (Nat.zero_lt_of_lt hxa) hb ham hbm hba.symm hmc hmd (by omega) hd hdc.symm

#print axioms slots
#print axioms minimum
end OrderedLabels334
