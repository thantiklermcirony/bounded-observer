import FromInside.OwnTime

/-!
# Do you see me as I see you?

A web may have a rest of its own. Can those inside find it, or do they all see each other alike? It depends on what a body counts. If it counts the records that it meets, it reads the wall clock. If it counts how much happens between two of its looks, nobody can tell who is at rest.
-/

open Matrix Topology
open scoped Matrix.Norms.L2Operator Pointwise ComplexOrder

namespace InsideKernel.SeeingAlike

open MyLine Almost Meetings Larger OneMore NoTick OwnTime

/-! ## A row of light -/

section RowOfLight

/-- Some records go one way and some go the other. Each of the one kind meets each of the other kind once. Two meet at a time. -/
def rowOf (m n : ℕ) (l : Fin (m + 1) × Fin (n + 1)) : Two (Fin (m + 1) ⊕ Fin (n + 1)) := ⟨(Sum.inl l.1, Sum.inr l.2), Sum.inl_ne_inr⟩

/-- A list that tells all of it, each meeting once, and never a later one before an earlier one. -/
structure Told {m n : ℕ} (o : List (Fin (m + 1) × Fin (n + 1))) : Prop where
  all : ∀ l, l ∈ o
  once : o.Nodup
  order : o.Pairwise fun x y => ¬ y ≤ x

theorem a_row_can_be_told (m n : ℕ) : ∃ o : List (Fin (m + 1) × Fin (n + 1)), Told o := by
  let s : Finset (Fin (m + 1) ×ₗ Fin (n + 1)) := Finset.univ
  refine ⟨(s.sort (· ≤ ·)).map ofLex, ⟨fun l => ?_, ?_, ?_⟩⟩
  · exact List.mem_map.mpr ⟨toLex l, (Finset.mem_sort _).mpr (Finset.mem_univ _), rfl⟩
  · exact (Finset.sort_nodup _ _).map ofLex.injective
  · refine List.pairwise_map.mpr ?_
    refine ((Finset.pairwise_sort s (· ≤ ·)).and (Finset.sort_nodup s (· ≤ ·))).imp fun {x y} hxy hyx => ?_
    exact hxy.2 (le_antisymm hxy.1 (Prod.Lex.toLex_mono hyx))

theorem Told.earlier {m n : ℕ} {o : List (Fin (m + 1) × Fin (n + 1))} (h : Told o) {o1 o2 : List (Fin (m + 1) × Fin (n + 1))} {l : Fin (m + 1) × Fin (n + 1)} (e : o = o1 ++ l :: o2) {k : Fin (m + 1) × Fin (n + 1)} (kl : k ≤ l) (ne : k ≠ l) : k ∈ o1 := by
  have hk := h.all k
  have p := h.order
  rw [e] at hk p
  rcases List.mem_append.mp hk with hk | hk
  · exact hk
  · exact absurd kl ((List.pairwise_cons.mp (List.pairwise_append.mp p).2.1).1 k ((List.mem_cons.mp hk).resolve_left ne))

theorem Told.later {m n : ℕ} {o : List (Fin (m + 1) × Fin (n + 1))} (h : Told o) {o1 o2 : List (Fin (m + 1) × Fin (n + 1))} {l : Fin (m + 1) × Fin (n + 1)} (e : o = o1 ++ l :: o2) {k : Fin (m + 1) × Fin (n + 1)} (lk : l ≤ k) (ne : k ≠ l) : k ∈ o2 := by
  have hk := h.all k
  have p := h.order
  rw [e] at hk p
  rcases List.mem_append.mp hk with hk | hk
  · exact absurd lk ((List.pairwise_append.mp p).2.2 k hk l List.mem_cons_self)
  · exact (List.mem_cons.mp hk).resolve_left ne

theorem after_meeting {J L : Type*} {who : L → Two J} {S : Set J} {l : L} {o : List L} (hl : l ∈ o) (h : (who l).1.1 ∈ S) : (who l).1.2 ∈ after who S o := by
  obtain ⟨o1, o2, rfl⟩ := List.append_of_mem hl
  rw [after_append, after_cons]
  exact sub_after who _ o2 (Or.inr ⟨Or.inl (sub_after who S o1 h), Or.inr rfl⟩)

theorem before_meeting {J L : Type*} {who : L → Two J} {S : Set J} {l : L} {o : List L} (hl : l ∈ o) (h : (who l).1.1 ∈ S) : (who l).1.2 ∈ before who o S := by
  rw [before_is]; exact after_meeting (List.mem_reverse.mpr hl) h

/-- **All of it lies between two looks:** one at the first record that goes the one way, before anything happens, and one at the last of them, when all is over. -/
theorem the_row_lies_between {m n : ℕ} {o : List (Fin (m + 1) × Fin (n + 1))} (h : Told o) : Between (rowOf m n) (Sum.inl 0) (Sum.inl (Fin.last m)) o := by
  constructor
  · intro o1 l o2 e
    by_cases z : l.1 = 0
    · exact Or.inl (by change Sum.inl l.1 ∈ _; rw [z]; exact sub_after _ _ _ rfl)
    · have : ((0, l.2) : Fin (m + 1) × Fin (n + 1)) ∈ o1 := h.earlier e ⟨Fin.zero_le _, le_rfl⟩ fun h => z (congrArg Prod.fst h).symm
      exact Or.inr (after_meeting (who := rowOf m n) (l := (0, l.2)) this rfl)
  · intro o1 l o2 e
    by_cases z : l.1 = Fin.last m
    · exact Or.inl (by change Sum.inl l.1 ∈ _; rw [z]; exact sub_before _ _ _ rfl)
    · have : ((Fin.last m, l.2) : Fin (m + 1) × Fin (n + 1)) ∈ o2 := h.later e ⟨Fin.le_last _, le_rfl⟩ fun h => z (congrArg Prod.fst h).symm
      exact Or.inr (before_meeting (who := rowOf m n) (l := (Fin.last m, l.2)) this rfl)

/-- **How much happens is a product, and how many are there is a sum.** Between the two looks there are as many meetings as the one kind times the other, and as many records as the one kind and the other together. -/
theorem happenings_and_records {m n : ℕ} {o : List (Fin (m + 1) × Fin (n + 1))} (h : Told o) : o.length = (m + 1) * (n + 1) ∧ (after (rowOf m n) {Sum.inl 0} o).ncard = (m + 1) + (n + 1) := by
  constructor
  · rw [← List.toFinset_card_of_nodup h.once, show o.toFinset = Finset.univ from Finset.eq_univ_of_forall fun l => List.mem_toFinset.mpr (h.all l), Finset.card_univ, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin]
  · have all : after (rowOf m n) {Sum.inl 0} o = Set.univ := Set.eq_univ_of_forall fun j => by
      have both : ∀ l : Fin (m + 1) × Fin (n + 1), Sum.inl l.1 ∈ after (rowOf m n) {Sum.inl 0} o ∧ Sum.inr l.2 ∈ after (rowOf m n) {Sum.inl 0} o := fun l => by
        obtain ⟨o1, o2, e⟩ := List.append_of_mem (h.all l)
        have b := (the_row_lies_between h).fore o1 l o2 e
        rw [e, after_append, after_cons]
        exact ⟨sub_after _ _ o2 (Or.inr ⟨b, Or.inl rfl⟩), sub_after _ _ o2 (Or.inr ⟨b, Or.inr rfl⟩)⟩
      rcases j with i | i
      · exact (both (i, 0)).1
      · exact (both (0, i)).2
    rw [all, Set.ncard_univ, Nat.card_eq_fintype_card, Fintype.card_sum, Fintype.card_fin, Fintype.card_fin]

end RowOfLight

/-! ## Bodies in a row -/

section Bodies

/-- How much happens between two moments. Each is told by how many of the one kind and how many of the other have gone by. -/
def happens (x y : ℝ × ℝ) : ℝ := (y.1 - x.1) * (y.2 - x.2)

/-- A body goes steadily. In each unit of the wall's time `a` of the one kind go by it, and `b` of the other. It is at rest in the web if it meets as many of both. -/
structure Body where
  a : ℝ
  b : ℝ
  ha : 0 < a
  hb : 0 < b

/-- Where it is when the wall shows `t`. All part at nothing. -/
def Body.way (P : Body) (t : ℝ) : ℝ × ℝ := (P.a * t, P.b * t)

/-- Its own count: the root of how much has happened between the parting and now. -/
noncomputable def Body.own (P : Body) (t : ℝ) : ℝ := √(happens 0 (P.way t))

/-- How many records it has met. -/
def Body.met (P : Body) (t : ℝ) : ℝ := (P.way t).1 + (P.way t).2

theorem Body.own_is (P : Body) (t : ℝ) : P.own t = √((P.a * t) * (P.b * t)) := by simp [Body.own, happens, Body.way]

/-- The first moment of `Q` that can have heard of the moment `t` of `P`. -/
def FirstNews (P Q : Body) (t T : ℝ) : Prop := IsLeast {s | P.way t ≤ Q.way s} T

theorem first_news {P Q : Body} (h : P.a * Q.b ≤ Q.a * P.b) {t : ℝ} (ht : 0 ≤ t) : FirstNews P Q t (P.b * t / Q.b) ∧ FirstNews Q P t (Q.a * t / P.a) := by
  have p1 := P.ha; have p2 := P.hb; have q1 := Q.ha; have q2 := Q.hb
  refine ⟨⟨⟨?_, ?_⟩, fun s hs => ?_⟩, ⟨⟨?_, ?_⟩, fun s hs => ?_⟩⟩
  · change P.a * t ≤ Q.a * (P.b * t / Q.b)
    rw [← mul_div_assoc, le_div_iff₀ q2]; nlinarith [mul_le_mul_of_nonneg_right h ht]
  · change P.b * t ≤ Q.b * (P.b * t / Q.b)
    rw [mul_div_cancel₀ _ q2.ne']
  · rw [div_le_iff₀ q2, mul_comm s]; exact hs.2
  · change Q.a * t ≤ P.a * (Q.a * t / P.a)
    rw [mul_div_cancel₀ _ p1.ne']
  · change Q.b * t ≤ P.b * (Q.a * t / P.a)
    rw [← mul_div_assoc, le_div_iff₀ p1]; nlinarith [mul_le_mul_of_nonneg_right h ht]
  · rw [div_le_iff₀ p1, mul_comm s]; exact hs.1

theorem steady_is_alike {k : ℝ} (hk : 0 < k) : Alike fun s => k * s := ⟨fun s hs => mul_pos hk hs, fun c s _ _ => by ring⟩

/-- **You see me as I see you.** Two bodies go steadily in a row that has a rest of its own, and each counts the root of how much happens. Then one rule holds for both: what the one sends at its own count `s` reaches the other at its own count `f s`, whichever of them sends. So neither can tell from the other which of them is at rest. -/
theorem bodies_see_each_other_alike (P Q : Body) : ∃ f, Alike f ∧ ∀ t, 0 ≤ t → (∃ T, FirstNews P Q t T ∧ Q.own T = f (P.own t)) ∧ ∃ T, FirstNews Q P t T ∧ P.own T = f (Q.own t) := by
  wlog h : P.a * Q.b ≤ Q.a * P.b generalizing P Q
  · obtain ⟨f, hf, all⟩ := this Q P (by rw [mul_comm Q.a, mul_comm P.a]; linarith)
    exact ⟨f, hf, fun t ht => (all t ht).symm⟩
  have p1 := P.ha; have p2 := P.hb; have q1 := Q.ha; have q2 := Q.hb
  have kk : 0 < Q.a * P.b / (P.a * Q.b) := by positivity
  refine ⟨_, steady_is_alike (Real.sqrt_pos.mpr kk), fun t ht => ⟨⟨_, (first_news h ht).1, ?_⟩, ⟨_, (first_news h ht).2, ?_⟩⟩⟩
  · rw [Body.own_is, Body.own_is, ← Real.sqrt_mul kk.le]; congr 1; field_simp
  · rw [Body.own_is, Body.own_is, ← Real.sqrt_mul kk.le]; congr 1; field_simp

/-- **A stretch makes any body the one at rest.** It lets more of the one kind go by and fewer of the other. It changes neither what comes before what, nor how much happens between two moments. -/
theorem a_stretch_changes_nothing {c : ℝ} (hc : 0 < c) (x y : ℝ × ℝ) : ((c * x.1, x.2 / c) ≤ (c * y.1, y.2 / c) ↔ x ≤ y) ∧ happens (c * x.1, x.2 / c) (c * y.1, y.2 / c) = happens x y := by
  constructor
  · rw [Prod.mk_le_mk, mul_le_mul_iff_right₀ hc, div_le_div_iff_of_pos_right hc]; rfl
  · simp only [happens]; field_simp

theorem any_body_can_be_at_rest (P Q : Body) : ∃ c, 0 < c ∧ ∃ r, 0 < r ∧ ∀ t, (c * (P.way t).1, (P.way t).2 / c) = Q.way (r * t) ∧ Q.own (r * t) = P.own t := by
  have p1 := P.ha; have p2 := P.hb; have q1 := Q.ha; have q2 := Q.hb
  have hr : 0 < √(P.a * P.b / (Q.a * Q.b)) := Real.sqrt_pos.mpr (by positivity)
  have sq : √(P.a * P.b / (Q.a * Q.b)) ^ 2 = P.a * P.b / (Q.a * Q.b) := Real.sq_sqrt (by positivity)
  set r := √(P.a * P.b / (Q.a * Q.b))
  have key : P.a * P.b = r ^ 2 * (Q.a * Q.b) := by rw [sq]; field_simp
  refine ⟨Q.a * r / P.a, by positivity, r, hr, fun t => ?_⟩
  have e : (Q.a * r / P.a * (P.way t).1, (P.way t).2 / (Q.a * r / P.a)) = Q.way (r * t) := by
    refine Prod.ext ?_ ?_
    · change Q.a * r / P.a * (P.a * t) = Q.a * (r * t); field_simp
    · change P.b * t / (Q.a * r / P.a) = Q.b * (r * t)
      rw [div_div_eq_mul_div, div_eq_iff (by positivity)]; linear_combination t * key
  refine ⟨e, ?_⟩
  have := (a_stretch_changes_nothing (c := Q.a * r / P.a) (by positivity) 0 (P.way t)).2
  simp only [Prod.fst_zero, Prod.snd_zero, mul_zero, zero_div] at this
  rw [Body.own, Body.own, ← e, ← this]; rfl

/-- **Only whoever counts the records they meet can find the rest of the web.** For each unit of own time one meets at least two, and just two only at rest. It is like the glow of the sky, which tells everybody how they go through it. -/
theorem counting_records_finds_the_rest (P : Body) {t : ℝ} (ht : 0 < t) : 2 * P.own t ≤ P.met t ∧ (2 * P.own t = P.met t ↔ P.a = P.b) := by
  have p1 := P.ha; have p2 := P.hb
  have w := moving_clocks_go_slow (t := (P.a * t + P.b * t) / 2) (r := (P.a * t - P.b * t) / 2) (by rw [abs_le]; constructor <;> nlinarith [mul_pos p1 ht, mul_pos p2 ht])
  rw [show (P.a * t + P.b * t) / 2 + (P.a * t - P.b * t) / 2 = P.a * t by ring, show (P.a * t + P.b * t) / 2 - (P.a * t - P.b * t) / 2 = P.b * t by ring, ← Body.own_is] at w
  change 2 * P.own t ≤ P.a * t + P.b * t ∧ (2 * P.own t = P.a * t + P.b * t ↔ P.a = P.b)
  refine ⟨by linarith [w.1], ⟨fun e => ?_, fun e => ?_⟩⟩
  · have := w.2.mp (by linarith)
    exact mul_right_cancel₀ ht.ne' (by linarith : P.a * t = P.b * t)
  · have := w.2.mpr (by rw [e]; ring)
    linarith

/-- **A body that its own echo holds together is shorter when it goes.** Its far end goes the same way, `p` ahead by the one kind and `q` behind by the other. Its echo, there and back, takes `q / b + p / a`. Let as much happen between sending and hearing as in every body of its kind, `N`. Then its length, both ends told when the wall shows the same, is half the root of `N` times `√(1 - v ^ 2)`, where `v` is its speed. -/
theorem a_moving_body_is_shorter (P : Body) {p q N : ℝ} (hp : 0 < p) (hq : 0 < q) (t : ℝ) (amount : happens (P.way t) (P.way (t + (q / P.b + p / P.a))) = N) :
    IsLeast {s | P.way t ≤ (P.a * s + p, P.b * s - q)} (t + q / P.b) ∧ IsLeast {s | (P.a * (t + q / P.b) + p, P.b * (t + q / P.b) - q) ≤ P.way s} (t + (q / P.b + p / P.a)) ∧
      ∀ d, (P.a * d + p) + (P.b * d - q) = 0 → ((P.a * d + p) - (P.b * d - q)) / 2 = √N / 2 * √(1 - ((P.a - P.b) / (P.a + P.b)) ^ 2) := by
  have p1 := P.ha; have p2 := P.hb
  refine ⟨⟨⟨?_, ?_⟩, fun s hs => ?_⟩, ⟨⟨?_, ?_⟩, fun s hs => ?_⟩, fun d hd => ?_⟩
  · change P.a * t ≤ P.a * (t + q / P.b) + p
    have : 0 < P.a * (q / P.b) := by positivity
    nlinarith
  · change P.b * t ≤ P.b * (t + q / P.b) - q
    rw [mul_add, mul_div_cancel₀ _ p2.ne']; linarith
  · have h2 : P.b * t ≤ P.b * s - q := hs.2
    rw [← sub_nonneg, show s - (t + q / P.b) = (P.b * s - q - P.b * t) / P.b by field_simp; ring]
    exact div_nonneg (by linarith) p2.le
  · change P.a * (t + q / P.b) + p ≤ P.a * (t + (q / P.b + p / P.a))
    rw [← add_assoc, mul_add P.a (t + q / P.b), mul_div_cancel₀ _ p1.ne']
  · change P.b * (t + q / P.b) - q ≤ P.b * (t + (q / P.b + p / P.a))
    have : 0 < P.b * (p / P.a) := by positivity
    nlinarith
  · have h1 : P.a * (t + q / P.b) + p ≤ P.a * s := hs.1
    rw [← sub_nonneg, show s - (t + (q / P.b + p / P.a)) = (P.a * s - (P.a * (t + q / P.b) + p)) / P.a by field_simp; ring]
    exact div_nonneg (by linarith) p1.le
  · have s1 : 0 < P.a + P.b := by linarith
    have hd' : d = (q - p) / (P.a + P.b) := by rw [eq_div_iff s1.ne']; linarith
    have hN : N = (P.a * q + P.b * p) ^ 2 / (P.a * P.b) := by rw [← amount]; simp only [happens, Body.way]; field_simp; ring
    have e : N * (1 - ((P.a - P.b) / (P.a + P.b)) ^ 2) = (2 * ((P.a * q + P.b * p) / (P.a + P.b))) ^ 2 := by rw [hN]; field_simp; ring
    have N0 : 0 ≤ N := by rw [hN]; positivity
    rw [div_mul_eq_mul_div, ← Real.sqrt_mul N0, e, Real.sqrt_sq (by positivity), hd']
    field_simp; ring

end Bodies

/-! ## Three ways across -/

section ThreeWays

theorem quad_two (a d : ℝ) (b : ℂ) (x : Fin 2 → ℂ) : star x ⬝ᵥ (!![(a : ℂ), b; star b, (d : ℂ)] *ᵥ x) = ((a * ‖x 0‖ ^ 2 + 2 * (star (x 0) * b * x 1).re + d * ‖x 1‖ ^ 2 : ℝ) : ℂ) := by
  have n : ∀ z : ℂ, ((‖z‖ ^ 2 : ℝ) : ℂ) = star z * z := fun z => by rw [← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self]; rfl
  have r : ((2 * (star (x 0) * b * x 1).re : ℝ) : ℂ) = star (x 0) * b * x 1 + star (star (x 0) * b * x 1) := by
    rw [Complex.ofReal_mul, Complex.re_eq_add_conj]; push_cast; rw [mul_div_cancel₀ _ two_ne_zero]; rfl
  rw [Complex.ofReal_add, Complex.ofReal_add, r, Complex.ofReal_mul, Complex.ofReal_mul, n, n]
  simp only [dotProduct, mulVec, Fin.sum_univ_two, Pi.star_apply, of_apply, cons_val', cons_val_zero, cons_val_one, cons_val_fin_one, star_mul', star_star]
  ring

/-- When a table of two is never below nothing. -/
theorem never_below_iff (a d : ℝ) (b : ℂ) : (!![(a : ℂ), b; star b, (d : ℂ)]).PosSemidef ↔ 0 ≤ a ∧ 0 ≤ d ∧ ‖b‖ ^ 2 ≤ a * d := by
  constructor
  · intro h
    obtain ⟨a', d', b', ha, hd, hb, e, -⟩ := table_of_two h
    have e1 : (a : ℂ) = a' := by simpa using congrFun (congrFun e 0) 0
    have e2 : (d : ℂ) = d' := by simpa using congrFun (congrFun e 1) 1
    have e3 : b = b' := by simpa using congrFun (congrFun e 0) 1
    rw [Complex.ofReal_inj.mp e1, Complex.ofReal_inj.mp e2, e3]; exact ⟨ha, hd, hb⟩
  · rintro ⟨ha, hd, hb⟩
    refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun x => ?_
    · ext i j; fin_cases i <;> fin_cases j <;> simp
    · rw [quad_two]
      refine Complex.zero_le_real.mpr ?_
      have h1 : |(star (x 0) * b * x 1).re| ≤ ‖x 0‖ * ‖b‖ * ‖x 1‖ := (Complex.abs_re_le_norm _).trans (by rw [norm_mul, norm_mul, norm_star])
      have h2 : ‖b‖ ≤ √a * √d := by rw [← Real.sqrt_mul ha]; exact Real.le_sqrt_of_sq_le hb
      have h3 : ‖x 0‖ * ‖b‖ * ‖x 1‖ ≤ ‖x 0‖ * (√a * √d) * ‖x 1‖ := by gcongr
      have h4 := neg_abs_le (star (x 0) * b * x 1).re
      nlinarith [sq_nonneg (√a * ‖x 0‖ - √d * ‖x 1‖), Real.sq_sqrt ha, Real.sq_sqrt hd]

/-- Let one of the two be at rest. Then both questions are about four numbers. -/
theorem in_numbers {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) (hY : Y.PosDef) : ∃ (m a d : ℝ) (b : ℂ), 0 < m ∧ 0 ≤ a ∧ 0 ≤ d ∧ X.det = ((m ^ 2 : ℝ) : ℂ) ∧ Y.det = ((a * d - ‖b‖ ^ 2 : ℝ) : ℂ) ∧
    ∀ k : ℝ, 0 < k → (((k : ℂ) • Y - X).PosSemidef ↔ 0 ≤ k * a - m ∧ 0 ≤ k * d - m ∧ k ^ 2 * ‖b‖ ^ 2 ≤ (k * a - m) * (k * d - m)) ∧ (((k : ℂ) • X - Y).PosSemidef ↔ 0 ≤ k * m - a ∧ 0 ≤ k * m - d ∧ ‖b‖ ^ 2 ≤ (k * m - a) * (k * m - d)) := by
  obtain ⟨g, m, hg, hm, e⟩ := (someone_goes_along_iff hX.posSemidef).mpr hX.det_pos.ne'
  have ug : IsUnit g := (Matrix.isUnit_iff_isUnit_det g).mpr (by rw [hg]; exact isUnit_one)
  have hZ : (g * Y * gᴴ).PosSemidef := hY.posSemidef.mul_mul_conjTranspose_same g
  obtain ⟨a, d, b, ha, hd, hb, form, dt⟩ := table_of_two hZ
  refine ⟨m, a, d, b, hm, ha, hd, ?_, by rw [← interval_invariant g Y hg, dt], fun k hk => ?_⟩
  · rw [← interval_invariant g X hg, e, det_smul, det_one, mul_one, Fintype.card_fin]; push_cast; rfl
  have c1 : ((k : ℂ) • Y - X).PosSemidef ↔ ((k : ℂ) • (g * Y * gᴴ) - (m : ℂ) • 1).PosSemidef := by
    rw [← e, ← ug.posSemidef_star_right_conjugate_iff, star_eq_conjTranspose, mul_sub, sub_mul, mul_smul_comm, smul_mul_assoc]
  have c2 : ((k : ℂ) • X - Y).PosSemidef ↔ ((k : ℂ) • ((m : ℂ) • 1) - g * Y * gᴴ).PosSemidef := by
    rw [← e, ← ug.posSemidef_star_right_conjugate_iff, star_eq_conjTranspose, mul_sub, sub_mul, mul_smul_comm, smul_mul_assoc]
  have f1 : (k : ℂ) • (g * Y * gᴴ) - (m : ℂ) • 1 = !![((k * a - m : ℝ) : ℂ), (k : ℂ) * b; star ((k : ℂ) * b), ((k * d - m : ℝ) : ℂ)] := by
    rw [form]; ext i j; fin_cases i <;> fin_cases j <;> simp
  have f2 : (k : ℂ) • ((m : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)) - g * Y * gᴴ = !![((k * m - a : ℝ) : ℂ), -b; star (-b), ((k * m - d : ℝ) : ℂ)] := by
    rw [form]; ext i j; fin_cases i <;> fin_cases j <;> simp
  rw [c1, c2, f1, f2, never_below_iff, never_below_iff, norm_neg, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hk, mul_pow]
  exact ⟨Iff.rfl, Iff.rfl⟩

/-- The two weights of a table of two, the smaller and the greater. -/
theorem two_weights {a d n : ℝ} (hn : 0 ≤ n) (ha : 0 ≤ a) (hd : 0 ≤ d) (hD : 0 < a * d - n) : ∃ u w, 0 < u ∧ u ≤ w ∧ u * w = a * d - n ∧ u + w = a + d ∧ u ≤ a ∧ u ≤ d ∧ a ≤ w ∧ d ≤ w := by
  have s2 : √((a - d) ^ 2 + 4 * n) ^ 2 = (a - d) ^ 2 + 4 * n := Real.sq_sqrt (by positivity)
  have s0 : 0 ≤ √((a - d) ^ 2 + 4 * n) := Real.sqrt_nonneg _
  have sa : |a - d| ≤ √((a - d) ^ 2 + 4 * n) := Real.abs_le_sqrt (by linarith)
  set s := √((a - d) ^ 2 + 4 * n)
  obtain ⟨sa1, sa2⟩ := abs_le.mp sa
  have prod : (a + d - s) / 2 * ((a + d + s) / 2) = a * d - n := by linear_combination -s2 / 4
  have less : s < a + d := by
    by_contra h; push Not at h
    have : (a + d - s) / 2 * ((a + d + s) / 2) ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
    linarith
  exact ⟨(a + d - s) / 2, (a + d + s) / 2, by linarith, by linarith, prod, by ring, by linarith, by linarith, by linarith, by linarith⟩

/-- Whether news has come is one comparison: with the smaller weight for the one, with the greater for the other. -/
theorem one_comparison {m a d n u w k : ℝ} (hk : 0 < k) (uw : u ≤ w) (pr : u * w = a * d - n) (su : u + w = a + d) (ua : u ≤ a) (ud : u ≤ d) (aw : a ≤ w) (dw : d ≤ w) :
    ((0 ≤ k * a - m ∧ 0 ≤ k * d - m ∧ k ^ 2 * n ≤ (k * a - m) * (k * d - m)) ↔ m ≤ k * u) ∧ ((0 ≤ k * m - a ∧ 0 ≤ k * m - d ∧ n ≤ (k * m - a) * (k * m - d)) ↔ w ≤ k * m) := by
  have e1 : (k * a - m) * (k * d - m) - k ^ 2 * n = (k * u - m) * (k * w - m) := by linear_combination -k ^ 2 * pr + k * m * su
  have e2 : (k * m - a) * (k * m - d) - n = (k * m - u) * (k * m - w) := by linear_combination -pr + k * m * su
  have kw : k * u ≤ k * w := mul_le_mul_of_nonneg_left uw hk.le
  have ka : k * u ≤ k * a := mul_le_mul_of_nonneg_left ua hk.le
  have kd : k * u ≤ k * d := mul_le_mul_of_nonneg_left ud hk.le
  have ks : k * u + k * w = k * a + k * d := by linear_combination k * su
  refine ⟨⟨fun ⟨h1, h2, h3⟩ => ?_, fun h => ⟨by linarith, by linarith, ?_⟩⟩, ⟨fun ⟨h1, h2, h3⟩ => ?_, fun h => ⟨by linarith, by linarith, ?_⟩⟩⟩
  · by_contra c; push Not at c
    have : 0 < (k * u - m) * (m - k * w) ∨ 0 ≤ m - k * w := by
      by_cases z : m < k * w
      · exact Or.inl (mul_pos_of_neg_of_neg (by linarith) (by linarith))
      · exact Or.inr (by linarith)
    rcases this with z | z
    · nlinarith
    · linarith
  · have := mul_nonneg (by linarith : 0 ≤ k * u - m) (by linarith : 0 ≤ k * w - m)
    linarith
  · by_contra c; push Not at c
    by_cases z : u < k * m
    · have := mul_neg_of_pos_of_neg (by linarith : 0 < k * m - u) (by linarith : k * m - w < 0)
      linarith
    · linarith
  · have := mul_nonneg (by linarith : 0 ≤ k * m - u) (by linarith : 0 ≤ k * m - w)
    linarith

/-- Both questions at once, as two comparisons. The product of `u` and `w` is the determinant of `Y`. -/
theorem in_weights {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) (hY : Y.PosDef) : ∃ m u w : ℝ, 0 < m ∧ 0 < u ∧ 0 < w ∧ X.det = ((m ^ 2 : ℝ) : ℂ) ∧ Y.det = ((u * w : ℝ) : ℂ) ∧
    ∀ k : ℝ, 0 < k → (((k : ℂ) • Y - X).PosSemidef ↔ m ≤ k * u) ∧ (((k : ℂ) • X - Y).PosSemidef ↔ w ≤ k * m) := by
  obtain ⟨m, a, d, b, hm, ha, hd, dX, dY, all⟩ := in_numbers hX hY
  have D0 : 0 < a * d - ‖b‖ ^ 2 := by have := hY.det_pos; rw [dY] at this; exact Complex.zero_lt_real.mp this
  obtain ⟨u, w, u0, uw, pr, su, ua, ud, aw, dw⟩ := two_weights (sq_nonneg ‖b‖) ha hd D0
  refine ⟨m, u, w, hm, u0, u0.trans_le uw, dX, by rw [dY, pr], fun k hk => ?_⟩
  have c := one_comparison (m := m) hk uw pr su ua ud aw dw
  exact ⟨(all k hk).1.trans c.1, (all k hk).2.trans c.2⟩

/-- **You see me as I see you, three ways across.** A moment of a body that goes steadily is a table of two, as every step is. Let the units of two bodies have the same own time. Then the `k`th moment of yours can have heard of my first exactly if the `k`th of mine can have heard of your first. -/
theorem alike_three_ways {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) (hY : Y.PosDef) (same : X.det = Y.det) {k : ℝ} (hk : 0 < k) : ((k : ℂ) • Y - X).PosSemidef ↔ ((k : ℂ) • X - Y).PosSemidef := by
  obtain ⟨m, u, w, hm, hu, hw, dX, dY, all⟩ := in_weights hX hY
  have e : m ^ 2 = u * w := by rw [dX, dY] at same; exact Complex.ofReal_inj.mp same
  rw [(all k hk).1, (all k hk).2]
  have e' : w * (k * u) = m * (k * m) := by linear_combination -k * e
  constructor
  · intro h
    refine le_of_mul_le_mul_left ?_ hm
    rw [← e', mul_comm m w]; exact mul_le_mul_of_nonneg_left h hw.le
  · intro h
    refine le_of_mul_le_mul_left ?_ hw
    rw [e', mul_comm w m]; exact mul_le_mul_of_nonneg_left h hm.le

/-- **And only then.** If we see each other alike, then our units have the same own time. -/
theorem alike_only_then {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) (hY : Y.PosDef) (alike : ∀ k : ℝ, 0 < k → (((k : ℂ) • Y - X).PosSemidef ↔ ((k : ℂ) • X - Y).PosSemidef)) : X.det = Y.det := by
  obtain ⟨m, u, w, hm, hu, hw, dX, dY, all⟩ := in_weights hX hY
  have both : ∀ k : ℝ, 0 < k → (m ≤ k * u ↔ w ≤ k * m) := fun k hk => by rw [← (all k hk).1, ← (all k hk).2]; exact alike k hk
  have h1 := (both (m / u) (by positivity)).mp (by rw [div_mul_cancel₀ _ hu.ne'])
  have h2 := (both (w / m) (by positivity)).mpr (by rw [div_mul_cancel₀ _ hm.ne'])
  rw [div_mul_eq_mul_div, le_div_iff₀ hu] at h1
  rw [div_mul_eq_mul_div, le_div_iff₀ hm] at h2
  rw [dX, dY, show m ^ 2 = u * w by nlinarith]
/-- A moment told by four numbers. -/
noncomputable def table (v : Fin 4 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ := !![(v 0 : ℂ), v 1 + v 2 * Complex.I; star (v 1 + v 2 * Complex.I), (v 3 : ℂ)]

/-- What lies between the parting and the moment `X`. -/
def lies (X : Matrix (Fin 2) (Fin 2) ℂ) : Set (Fin 4 → ℝ) := {v | (table v).PosSemidef ∧ (X - table v).PosSemidef}

theorem in_numbers_rest {v : Fin 4 → ℝ} : v ∈ lies 1 ↔ (0 ≤ v 0 ∧ 0 ≤ v 3 ∧ v 1 ^ 2 + v 2 ^ 2 ≤ v 0 * v 3) ∧ 0 ≤ 1 - v 0 ∧ 0 ≤ 1 - v 3 ∧ v 1 ^ 2 + v 2 ^ 2 ≤ (1 - v 0) * (1 - v 3) := by
  have n : ‖(v 1 + v 2 * Complex.I : ℂ)‖ ^ 2 = v 1 ^ 2 + v 2 ^ 2 := by rw [← Complex.normSq_eq_norm_sq, Complex.normSq_add_mul_I]
  have f : 1 - table v = !![((1 - v 0 : ℝ) : ℂ), -(v 1 + v 2 * Complex.I); star (-(v 1 + v 2 * Complex.I)), ((1 - v 3 : ℝ) : ℂ)] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [table]
  change (table v).PosSemidef ∧ (1 - table v).PosSemidef ↔ _
  rw [f, table, never_below_iff, never_below_iff, norm_neg, n]

theorem something_happens : MeasureTheory.volume (lies 1) ≠ 0 ∧ MeasureTheory.volume (lies 1) ≠ ⊤ := by
  constructor
  · have sub : Metric.ball (![1 / 2, 0, 0, 1 / 2] : Fin 4 → ℝ) (1 / 10) ⊆ lies 1 := fun v hv => by
      have h := (dist_pi_lt_iff (by norm_num : (0 : ℝ) < 1 / 10)).mp hv
      have h0 := abs_lt.mp (by simpa [Real.dist_eq] using h 0)
      have h1 := abs_lt.mp (by simpa [Real.dist_eq] using h 1)
      have h2 := abs_lt.mp (by simpa [Real.dist_eq] using h 2)
      have h3 := abs_lt.mp (by simpa [Real.dist_eq] using h 3)
      norm_num at h0 h1 h2 h3
      exact in_numbers_rest.mpr ⟨⟨by linarith, by linarith, by nlinarith⟩, by linarith, by linarith, by nlinarith⟩
    exact (lt_of_lt_of_le (Metric.measure_ball_pos _ _ (by norm_num)) (MeasureTheory.measure_mono sub)).ne'
  · have sub : lies 1 ⊆ Set.Icc (fun _ => -1) fun _ => 1 := fun v hv => by
      obtain ⟨⟨a, b, c⟩, d, e, -⟩ := in_numbers_rest.mp hv
      have one : v 1 ^ 2 + v 2 ^ 2 ≤ 1 := by nlinarith
      have h1 := abs_le.mp (abs_le_one_iff_mul_self_le_one.mpr (by nlinarith [sq_nonneg (v 2)] : v 1 * v 1 ≤ 1))
      have h2 := abs_le.mp (abs_le_one_iff_mul_self_le_one.mpr (by nlinarith [sq_nonneg (v 1)] : v 2 * v 2 ≤ 1))
      constructor <;> intro i <;> fin_cases i
      exacts [by simp; linarith, h1.1, h2.1, by simp; linarith, by simp; linarith, h1.2, h2.2, by simp; linarith]
    exact ((MeasureTheory.measure_mono sub).trans_lt isCompact_Icc.measure_lt_top).ne

/-- **How much happens is the fourth power of own time.** Let there be as many meetings in each equal stretch of the web. Then how much happens between the parting and the moment `X` goes by the own time of `X` alone, and not by how fast one goes: by its fourth power, with three ways across. (The determinant of `X` is the square of its own time.) -/
theorem how_much_happens_three_ways {X : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) : MeasureTheory.volume (lies X) = ENNReal.ofReal (X.det.re ^ 2) * MeasureTheory.volume (lies 1) := by
  obtain ⟨a, d, b, ha, hd, hb, form, dt⟩ := table_of_two hX.posSemidef
  have D0 : 0 < a * d - ‖b‖ ^ 2 := by have := hX.det_pos; rw [dt] at this; exact Complex.zero_lt_real.mp this
  have a0 : 0 < a := lt_of_le_of_ne ha fun e => by rw [← e] at D0; nlinarith [sq_nonneg ‖b‖]
  set p := √a with hp
  have p0 : 0 < p := Real.sqrt_pos.mpr a0
  have pp : p ^ 2 = a := Real.sq_sqrt ha
  set q := √((a * d - ‖b‖ ^ 2) / a) with hq
  have q0 : 0 < q := Real.sqrt_pos.mpr (by positivity)
  have qq : q ^ 2 = (a * d - ‖b‖ ^ 2) / a := Real.sq_sqrt (by positivity)
  set r := b.re / p with hr
  set i := b.im / p with hi
  let l : Matrix (Fin 2) (Fin 2) ℂ := !![(p : ℂ), 0; r - i * Complex.I, (q : ℂ)]
  let M : Matrix (Fin 4) (Fin 4) ℝ := !![p ^ 2, 0, 0, 0; p * r, p * q, 0, 0; p * i, 0, p * q, 0; r ^ 2 + i ^ 2, 2 * q * r, 2 * q * i, q ^ 2]
  have detM : M.det = (p * q) ^ 4 := by simp [M, det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]; ring
  have pr : p * r = b.re := mul_div_cancel₀ _ p0.ne'
  have pi : p * i = b.im := mul_div_cancel₀ _ p0.ne'
  have nb : ‖b‖ ^ 2 = b.re ^ 2 + b.im ^ 2 := by rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]; ring
  have dq : r ^ 2 + i ^ 2 + q ^ 2 = d := by
    have : p ^ 2 * (r ^ 2 + i ^ 2 + q ^ 2) = p ^ 2 * d := by rw [qq, pp, mul_add, mul_div_cancel₀ _ a0.ne', ← pp, nb, ← pr, ← pi]; ring
    exact mul_left_cancel₀ (pow_pos p0 2).ne' this
  have moved : ∀ v, table (M.mulVecLin v) = l * table v * lᴴ := fun v => by
    rw [Matrix.mulVecLin_apply]
    ext x y
    fin_cases x <;> fin_cases y <;> simp [table, M, l, Matrix.mul_apply, mulVec, dotProduct, Fin.sum_univ_succ, conjTranspose_apply] <;> ring_nf <;> simp [Complex.I_sq]
  have whole : l * lᴴ = X := by
    have b' : b = ((p * r : ℝ) : ℂ) + ((p * i : ℝ) : ℂ) * Complex.I := by rw [pr, pi, Complex.re_add_im]
    rw [form, b', ← pp, ← dq]
    ext x y
    fin_cases x <;> fin_cases y <;> simp [l, Matrix.mul_apply, conjTranspose_apply] <;> ring_nf <;> simp [Complex.I_sq]
  have ul : IsUnit l := (Matrix.isUnit_iff_isUnit_det l).mpr (by simp [l, det_fin_two_of, p0.ne', q0.ne'])
  have pre : lies 1 = M.mulVecLin ⁻¹' lies X := Set.ext fun v => by
    change (table v).PosSemidef ∧ (1 - table v).PosSemidef ↔ (table (M.mulVecLin v)).PosSemidef ∧ (X - table (M.mulVecLin v)).PosSemidef
    rw [moved, ← whole, show l * lᴴ - l * table v * lᴴ = l * (1 - table v) * lᴴ by rw [mul_sub, sub_mul, mul_one], ← star_eq_conjTranspose, ul.posSemidef_star_right_conjugate_iff, ul.posSemidef_star_right_conjugate_iff]
  have dM : LinearMap.det (M.mulVecLin) = (p * q) ^ 4 := by rw [Matrix.det_mulVecLin, detM]
  have pos : 0 < (p * q) ^ 4 := by positivity
  have dX : X.det.re ^ 2 = (p * q) ^ 4 := by
    rw [dt, Complex.ofReal_re, show a * d - ‖b‖ ^ 2 = (p * q) ^ 2 by rw [mul_pow, pp, qq, mul_div_cancel₀ _ a0.ne']]; ring
  rw [pre, MeasureTheory.Measure.addHaar_preimage_linearMap _ (by rw [dM]; exact pos.ne'), dM, dX, abs_of_pos (inv_pos.mpr pos), ← mul_assoc, ← ENNReal.ofReal_mul pos.le, mul_inv_cancel₀ pos.ne', ENNReal.ofReal_one, one_mul]

/-- **You see me as I see you exactly if equally much happens.** Two bodies go steadily, anyhow, with three ways across. Each has a unit of its own. They see each other alike exactly if as much happens in the unit of the one as in the unit of the other. So whoever makes their moments by how much happens in them cannot find out who is at rest. -/
theorem alike_exactly_if_equally_much_happens {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) (hY : Y.PosDef) :
    (∀ k : ℝ, 0 < k → (((k : ℂ) • Y - X).PosSemidef ↔ ((k : ℂ) • X - Y).PosSemidef)) ↔ MeasureTheory.volume (lies X) = MeasureTheory.volume (lies Y) := by
  have real : ∀ {Z : Matrix (Fin 2) (Fin 2) ℂ}, Z.PosDef → 0 < Z.det.re ∧ Z.det = (Z.det.re : ℂ) := fun hZ => by
    have := Complex.pos_iff.mp hZ.det_pos
    exact ⟨this.1, Complex.ext rfl (by simpa using this.2.symm)⟩
  constructor
  · intro h
    rw [how_much_happens_three_ways hX, how_much_happens_three_ways hY, alike_only_then hX hY h]
  · intro h k hk
    rw [how_much_happens_three_ways hX, how_much_happens_three_ways hY, ENNReal.mul_left_inj something_happens.1 something_happens.2, ENNReal.ofReal_eq_ofReal_iff (sq_nonneg _) (sq_nonneg _)] at h
    exact alike_three_ways hX hY (by rw [(real hX).2, (real hY).2, (pow_left_inj₀ (real hX).1.le (real hY).1.le two_ne_zero).mp h]) hk
end ThreeWays

/-! ## A body under one law -/

section OneLaw

/-- One tick of a row in which one and the same law holds at every meeting, for a wave that turns by `k` from place to place. The part `sin m` turns round. -/
noncomputable def tickOf (k m : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![Complex.exp (k * Complex.I) * Complex.cos m, -(Complex.exp (k * Complex.I) * Complex.sin m); Complex.exp (-(k * Complex.I)) * Complex.sin m, Complex.exp (-(k * Complex.I)) * Complex.cos m]

/-- **How its wave turns in a tick.** The wave comes back as itself, turned by `w`, exactly if `cos w = cos m * cos k`. -/
theorem how_its_wave_turns (k m w : ℝ) : (tickOf k m - Complex.exp (w * Complex.I) • 1).det = 0 ↔ Real.cos w = Real.cos m * Real.cos k := by
  have inv : ∀ x : ℝ, Complex.exp (x * Complex.I) * Complex.exp (-(x * Complex.I)) = 1 := fun x => by rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  have two : ∀ x : ℝ, Complex.exp (x * Complex.I) + Complex.exp (-(x * Complex.I)) = 2 * Complex.cos x := fun x => by rw [Complex.two_cos, neg_mul]
  have one : Complex.cos m ^ 2 + Complex.sin m ^ 2 = 1 := by rw [add_comm]; exact Complex.sin_sq_add_cos_sq _
  have e : (tickOf k m - Complex.exp (w * Complex.I) • 1).det = 2 * Complex.exp (w * Complex.I) * (Complex.cos w - Complex.cos m * Complex.cos k) := by
    have f : tickOf k m - Complex.exp (w * Complex.I) • 1 = !![Complex.exp (k * Complex.I) * Complex.cos m - Complex.exp (w * Complex.I), -(Complex.exp (k * Complex.I) * Complex.sin m); Complex.exp (-(k * Complex.I)) * Complex.sin m, Complex.exp (-(k * Complex.I)) * Complex.cos m - Complex.exp (w * Complex.I)] := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [tickOf]
    rw [f, det_fin_two_of]
    linear_combination (Complex.cos m ^ 2 + Complex.sin m ^ 2) * inv k + one - Complex.exp (w * Complex.I) * Complex.cos m * two k + Complex.exp (w * Complex.I) * two w - inv w
  rw [e, mul_eq_zero, or_iff_right (mul_ne_zero two_ne_zero (Complex.exp_ne_zero _)), sub_eq_zero]
  exact_mod_cast Iff.rfl

/-- The turn in a tick. -/
noncomputable def turn (m k : ℝ) : ℝ := Real.arccos (Real.cos m * Real.cos k)

/-- The speed of a body made of such waves. -/
noncomputable def speed (m k : ℝ) : ℝ := Real.cos m * Real.sin k / Real.sin (turn m k)

theorem cos_turn (m k : ℝ) : Real.cos (turn m k) = Real.cos m * Real.cos k := by
  have h : |Real.cos m * Real.cos k| ≤ 1 := by rw [abs_mul]; exact (mul_le_mul (Real.abs_cos_le_one m) (Real.abs_cos_le_one k) (abs_nonneg _) zero_le_one).trans_eq (one_mul 1)
  exact Real.cos_arccos (abs_le.mp h).1 (abs_le.mp h).2

theorem sin_turn_sq (m k : ℝ) : Real.sin (turn m k) ^ 2 = Real.sin m ^ 2 + (Real.cos m * Real.sin k) ^ 2 := by
  have h := Real.sin_sq_add_cos_sq (turn m k)
  rw [cos_turn] at h
  linear_combination h - Real.sin_sq_add_cos_sq m - Real.cos m ^ 2 * Real.sin_sq_add_cos_sq k

theorem sin_turn_pos {m : ℝ} (hm : 0 < Real.sin m) (k : ℝ) : 0 < Real.sin (turn m k) := by
  have n : 0 ≤ Real.sin (turn m k) := Real.sin_nonneg_of_mem_Icc ⟨Real.arccos_nonneg _, Real.arccos_le_pi _⟩
  refine lt_of_le_of_ne n fun e => ?_
  have := sin_turn_sq m k
  rw [← e] at this
  nlinarith [sq_nonneg (Real.cos m * Real.sin k), pow_pos hm 2]

/-- The speed is how the turn in a tick changes with the turn from place to place. So a bundle of near waves goes with it. -/
theorem speed_is_its_speed {m : ℝ} (hm : 0 < Real.sin m) (k : ℝ) : HasDerivAt (turn m) (speed m k) k := by
  have pos := sin_turn_pos hm k
  have sq : Real.sin (turn m k) = √(1 - (Real.cos m * Real.cos k) ^ 2) := Real.sin_arccos _
  have lt : 0 < 1 - (Real.cos m * Real.cos k) ^ 2 := Real.sqrt_pos.mp (sq ▸ pos)
  have h1 : Real.cos m * Real.cos k ≠ -1 := fun e => by rw [e] at lt; norm_num at lt
  have h2 : Real.cos m * Real.cos k ≠ 1 := fun e => by rw [e] at lt; norm_num at lt
  have d : HasDerivAt (turn m) _ k := (Real.hasDerivAt_arccos h1 h2).comp k ((Real.hasDerivAt_cos k).const_mul (Real.cos m))
  exact d.congr_deriv (by rw [speed, sq]; ring)

/-- **What is exact.** Let the body go with speed `v`. Then `sin m = √(1 - v ^ 2) * sin w`, for every `m` and every wave. So it never goes as fast as light. -/
theorem what_is_exact {m : ℝ} (hm : 0 < Real.sin m) (k : ℝ) : speed m k ^ 2 < 1 ∧ √(1 - speed m k ^ 2) * Real.sin (turn m k) = Real.sin m := by
  have pos := sin_turn_pos hm k
  have e : 1 - speed m k ^ 2 = (Real.sin m / Real.sin (turn m k)) ^ 2 := by
    rw [speed, div_pow, div_pow, eq_div_iff (pow_pos pos 2).ne', sub_mul, div_mul_cancel₀ _ (pow_pos pos 2).ne', one_mul, sin_turn_sq]; ring
  have p : 0 < Real.sin m / Real.sin (turn m k) := div_pos hm pos
  refine ⟨by nlinarith [pow_pos p 2], ?_⟩
  rw [e, Real.sqrt_sq p.le, div_mul_cancel₀ _ pos.ne']

theorem near_sin {x w : ℝ} (h0 : 0 ≤ x) (hw : x ≤ w) (h1 : w ≤ 1) : |x * Real.sin x - x ^ 2| ≤ 7 / 32 * w ^ 4 := by
  have b := Real.sin_bound (x := x) (by rw [abs_of_nonneg h0]; linarith)
  rw [abs_of_nonneg h0] at b
  obtain ⟨b1, b2⟩ := abs_le.mp b
  have x4 : x ^ 4 ≤ w ^ 4 := by gcongr
  have x5 : x * x ^ 4 ≤ x ^ 4 := mul_le_of_le_one_left (by positivity) (by linarith)
  have m1 := mul_le_mul_of_nonneg_left b1 h0
  have m2 := mul_le_mul_of_nonneg_left b2 h0
  have p := pow_nonneg h0 4
  rw [abs_le]; constructor <;> nlinarith

theorem near_cos {x w : ℝ} (h0 : 0 ≤ x) (hw : x ≤ w) (h1 : w ≤ 1) : |Real.cos x - (1 - x ^ 2 / 2)| ≤ 5 / 96 * w ^ 4 := by
  have b := Real.cos_bound (x := x) (by rw [abs_of_nonneg h0]; linarith)
  rw [abs_of_nonneg h0] at b
  have x4 : x ^ 4 ≤ w ^ 4 := by gcongr
  linarith

theorem the_rest_is_small {m k w : ℝ} (hm : 0 ≤ m) (hk : 0 ≤ k) (mw : m ≤ w) (kw : k ≤ w) (w1 : w ≤ 1) (hcos : Real.cos w = Real.cos m * Real.cos k) :
    |w * Real.sin w - k * Real.sin k - m * Real.sin m + (1 - Real.cos m) * (k * Real.sin k)| ≤ 75 / 32 * w ^ 4 := by
  have w0 : 0 ≤ w := hm.trans mw
  obtain ⟨a1, a2⟩ := abs_le.mp (near_sin w0 le_rfl w1)
  obtain ⟨b1, b2⟩ := abs_le.mp (near_sin hm mw w1)
  obtain ⟨c1, c2⟩ := abs_le.mp (near_sin hk kw w1)
  obtain ⟨d1, d2⟩ := abs_le.mp (near_cos w0 le_rfl w1)
  obtain ⟨e1, e2⟩ := abs_le.mp (near_cos hm mw w1)
  obtain ⟨f1, f2⟩ := abs_le.mp (near_cos hk kw w1)
  have m2 : m ^ 2 ≤ w ^ 2 := by gcongr
  have k2 : k ^ 2 ≤ w ^ 2 := by gcongr
  have um0 : 0 ≤ 1 - Real.cos m := by linarith [Real.cos_le_one m]
  have uk0 : 0 ≤ 1 - Real.cos k := by linarith [Real.cos_le_one k]
  have um1 : 1 - Real.cos m ≤ w ^ 2 / 2 := by linarith [Real.one_sub_sq_div_two_le_cos (x := m)]
  have uk1 : 1 - Real.cos k ≤ w ^ 2 / 2 := by linarith [Real.one_sub_sq_div_two_le_cos (x := k)]
  have sk0 : 0 ≤ Real.sin k := Real.sin_nonneg_of_nonneg_of_le_pi hk (by linarith [Real.pi_gt_three])
  have ks0 : 0 ≤ k * Real.sin k := mul_nonneg hk sk0
  have ks1 : k * Real.sin k ≤ w ^ 2 := (mul_le_mul_of_nonneg_left (Real.sin_le hk) hk).trans (by rw [← sq]; exact k2)
  have uu0 : 0 ≤ (1 - Real.cos m) * (1 - Real.cos k) := mul_nonneg um0 uk0
  have uu1 : (1 - Real.cos m) * (1 - Real.cos k) ≤ w ^ 4 / 4 := (mul_le_mul um1 uk1 uk0 (by positivity)).trans_eq (by ring)
  have g0 : 0 ≤ (1 - Real.cos m) * (k * Real.sin k) := mul_nonneg um0 ks0
  have g1 : (1 - Real.cos m) * (k * Real.sin k) ≤ w ^ 4 / 2 := (mul_le_mul um1 ks1 ks0 (by positivity)).trans_eq (by ring)
  have w4 : 0 ≤ w ^ 4 := by positivity
  have expand : Real.cos w = 1 - (1 - Real.cos m) - (1 - Real.cos k) + (1 - Real.cos m) * (1 - Real.cos k) := by rw [hcos]; ring
  generalize (1 - Real.cos m) * (1 - Real.cos k) = uu at *
  generalize (1 - Real.cos m) * (k * Real.sin k) = g at *
  clear hcos m2 k2 um0 uk0 um1 uk1 sk0 ks0 ks1
  rw [abs_le]; constructor <;> linarith

/-- **Its own clock goes slow as Einstein says, the nearer the less it turns in a tick.** Along its way its wave turns by `w - k * v` in a tick. At rest it turns by `m`. The two differ by the factor `√(1 - v ^ 2)`, up to three times the third power of `w`. -/
theorem its_own_clock_goes_slow {m k : ℝ} (hm : 0 < m) (hk : 0 ≤ k) (hk1 : k ≤ 1) (small : turn m k ≤ 1) (hm1 : m ≤ 1) :
    |(turn m k - k * speed m k) - m * √(1 - speed m k ^ 2)| ≤ 3 * turn m k ^ 3 := by
  have pi3 := Real.pi_gt_three
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi hm (by linarith)
  have pos := sin_turn_pos sm k
  have cm0 : 0 ≤ Real.cos m := Real.cos_nonneg_of_neg_pi_div_two_le_of_le (by linarith) (by linarith)
  have ck0 : 0 ≤ Real.cos k := Real.cos_nonneg_of_neg_pi_div_two_le_of_le (by linarith) (by linarith)
  have hcos := cos_turn m k
  have mw : m ≤ turn m k := by
    rw [turn, ← Real.arccos_cos hm.le (by linarith : m ≤ Real.pi)]
    nth_rewrite 2 [Real.arccos_cos hm.le (by linarith : m ≤ Real.pi)]
    exact Real.antitone_arccos (mul_le_of_le_one_right cm0 (Real.cos_le_one k))
  have kw : k ≤ turn m k := by
    rw [turn, ← Real.arccos_cos hk (by linarith : k ≤ Real.pi)]
    nth_rewrite 2 [Real.arccos_cos hk (by linarith : k ≤ Real.pi)]
    exact Real.antitone_arccos (mul_le_of_le_one_left ck0 (Real.cos_le_one m))
  have root : √(1 - speed m k ^ 2) = Real.sin m / Real.sin (turn m k) := by rw [eq_div_iff pos.ne']; exact (what_is_exact sm k).2
  rw [root, speed]
  set w := turn m k
  have w0 : 0 < w := hm.trans_le mw
  have asOne : w - k * (Real.cos m * Real.sin k / Real.sin w) - m * (Real.sin m / Real.sin w) = (w * Real.sin w - k * Real.sin k - m * Real.sin m + (1 - Real.cos m) * (k * Real.sin k)) / Real.sin w := by
    field_simp; ring
  have sw : 25 / 32 * w ≤ Real.sin w := by
    have := (abs_le.mp (Real.sin_bound (x := w) (by rw [abs_of_pos w0]; exact small))).1
    rw [abs_of_pos w0] at this
    have w3 : w ^ 3 ≤ w := by nlinarith [mul_pos w0 w0]
    have w4' : w ^ 4 ≤ w := by nlinarith [mul_pos w0 w0, pow_pos w0 3]
    nlinarith
  rw [asOne, abs_div, abs_of_pos pos, div_le_iff₀ pos]
  refine (the_rest_is_small hm.le hk mw kw small hcos).trans ?_
  have := mul_le_mul_of_nonneg_left sw (by positivity : 0 ≤ 3 * w ^ 3)
  linarith

/-- **Its wave counts how much happens.** Its wave turns by `w` in a tick, and a bundle of near waves goes with speed `v`. Such a body meets `1 + v` of the one kind and `1 - v` of the other in a tick. In `T` ticks its wave turns, along its own way, by `m` times the root of how much happens, up to `3 * T * w ^ 3`. So it need not know what it counts: by this count bodies see each other alike. -/
theorem its_wave_counts_what_happens {m k : ℝ} (hm : 0 < m) (hk : 0 ≤ k) (hk1 : k ≤ 1) (small : turn m k ≤ 1) (hm1 : m ≤ 1) :
    (tickOf k m - Complex.exp (turn m k * Complex.I) • 1).det = 0 ∧ HasDerivAt (turn m) (speed m k) k ∧ ∃ P : Body, P.a = 1 + speed m k ∧ P.b = 1 - speed m k ∧ ∀ T, 0 ≤ T → |T * (turn m k - k * speed m k) - m * P.own T| ≤ 3 * T * turn m k ^ 3 := by
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi hm (by linarith [Real.pi_gt_three])
  obtain ⟨v1, v2⟩ := abs_lt.mp ((sq_lt_one_iff_abs_lt_one _).mp (what_is_exact sm k).1)
  refine ⟨(how_its_wave_turns k m _).mpr (cos_turn m k), speed_is_its_speed sm k, ⟨1 + speed m k, 1 - speed m k, by linarith, by linarith⟩, rfl, rfl, fun T hT => ?_⟩
  have o : Body.own ⟨1 + speed m k, 1 - speed m k, by linarith, by linarith⟩ T = T * √(1 - speed m k ^ 2) := by
    rw [Body.own_is, show (1 + speed m k) * T * ((1 - speed m k) * T) = T ^ 2 * (1 - speed m k ^ 2) by ring, Real.sqrt_mul (sq_nonneg T), Real.sqrt_sq hT]
  rw [o, show T * (turn m k - k * speed m k) - m * (T * √(1 - speed m k ^ 2)) = T * ((turn m k - k * speed m k) - m * √(1 - speed m k ^ 2)) by ring, abs_mul, abs_of_nonneg hT]
  exact (mul_le_mul_of_nonneg_left (its_own_clock_goes_slow hm hk hk1 small hm1) hT).trans_eq (by ring)

end OneLaw

end InsideKernel.SeeingAlike
