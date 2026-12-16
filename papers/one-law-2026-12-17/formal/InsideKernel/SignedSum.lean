import InsideKernel.Web

/-!
# Rule 3 in its usual form

`joined` writes rule 3 as a recursion. Here it is shown to equal the usual signed sum over all
permutations, with one value for each cycle, for any values whatever.

* `joined_eq_signedSum`: the two forms agree.
* `tour_start`: under rule 1, the value of a cycle does not depend on where it is entered.
* `web_rules_usual`: the rules for a web, with rule 3 in its usual form.
-/

namespace InsideKernel.Reconstruction

open scoped ComplexOrder

universe u v

section SignedSum

variable {M : Type*} [Monoid M]

/-- The trips `a i`, `a (σ i)`, `a (σ (σ i))`, ... joined in order, once round the cycle of `i`. -/
noncomputable def tour {k : ℕ} (a : Fin k → M) (σ : Equiv.Perm (Fin k)) (i : Fin k) : M :=
  ((List.range (Function.minimalPeriod σ i)).map fun m => a (σ^[m] i)).prod

/-- `i` has the highest number in its cycle. Each cycle has one such member, used to name it. -/
def Top {k : ℕ} (σ : Equiv.Perm (Fin k)) (i : Fin k) : Prop := ∀ m : ℕ, σ^[m] i ≤ i

open Classical in
/-- The usual form of rule 3: sum over all permutations, with sign, the product over the cycles of
the value of the trips joined along each cycle. -/
noncomputable def signedSum (W : M → ℂ) (k : ℕ) (a : Fin k → M) : ℂ :=
  ∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) * ∏ i, if Top σ i then W (tour a σ i) else 1

/-- Under rule 1, the value of a cycle does not depend on where it is entered. -/
theorem tour_start (W : M → ℂ) (cyc : ∀ g h, W (g * h) = W (h * g)) {k : ℕ} (a : Fin k → M)
    (σ : Equiv.Perm (Fin k)) (i : Fin k) : W (tour a σ (σ i)) = W (tour a σ i) := by
  have hp : i ∈ Function.periodicPts σ := Function.Injective.mem_periodicPts σ.injective i
  have hpos := Function.minimalPeriod_pos_of_mem_periodicPts hp
  obtain ⟨q, hq⟩ := Nat.exists_eq_succ_of_ne_zero hpos.ne'
  have hlast : σ^[q + 1] i = i := by
    have := Function.iterate_minimalPeriod (f := σ) (x := i)
    rwa [hq] at this
  have e1 : tour a σ (σ i) = ((List.range q).map fun m => a (σ^[m + 1] i)).prod * a i := by
    rw [tour, Function.minimalPeriod_apply hp, hq, List.range_succ, List.map_append, List.prod_append]
    simp only [← Function.iterate_succ_apply, List.map_cons, List.map_nil, List.prod_cons,
      List.prod_nil, mul_one, Nat.succ_eq_add_one, hlast]
  have e2 : tour a σ i = a i * ((List.range q).map fun m => a (σ^[m + 1] i)).prod := by
    rw [tour, hq, List.range_succ_eq_map, List.map_cons, List.prod_cons, List.map_map]
    rfl
  rw [e1, e2, cyc]

/-! ### Slipping one more trip into a cycle -/

section Insert

variable {k : ℕ} (σ : Equiv.Perm (Fin (k + 1))) (e : Equiv.Perm (Fin k)) (J : Fin k → Prop)
  [DecidablePred J]

/-- The number of steps of `σ` that cover `m` steps of `e`. -/
def steps (i : Fin k) : ℕ → ℕ
  | 0 => 0
  | m + 1 => steps i m + if J (e^[m] i) then 2 else 1

theorem le_steps (i : Fin k) (m : ℕ) : m ≤ steps e J i m := by
  induction m with
  | zero => exact le_rfl
  | succ m ih => rw [steps]; split_ifs <;> omega

theorem steps_cover (i : Fin k) (m q : ℕ) (h : q < steps e J i m) :
    ∃ t < m, q = steps e J i t ∨ (q = steps e J i t + 1 ∧ J (e^[t] i)) := by
  induction m with
  | zero => exact absurd h (Nat.not_lt_zero _)
  | succ m ih =>
    by_cases h1 : q < steps e J i m
    · obtain ⟨t, ht, h2⟩ := ih h1
      exact ⟨t, ht.trans (Nat.lt_succ_self m), h2⟩
    · refine ⟨m, Nat.lt_succ_self m, ?_⟩
      rw [steps] at h
      by_cases hJ : J (e^[m] i)
      · rw [if_pos hJ] at h
        by_cases h2 : q = steps e J i m
        · exact Or.inl h2
        · exact Or.inr ⟨by omega, hJ⟩
      · rw [if_neg hJ] at h
        exact Or.inl (by omega)

variable (h1 : ∀ i, J i → σ i.succ = 0 ∧ σ 0 = (e i).succ) (h2 : ∀ i, ¬ J i → σ i.succ = (e i).succ)
include h1 h2

theorem iterate_steps (i : Fin k) (m : ℕ) : σ^[steps e J i m] i.succ = (e^[m] i).succ := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [steps, Function.iterate_succ_apply']
    by_cases hJ : J (e^[m] i)
    · rw [if_pos hJ, Function.iterate_succ_apply', Function.iterate_succ_apply', ih, (h1 _ hJ).1,
        (h1 _ hJ).2]
    · rw [if_neg hJ, Function.iterate_succ_apply', ih, h2 _ hJ]

/-- After any number of steps `σ` is either where `e` has been, or at the trip slipped in. -/
theorem iterate_cases (i : Fin k) (q : ℕ) :
    (∃ t, σ^[q] i.succ = (e^[t] i).succ ∧ q = steps e J i t) ∨ σ^[q] i.succ = 0 := by
  obtain ⟨t, -, h | ⟨h, hJ⟩⟩ := steps_cover e J i (q + 1) q (le_steps e J i (q + 1))
  · exact Or.inl ⟨t, by rw [h, iterate_steps σ e J h1 h2], h⟩
  · refine Or.inr ?_
    rw [h, Function.iterate_succ_apply', iterate_steps σ e J h1 h2, (h1 _ hJ).1]

theorem top_succ (i : Fin k) : Top σ i.succ ↔ Top e i := by
  constructor
  · intro h m
    have := h (steps e J i m)
    rw [iterate_steps σ e J h1 h2] at this
    exact Fin.succ_le_succ_iff.mp this
  · intro h q
    rcases iterate_cases σ e J h1 h2 i q with ⟨t, ht, -⟩ | h0
    · rw [ht]; exact Fin.succ_le_succ_iff.mpr (h t)
    · rw [h0]; exact Fin.zero_le _

theorem period_succ (i : Fin k) :
    Function.minimalPeriod σ i.succ = steps e J i (Function.minimalPeriod e i) := by
  have hp := Function.minimalPeriod_pos_of_mem_periodicPts
    (Function.Injective.mem_periodicPts e.injective i)
  have hs := Function.minimalPeriod_pos_of_mem_periodicPts
    (Function.Injective.mem_periodicPts σ.injective i.succ)
  apply le_antisymm
  · refine Function.IsPeriodicPt.minimalPeriod_le (hp.trans_le (le_steps e J i _)) ?_
    change σ^[_] i.succ = i.succ
    rw [iterate_steps σ e J h1 h2, Function.iterate_minimalPeriod]
  · by_contra hc
    obtain ⟨t, ht, h | ⟨h, hJ⟩⟩ := steps_cover e J i _ _ (not_le.mp hc)
    · have hr : σ^[Function.minimalPeriod σ i.succ] i.succ = i.succ := Function.iterate_minimalPeriod
      rw [h, iterate_steps σ e J h1 h2] at hr
      have hr' : e^[t] i = i := Fin.succ_injective _ hr
      rcases Nat.eq_zero_or_pos t with h0 | h0
      · subst h0
        rw [h] at hs
        exact absurd hs (lt_irrefl _)
      · exact absurd (Function.IsPeriodicPt.minimalPeriod_le h0 hr') (not_le.mpr ht)
    · have hr : σ^[Function.minimalPeriod σ i.succ] i.succ = i.succ := Function.iterate_minimalPeriod
      rw [h, Function.iterate_succ_apply', iterate_steps σ e J h1 h2, (h1 _ hJ).1] at hr
      exact absurd hr.symm (Fin.succ_ne_zero i)

theorem tour_succ (a : Fin (k + 1) → M) (i : Fin k) :
    tour a σ i.succ = tour (fun i => if J i then a i.succ * a 0 else a i.succ) e i := by
  rw [tour, tour, period_succ σ e J h1 h2]
  generalize Function.minimalPeriod e i = m
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [steps, List.range_succ (n := m), List.map_append, List.prod_append, ← ih]
    by_cases hJ : J (e^[m] i)
    · rw [if_pos hJ, List.range_succ, List.range_succ, List.map_append, List.map_append,
        List.prod_append, List.prod_append]
      simp only [List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one, if_pos hJ,
        Function.iterate_succ_apply', iterate_steps σ e J h1 h2, (h1 _ hJ).1, mul_assoc]
    · rw [if_neg hJ, List.range_succ, List.map_append, List.prod_append]
      simp only [List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one, if_neg hJ,
        iterate_steps σ e J h1 h2]

end Insert

/-- **The recursion is the usual signed sum**, for any values and any trips. -/
theorem joined_eq_signedSum (W : M → ℂ) : ∀ (k : ℕ) (a : Fin k → M),
    joined W k a = signedSum W k a := by
  classical
  intro k
  induction k with
  | zero => intro a; simp [joined, signedSum]
  | succ k ih =>
    intro a
    rw [signedSum, ← Equiv.Perm.decomposeFin.symm.sum_comp, Fintype.sum_prod_type, Fin.sum_univ_succ]
    have first : ∑ e : Equiv.Perm (Fin k),
        ((Equiv.Perm.sign (Equiv.Perm.decomposeFin.symm (0, e)) : ℤ) : ℂ) *
          ∏ i, (if Top (Equiv.Perm.decomposeFin.symm (0, e)) i
            then W (tour a (Equiv.Perm.decomposeFin.symm (0, e)) i) else 1)
        = W (a 0) * joined W k (Fin.tail a) := by
      rw [ih, signedSum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun e _ => ?_
      set σ := Equiv.Perm.decomposeFin.symm ((0 : Fin (k + 1)), e) with hσ
      have s0 : σ 0 = 0 := Equiv.Perm.decomposeFin_symm_apply_zero _ _
      have h2 : ∀ i, ¬ False → σ i.succ = (e i).succ := fun i _ => by
        rw [hσ, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_self, Equiv.refl_apply]
      have h1 : ∀ i : Fin k, False → σ i.succ = 0 ∧ σ 0 = (e i).succ := fun i h => h.elim
      have t0 : Top σ 0 := fun m => (Function.iterate_fixed s0 m).le
      have v0 : tour a σ 0 = a 0 := by
        rw [tour, Function.minimalPeriod_eq_one_iff_isFixedPt.mpr s0]; simp
      rw [Fin.prod_univ_succ, if_pos t0, v0]
      simp only [top_succ σ e (fun _ => False) h1 h2, tour_succ σ e (fun _ => False) h1 h2, if_false]
      rw [hσ, Equiv.Perm.decomposeFin.symm_sign, if_pos rfl, one_mul]
      change _ = W (a 0) * (_ * ∏ i, if Top e i then W (tour (fun i => a i.succ) e i) else 1)
      ring
    have rest : ∑ q : Fin k, ∑ e : Equiv.Perm (Fin k),
        ((Equiv.Perm.sign (Equiv.Perm.decomposeFin.symm (q.succ, e)) : ℤ) : ℂ) *
          ∏ i, (if Top (Equiv.Perm.decomposeFin.symm (q.succ, e)) i
            then W (tour a (Equiv.Perm.decomposeFin.symm (q.succ, e)) i) else 1)
        = -∑ j, joined W k (Function.update (Fin.tail a) j (Fin.tail a j * a 0)) := by
      simp only [ih, signedSum]
      rw [Finset.sum_comm, Finset.sum_comm (s := Finset.univ (α := Fin k)), ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [← Equiv.sum_comp e, ← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun j _ => ?_
      set σ := Equiv.Perm.decomposeFin.symm ((e j).succ, e) with hσ
      have s0 : σ 0 = (e j).succ := Equiv.Perm.decomposeFin_symm_apply_zero _ _
      have h1 : ∀ i, i = j → σ i.succ = 0 ∧ σ 0 = (e i).succ := fun i h => by
        subst h
        exact ⟨by rw [hσ, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_apply_right], s0⟩
      have h2 : ∀ i, ¬ i = j → σ i.succ = (e i).succ := fun i h => by
        rw [hσ, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_apply_of_ne_of_ne
          (Fin.succ_ne_zero _) fun h' => h (e.injective (Fin.succ_injective _ h'))]
      have t0 : ¬ Top σ 0 := fun h => by
        have := h 1
        rw [Function.iterate_one, s0] at this
        exact absurd (Fin.le_zero_iff.mp this) (Fin.succ_ne_zero _)
      have hb : (fun i : Fin k => if i = j then a i.succ * a 0 else a i.succ)
          = Function.update (Fin.tail a) j (Fin.tail a j * a 0) := by
        funext i
        by_cases h : i = j
        · subst h; rw [if_pos rfl, Function.update_self]; rfl
        · rw [if_neg h, Function.update_of_ne h]; rfl
      rw [Fin.prod_univ_succ, if_neg t0, one_mul]
      simp only [top_succ σ e (· = j) h1 h2, tour_succ σ e (· = j) h1 h2, hb]
      rw [hσ, Equiv.Perm.decomposeFin.symm_sign, if_neg (Fin.succ_ne_zero _)]
      push_cast
      ring
    rw [first, rest, joined]
    ring

end SignedSum

/-- **The rules for a web, with rule 3 in its usual form.** -/
theorem web_rules_usual {V : Type u} (L : Links.{u, v} V) (n : V → ℕ) (W : ∀ x, L.Hom x x → ℂ) :
    WebRules L n W ↔
      (∀ {x y} (g : L.Hom y x) (h : L.Hom x y), W x (L.comp g h) = W y (L.comp h g)) ∧
      (∀ {x y} (k : ℕ) (g : Fin k → L.Hom x y) (c : Fin k → ℂ),
        (0 : ℂ) ≤ ∑ i, ∑ j, star (c i) * c j * W x (L.comp (L.echo (g i)) (g j))) ∧
      (∀ x (a : Fin (n x + 1) → L.Hom x x), signedSum (W x) (n x + 1) a = 0) ∧
      ∀ x, W x (L.id x) = n x := by
  constructor
  · intro H
    exact ⟨H.cyc, H.pos, fun x a => (joined_eq_signedSum _ _ _).symm.trans (H.bounded x a), H.one⟩
  · rintro ⟨h1, h2, h3, h4⟩
    exact ⟨h1, h2, fun x a => (joined_eq_signedSum _ _ _).trans (h3 x a), h4⟩

end InsideKernel.Reconstruction
