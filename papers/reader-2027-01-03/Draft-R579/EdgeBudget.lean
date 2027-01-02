import Mathlib

/-! A finite memory can pay for outward shifts of occupied energy edges only finitely
often. The inputs to this file are scalar inequalities on occupied edges. -/
namespace EdgeBudget

theorem interval (m : ℕ → ℝ) (a : ℝ) (i n : ℕ) (hin : i ≤ n)
    (step : ∀ j, j < n → a ≤ m (j+1) - m j) :
    ((n : ℝ) - (i : ℝ)) * a ≤ m n - m i := by
  induction n with
  | zero =>
    have hi : i = 0 := by omega
    simp [hi]
  | succ n ih =>
    by_cases hi : i ≤ n
    · have h := ih hi (fun j hj => step j (by omega))
      have t := step n (by omega)
      rw [Nat.cast_succ]
      linarith
    · have he : i = n + 1 := by omega
      simp [he]

theorem budget (m : ℕ → ℝ) (a low high : ℝ) (n : ℕ)
    (first : low ≤ m 0) (last : m n ≤ high)
    (step : ∀ j, j < n → a ≤ m (j+1) - m j) :
    (n : ℝ) * a ≤ high - low := by
  have h := interval m a 0 n (Nat.zero_le n) step
  simp only [Nat.cast_zero, sub_zero] at h
  linarith

theorem ladder (a low : ℝ) (n : ℕ) :
    let m : ℕ → ℝ := fun j => low + (j : ℝ) * a
    (∀ j, j < n → m (j+1) - m j = a) ∧ (n : ℝ) * a = m n - m 0 := by
  dsimp only
  constructor
  · intro j _
    push_cast
    ring
  · push_cast
    ring

theorem repeated (m : ℕ → ℝ) (s : Finset ℝ) (n : ℕ)
    (small : s.card ≤ n) (visit : ∀ j, j ≤ n → m j ∈ s) :
    ∃ i j, i < j ∧ j ≤ n ∧ m i = m j := by
  have size : s.card < (Finset.range (n+1)).card := by
    rw [Finset.card_range]
    omega
  obtain ⟨i,hi,j,hj,hne,he⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to (f := m) size
      (fun t ht => visit t (Nat.lt_succ_iff.mp (Finset.mem_range.mp ht)))
  rw [Finset.mem_range] at hi hj
  rcases lt_or_gt_of_ne hne with h | h
  · exact ⟨i,j,h,by omega,he⟩
  · exact ⟨j,i,h,by omega,he.symm⟩

theorem rising (m : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (a : ℝ)
    (small : s.card ≤ n) (visit : ∀ j, j ≤ n → m j ∈ s)
    (step : ∀ j, j < n → a ≤ m (j+1) - m j) :
    a ≤ 0 := by
  obtain ⟨i,j,hij,hjn,he⟩ := repeated m s n small visit
  have h := interval m a i j hij.le (fun k hk => step k (by omega))
  rw [he,sub_self] at h
  have hp : 0 < (j : ℝ) - (i : ℝ) := sub_pos.mpr (by exact_mod_cast hij)
  exact le_of_not_gt (fun ha => (not_lt_of_ge h) (mul_pos hp ha))

theorem falling (m : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (a : ℝ)
    (small : s.card ≤ n) (visit : ∀ j, j ≤ n → m j ∈ s)
    (step : ∀ j, j < n → a ≤ m j - m (j+1)) :
    a ≤ 0 := by
  obtain ⟨i,j,hij,hjn,he⟩ := repeated m s n small visit
  have h := interval (fun k => -m k) a i j hij.le (by
    intro k hk
    have t := step k (by omega)
    linarith)
  rw [he,sub_self] at h
  have hp : 0 < (j : ℝ) - (i : ℝ) := sub_pos.mpr (by exact_mod_cast hij)
  exact le_of_not_gt (fun ha => (not_lt_of_ge h) (mul_pos hp ha))

/-- Input edges l,u and target edges L,U. The memory edges are lo and hi. -/
theorem containment (lo hi : ℕ → ℝ) (s : Finset ℝ) (n : ℕ) (l u L U : ℝ)
    (small : s.card ≤ n)
    (visit : ∀ j, j ≤ n → lo j ∈ s ∧ hi j ∈ s)
    (move : ∀ j, j < n →
      L + lo (j+1) ≤ l + lo j ∧ u + hi j ≤ U + hi (j+1)) :
    L ≤ l ∧ u ≤ U := by
  constructor
  · apply sub_nonpos.mp
    apply falling lo s n (L-l) small (fun j hj => (visit j hj).1)
    intro j hj
    linarith [(move j hj).1]
  · apply sub_nonpos.mp
    apply rising hi s n (u-U) small (fun j hj => (visit j hj).2)
    intro j hj
    linarith [(move j hj).2]

theorem finite_bounds (lo hi : ℕ → ℝ) (n : ℕ) (l u L U low high : ℝ)
    (edges : low ≤ lo n ∧ lo 0 ≤ high ∧ low ≤ hi 0 ∧ hi n ≤ high)
    (move : ∀ j, j < n →
      L + lo (j+1) ≤ l + lo j ∧ u + hi j ≤ U + hi (j+1)) :
    (n : ℝ) * (L-l) ≤ high-low ∧ (n : ℝ) * (u-U) ≤ high-low := by
  obtain ⟨h1,h2,h3,h4⟩ := edges
  constructor
  · have h := budget (fun j => -lo j) (L-l) (-high) (-low) n
      (neg_le_neg h2) (neg_le_neg h1) (by
        intro j hj
        linarith [(move j hj).1])
    linarith
  · apply budget hi (u-U) low high n h3 h4
    intro j hj
    linarith [(move j hj).2]

theorem returned (lo hi : ℕ → ℝ) (n : ℕ) (l u L U : ℝ)
    (hn : 0 < n) (restore : lo 0 ≤ lo n ∧ hi n ≤ hi 0)
    (move : ∀ j, j < n →
      L + lo (j+1) ≤ l + lo j ∧ u + hi j ≤ U + hi (j+1)) :
    L ≤ l ∧ u ≤ U := by
  have hp : 0 < (n : ℝ) := by exact_mod_cast hn
  have h := budget hi (u-U) (hi 0) (hi 0) n le_rfl restore.2 (by
    intro j hj
    linarith [(move j hj).2])
  have t := budget (fun j => -lo j) (L-l) (-lo 0) (-lo 0) n
      le_rfl (neg_le_neg restore.1) (by
        intro j hj
        linarith [(move j hj).1])
  constructor
  · by_contra! hx
    linarith [mul_pos hp (sub_pos.mpr hx)]
  · by_contra! hx
    linarith [mul_pos hp (sub_pos.mpr hx)]

end EdgeBudget

#print axioms EdgeBudget.interval
#print axioms EdgeBudget.budget
#print axioms EdgeBudget.ladder
#print axioms EdgeBudget.repeated
#print axioms EdgeBudget.rising
#print axioms EdgeBudget.falling
#print axioms EdgeBudget.containment
#print axioms EdgeBudget.finite_bounds
#print axioms EdgeBudget.returned
