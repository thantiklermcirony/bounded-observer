import Mathlib

/-! A path of recoil labels in the quotient by the receiver symmetries. -/
namespace RecoilCycle
variable {G : Type*} [Group G]

theorem walk (x : ℕ → G) (g : G) (i n : ℕ)
    (step : ∀ j < i+n, x j = x (j+1) * g) :
    x i = x (i+n) * g^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := ih (fun j hj => step j (by omega))
    calc
      x i = x (i+n) * g^n := h
      _ = (x (i+n+1) * g) * g^n := by rw [step (i+n) (by omega)]
      _ = x (i+n.succ) * g^n.succ := by rw [mul_assoc, ← pow_succ']; rfl

theorem short_cycle (x : ℕ → G) (g : G) (d : ℕ) (s : Finset G)
    (size : s.card ≤ d) (visit : ∀ i ≤ d, x i ∈ s)
    (step : ∀ j < d, x j = x (j+1) * g) :
    ∃ k : ℕ, 0 < k ∧ k ≤ d ∧ g^k = 1 := by
  have size' : s.card < (Finset.range (d+1)).card := by
    rw [Finset.card_range]
    omega
  obtain ⟨i,hi,j,hj,hne,he⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to (f := x) size'
      (fun t ht => visit t (Nat.lt_succ_iff.mp (Finset.mem_range.mp ht)))
  rw [Finset.mem_range] at hi hj
  have back (m n : ℕ) (hmn : m < n) (hn : n ≤ d) (hx : x m = x n) :
      ∃ k : ℕ, 0 < k ∧ k ≤ d ∧ g^k = 1 := by
    refine ⟨n-m, by omega, by omega, ?_⟩
    have e := walk x g m (n-m) (fun j hj => step j (by omega))
    rw [Nat.add_sub_of_le hmn.le, hx] at e
    exact mul_left_cancel (a := x n) (by rw [mul_one]; exact e.symm)
  rcases lt_or_gt_of_ne hne with h | h
  · exact back i j h (by omega) he
  · exact back j i h (by omega) he.symm

theorem size_needed (x : ℕ → G) (g : G) (d : ℕ) (s : Finset G)
    (size : s.card ≤ d) (visit : ∀ i ≤ d, x i ∈ s)
    (step : ∀ j < d, x j = x (j+1) * g) :
    orderOf g ≤ d := by
  obtain ⟨k,hk,hs,ht⟩ := short_cycle x g d s size visit step
  exact le_trans (orderOf_le_of_pow_eq_one hk ht) hs

theorem no_shift (x : ℕ → G) (g : G) (d L : ℕ) (s : Finset G)
    (size : s.card ≤ d) (visit : ∀ i ≤ d, x i ∈ s)
    (step : ∀ j < d, x j = x (j+1) * g) (period : g^L = 1)
    (small : ∀ k : ℕ, 0 < k → k ≤ d → k.Coprime L) : g = 1 := by
  obtain ⟨k,hk,hs,ht⟩ := short_cycle x g d s size visit step
  exact (pow_eq_one_iff_of_coprime (small k hk hs)).mp ⟨ht,period⟩

end RecoilCycle
#print axioms RecoilCycle.walk
#print axioms RecoilCycle.short_cycle
#print axioms RecoilCycle.size_needed
#print axioms RecoilCycle.no_shift
