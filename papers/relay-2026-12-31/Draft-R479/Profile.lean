import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/-! Bounded integer clock relations. The sum and parity tests use previously
recovered lower profiles. On each remaining profile a surviving tuple
of signed anchor and leaf modes must use exactly one leaf. -/
namespace Profile479

variable {J H A : Type*}

def Fits (n : J → ℕ) (d : J → ℤ) : Prop :=
  ∀ j, -(n j : ℤ) ≤ d j ∧ d j ≤ n j

def Full (n : J → ℕ) (d : J → ℤ) : Prop :=
  ∀ j, d j = (n j : ℤ) ∨ d j = -(n j : ℤ)

def Parity (n : J → ℕ) (d : J → ℤ) : Prop :=
  ∀ j, (n j : ℤ) % 2 = d j % 2

variable [Fintype J]

def Relation (r : J → H → ℤ) (d : J → ℤ) : Prop :=
  ∀ h, ∑ j, r j h * d j = 0

def Lower (r : J → H → ℤ) (n : J → ℕ) (d : J → ℤ) : Prop :=
  Relation r d ∧ Fits n d ∧ ¬Full n d

def Split (r : J → H → ℤ) (n : J → ℕ) (d : J → ℤ) : Prop :=
  ∃ u v, Lower r n u ∧ Lower r n v ∧ ∀ j, d j = u j + v j

def Query (r : J → H → ℤ) (n : J → ℕ) : Prop :=
  (¬∃ d, Full n d ∧ Split r n d) ∧ (¬∃ v, Lower r n v ∧ Parity n v)

variable {r : J → H → ℤ} {n : J → ℕ} {d v : J → ℤ}

theorem negate (h : Relation r d) : Relation r (-d) := by
  intro k
  simp only [Pi.neg_apply, mul_neg, Finset.sum_neg_distrib, h k, neg_zero]

theorem half_relation (a : Relation r d) (b : Relation r v)
    (u : J → ℤ) (e : ∀ j, 2 * u j = d j + v j) : Relation r u := by
  intro h
  have eq : 2 * (∑ j, r j h * u j) = 0 := by
    rw [Finset.mul_sum]
    have term : ∀ j, 2 * (r j h * u j) = r j h * d j + r j h * v j := by
      intro j
      rw [← mul_add, ← e j]
      ring
    simp_rw [term]
    rw [Finset.sum_add_distrib, a h, b h, zero_add]
  omega

theorem split_halves (ad : Relation r d) (fd : Full n d) (av : Relation r v)
    (bv : Fits n v) (pv : Parity n v) (ne : v ≠ d) (op : v ≠ -d) :
    Split r n d := by
  let x (j : J) := (d j + v j) / 2
  let y (j : J) := (d j - v j) / 2
  have ex : ∀ j, 2 * x j = d j + v j := by
    intro j
    have p := pv j
    have f := fd j
    dsimp [x]
    omega
  have ey : ∀ j, 2 * y j = d j + (-v) j := by
    intro j
    have p := pv j
    have f := fd j
    dsimp [y]
    omega
  refine ⟨x, y, ⟨half_relation ad av x ex, ?_, ?_⟩,
    ⟨half_relation ad (negate av) y ey, ?_, ?_⟩, ?_⟩
  · intro j
    have f := fd j
    have b := bv j
    have e := ex j
    omega
  · intro h
    apply ne
    funext j
    have f := fd j
    have b := bv j
    have e := ex j
    have g := h j
    omega
  · intro j
    have f := fd j
    have b := bv j
    have e := ey j
    simp only [Pi.neg_apply] at e
    omega
  · intro h
    apply op
    funext j
    have f := fd j
    have b := bv j
    have e := ey j
    have g := h j
    simp only [Pi.neg_apply] at e ⊢
    omega
  · intro j
    have a := ex j
    have b := ey j
    simp only [Pi.neg_apply] at b
    omega

theorem split_relation (h : Split r n d) : Relation r d := by
  obtain ⟨x, y, hx, hy, e⟩ := h
  intro k
  simp_rw [e, mul_add]
  rw [Finset.sum_add_distrib, hx.1 k, hy.1 k, zero_add]

theorem lower_neg (h : Lower r n v) : Lower r n (-v) := by
  refine ⟨negate h.1, ?_, ?_⟩
  · intro j
    have b := h.2.1 j
    simp only [Pi.neg_apply]
    omega
  · intro f
    apply h.2.2
    intro j
    have e := f j
    simp only [Pi.neg_apply] at e
    omega

theorem full_alternative (ad : Relation r d) (fd : Full n d)
    (av : Relation r v) (fv : Full n v) :
    v = d ∨ v = -d ∨ Split r n d := by
  by_cases e : v = d
  · exact Or.inl e
  by_cases f : v = -d
  · exact Or.inr (Or.inl f)
  right
  right
  apply split_halves ad fd av _ _ e f
  · intro j
    have w := fv j
    omega
  · intro j
    have w := fv j
    omega

theorem sum_skip (hit : ∃ v, Full n v ∧ Split r n v) (fd : Full n d) :
    Relation r d ↔ Split r n d := by
  refine ⟨fun ad => ?_, split_relation⟩
  obtain ⟨v, fv, sv⟩ := hit
  rcases full_alternative ad fd (split_relation sv) fv with e | e | e
  · exact e ▸ sv
  · subst v
    obtain ⟨x, y, hx, hy, eq⟩ := sv
    refine ⟨-x, -y, lower_neg hx, lower_neg hy, ?_⟩
    intro j
    have w := eq j
    simp only [Pi.neg_apply] at w ⊢
    omega
  · exact e

theorem parity_skip (miss : ¬∃ v, Full n v ∧ Split r n v)
    (hit : ∃ v, Lower r n v ∧ Parity n v) (fd : Full n d) : ¬Relation r d := by
  obtain ⟨v, ⟨av, bv, nf⟩, pv⟩ := hit
  intro ad
  apply miss
  refine ⟨d, fd, split_halves ad fd av bv pv ?_ ?_⟩
  · intro e
    exact nf (e.symm ▸ fd)
  · intro e
    apply nf
    intro j
    rw [e, Pi.neg_apply]
    have f := fd j
    omega

theorem query_full (test : Query r n) (ad : Relation r d) (bd : Fits n d)
    (pd : Parity n d) : Full n d := by
  by_contra h
  exact test.2 ⟨d, ⟨ad, bd, h⟩, pd⟩

theorem query_unique (test : Query r n) (ad : Relation r d) (fd : Full n d)
    (av : Relation r v) (fv : Full n v) : v = d ∨ v = -d := by
  rcases full_alternative ad fd av fv with e | e | e
  · exact Or.inl e
  · exact Or.inr e
  · exact (test.1 ⟨d, fd, e⟩).elim

/- Each bank j has n j physical copies. A copy contributes an anchor sign
and one leaf carrying another sign. -/
abbrev Copies (n : J → ℕ) (B : Type*) := (j : J) → Fin (n j) → B

def UnitSign (z : ℤ) : Prop := z = 1 ∨ z = -1

def Signs (s : Copies n ℤ) : Prop := ∀ j i, UnitSign (s j i)

def total (s : Copies n ℤ) (j : J) : ℤ := ∑ i, s j i

theorem sum_bounds {m : ℕ} (s : Fin m → ℤ) (h : ∀ i, UnitSign (s i)) :
    (-(m : ℤ) ≤ ∑ i, s i ∧ (∑ i, s i) ≤ m) ∧ (m : ℤ) % 2 = (∑ i, s i) % 2 := by
  have aux : ∀ t : Finset (Fin m),
      (-(t.card : ℤ) ≤ ∑ i ∈ t, s i ∧ (∑ i ∈ t, s i) ≤ t.card) ∧
      (t.card : ℤ) % 2 = (∑ i ∈ t, s i) % 2 := by
    intro t
    induction t using Finset.induction_on with
    | empty => simp
    | @insert i t hi ih =>
      rw [Finset.card_insert_of_notMem hi, Finset.sum_insert hi]
      have v := h i
      unfold UnitSign at v
      omega
  simpa using aux Finset.univ

theorem saturated {m : ℕ} (s : Fin m → ℤ) (h : ∀ i, UnitSign (s i))
    (f : (∑ i, s i) = (m : ℤ) ∨ (∑ i, s i) = -(m : ℤ)) (i : Fin m) :
    ((∑ k, s k) = (m : ℤ) ∧ s i = 1) ∨
    ((∑ k, s k) = -(m : ℤ) ∧ s i = -1) := by
  rcases f with e | e
  · left
    refine ⟨e, ?_⟩
    have le : ∀ k ∈ Finset.univ, s k ≤ 1 := by
      intro k _
      rcases h k with u | u <;> omega
    have eq : (∑ k, s k) = ∑ _k : Fin m, (1 : ℤ) := by simp [e]
    exact (Finset.sum_eq_sum_iff_of_le le).mp eq i (Finset.mem_univ i)
  · right
    refine ⟨e, ?_⟩
    have le : ∀ k ∈ Finset.univ, -1 ≤ s k := by
      intro k _
      rcases h k with u | u <;> omega
    have eq : (∑ _k : Fin m, (-1 : ℤ)) = ∑ k, s k := by simp [e]
    exact ((Finset.sum_eq_sum_iff_of_le le).mp eq i (Finset.mem_univ i)).symm

variable {a b : Copies n ℤ}

theorem column_full (t : Query r n) (sa : Signs a) (ra : Relation r (total a)) :
    Full n (total a) :=
  query_full t ra (fun j => (sum_bounds (a j) (sa j)).1)
    (fun j => (sum_bounds (a j) (sa j)).2)

theorem aligned (t : Query r n) (sa : Signs a) (sb : Signs b)
    (ra : Relation r (total a)) (rb : Relation r (total b)) :
    ∃ q : ℤ, UnitSign q ∧ ∀ j i, b j i = q * a j i := by
  have fa := column_full t sa ra
  have fb := column_full t sb rb
  rcases query_unique t ra fa rb fb with e | e
  · refine ⟨1, Or.inl rfl, ?_⟩
    intro j i
    have x := saturated (a j) (sa j) (fa j) i
    have y := saturated (b j) (sb j) (fb j) i
    have ne := i.isLt
    have eq := congrFun e j
    unfold total at eq
    omega
  · refine ⟨-1, Or.inr rfl, ?_⟩
    intro j i
    have x := saturated (a j) (sa j) (fa j) i
    have y := saturated (b j) (sb j) (fb j) i
    have ne := i.isLt
    have eq := congrFun e j
    simp only [Pi.neg_apply, total] at eq
    omega

variable [Fintype A] [DecidableEq A] {leaf : Copies n A}

def Survives (r : J → H → ℤ) (a b : Copies n ℤ) (leaf : Copies n A) : Prop :=
  Relation r (total a) ∧
  ∀ l, Relation r (total (n := n) (fun j i => if leaf j i = l then b j i else 0))

theorem project_leaf (ok : Survives r a b leaf) (x : A → ℤ) :
    Relation r (total (n := n) (fun j i => b j i * x (leaf j i))) := by
  intro h
  have e : ∀ j, (∑ i, b j i * x (leaf j i)) =
      ∑ l, (∑ i, if leaf j i = l then b j i else 0) * x l := by
    intro j
    simp_rw [Finset.sum_mul]
    rw [Finset.sum_comm]
    simp [ite_mul]
  unfold total
  simp_rw [e, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro l _
  have z := ok.2 l h
  unfold total at z
  simp_rw [← mul_assoc]
  rw [← Finset.sum_mul, z, zero_mul]

theorem one_leaf (t : Query r n) (sa : Signs a) (sb : Signs b)
    (j₀ : J) (i₀ : Fin (n j₀)) (ok : Survives r a b leaf) :
    ∃ l q, UnitSign q ∧ ∀ j i, leaf j i = l ∧ b j i = q * a j i := by
  have rb : Relation r (total b) := by
    simpa using project_leaf ok (fun _ => 1)
  obtain ⟨q, uq, eq⟩ := aligned t sa sb ok.1 rb
  let l := leaf j₀ i₀
  let x (y : A) : ℤ := if y = l then 1 else -1
  have sx : Signs (n := n) (fun j i => b j i * x (leaf j i)) := by
    intro j i
    dsimp [x]
    rcases sb j i with w | w <;> split <;> simp [w, UnitSign]
  obtain ⟨p, _, ep⟩ := aligned t sa sx ok.1 (project_leaf ok x)
  have e : p = q := by
    have w := ep j₀ i₀
    have y := eq j₀ i₀
    rcases sa j₀ i₀ with c | c <;> simp [x, l, c] at w y <;> omega
  refine ⟨l, q, uq, ?_⟩
  intro j i
  refine ⟨?_, eq j i⟩
  by_contra bad
  have u := ep j i
  simp [x, bad, e, ← eq j i] at u
  rcases sb j i with c | c <;> omega

theorem surviving_modes (t : Query r n) (sa : Signs a) (sb : Signs b)
    (j₀ : J) (i₀ : Fin (n j₀)) :
    Survives r a b leaf ↔ Relation r (total a) ∧ Full n (total a) ∧
      ∃ l q, UnitSign q ∧ ∀ j i, leaf j i = l ∧ b j i = q * a j i := by
  constructor
  · intro ok
    exact ⟨ok.1, column_full t sa ok.1, one_leaf t sa sb j₀ i₀ ok⟩
  · rintro ⟨ra, _, l, q, _, h⟩
    refine ⟨ra, ?_⟩
    intro y k
    have el : ∀ j i, leaf j i = l := fun j i => (h j i).1
    have eb : ∀ j i, b j i = q * a j i := fun j i => (h j i).2
    by_cases hit : l = y
    · have base := ra k
      unfold total at base ⊢
      simp only [el, hit, ite_true, eb, ← Finset.mul_sum]
      have p : ∀ j, r j k * (q * ∑ i, a j i) = q * (r j k * ∑ i, a j i) := by
        intro j
        ring
      simp_rw [p]
      rw [← Finset.mul_sum, base, mul_zero]
    · simp [total, el, hit]

theorem profile_hit (t : Query r n) (j₀ : J) (i₀ : Fin (n j₀)) (l : A) :
    (∃ a b : Copies n ℤ, ∃ labels : Copies n A, Signs a ∧ Signs b ∧
      Survives r a b labels) ↔ ∃ u, Relation r u ∧ Full n u := by
  constructor
  · rintro ⟨a, b, labels, sa, _, ok⟩
    exact ⟨total a, ok.1, column_full t sa ok.1⟩
  · rintro ⟨u, ru, fu⟩
    let a : Copies n ℤ := fun j _ => if u j = (n j : ℤ) then 1 else -1
    have sa : Signs a := by
      intro j i
      dsimp [a]
      split <;> simp [UnitSign]
    have eq : total a = u := by
      funext j
      have f := fu j
      by_cases h : u j = (n j : ℤ)
      · simp [total, a, h]
      · simp [total, a, h]
        omega
    refine ⟨a, a, (fun _ _ => l), sa, sa, ?_⟩
    apply (surviving_modes t sa sa j₀ i₀).mpr
    rw [eq]
    exact ⟨ru, fu, l, 1, Or.inl rfl, fun _ _ => ⟨rfl, (one_mul _).symm⟩⟩

end Profile479

#print axioms Profile479.negate
#print axioms Profile479.half_relation
#print axioms Profile479.split_halves
#print axioms Profile479.split_relation
#print axioms Profile479.lower_neg
#print axioms Profile479.full_alternative
#print axioms Profile479.sum_skip
#print axioms Profile479.parity_skip
#print axioms Profile479.query_full
#print axioms Profile479.query_unique
#print axioms Profile479.sum_bounds
#print axioms Profile479.saturated
#print axioms Profile479.column_full
#print axioms Profile479.aligned
#print axioms Profile479.project_leaf
#print axioms Profile479.one_leaf
#print axioms Profile479.surviving_modes
#print axioms Profile479.profile_hit
