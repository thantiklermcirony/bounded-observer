import InsideKernel.Reconstruction

/-!
# Reconstruction for a web of many observers

Theorem 1 of `THE_CLOSED_KERNEL.md`, for any number of observers, finite or infinite, each with a
capacity of its own.

* `web_rules_iff_quantum`: round trips obey rules 1 to 3 exactly when every link is a complex matrix
  between the records it joins, with the echo as conjugate transpose and the value as the trace.
* `RecordWeb.unique`: the matrices are unique up to one private frame for each observer.

The links are given. Nothing here says which links nature has, and rule 4 is not covered.
-/

namespace InsideKernel.Reconstruction

open scoped ComplexOrder MonoidAlgebra
open MonoidAlgebra

universe u v

/-! ## Links between observers -/

/-- Observers `V` and the links between them. Links that meet can be joined, every observer can stay
put, and every link has an echo, the same link used from its other end. -/
structure Links (V : Type u) where
  Hom : V → V → Type v
  id : ∀ x, Hom x x
  comp : ∀ {x y z}, Hom y z → Hom x y → Hom x z
  echo : ∀ {x y}, Hom x y → Hom y x
  id_comp : ∀ {x y} (g : Hom x y), comp (id y) g = g
  comp_id : ∀ {x y} (g : Hom x y), comp g (id x) = g
  assoc : ∀ {w x y z} (f : Hom y z) (g : Hom x y) (h : Hom w x),
    comp (comp f g) h = comp f (comp g h)
  echo_echo : ∀ {x y} (g : Hom x y), echo (echo g) = g
  echo_comp : ∀ {x y z} (g : Hom y z) (h : Hom x y), echo (comp g h) = comp (echo h) (echo g)

variable {V : Type u} {L : Links.{u, v} V}

theorem Links.echo_id (L : Links.{u, v} V) (x : V) : L.echo (L.id x) = L.id x := by
  have h := L.echo_comp (L.echo (L.id x)) (L.id x)
  rw [L.comp_id, L.echo_echo, L.comp_id] at h
  exact h.symm

/-- The round trips of one observer can be joined. -/
instance (x : V) : Monoid (L.Hom x x) where
  mul := L.comp
  one := L.id x
  mul_assoc := L.assoc
  one_mul := L.id_comp
  mul_one := L.comp_id

/-- The rules for a web of observers, with capacity `n x` at the observer `x`. Only round trips have
values. -/
structure WebRules (L : Links.{u, v} V) (n : V → ℕ) (W : ∀ x, L.Hom x x → ℂ) : Prop where
  /-- Rule 1: a round trip has the same value wherever it is entered. -/
  cyc : ∀ {x y} (g : L.Hom y x) (h : L.Hom x y), W x (L.comp g h) = W y (L.comp h g)
  /-- Rule 2: no negative chances, for any trips from `x` to `y`. -/
  pos : ∀ {x y} (k : ℕ) (g : Fin k → L.Hom x y) (c : Fin k → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j * W x (L.comp (L.echo (g i)) (g j))
  /-- Rule 3: each observer is bounded. -/
  bounded : ∀ x (a : Fin (n x + 1) → L.Hom x x), joined (W x) (n x + 1) a = 0
  one : ∀ x, W x (L.id x) = n x

/-- A web of quantum records: each link is a complex matrix between the records of the observers it
joins, joined links multiply, and the echo is the conjugate transpose. -/
structure RecordWeb (L : Links.{u, v} V) (n : V → ℕ) where
  act : ∀ {x y}, L.Hom x y → Matrix (Fin (n y)) (Fin (n x)) ℂ
  act_id : ∀ x, act (L.id x) = 1
  act_comp : ∀ {x y z} (g : L.Hom y z) (h : L.Hom x y), act (L.comp g h) = act g * act h
  act_echo : ∀ {x y} (g : L.Hom x y), act (L.echo g) = (act g).conjTranspose

variable {n : V → ℕ} {W : ∀ x, L.Hom x x → ℂ}

/-- **Converse.** The round trips of any web of quantum records obey the rules. -/
theorem RecordWeb.rules (Q : RecordWeb L n) : WebRules L n fun _ g => (Q.act g).trace where
  cyc g h := by rw [Q.act_comp, Q.act_comp, Matrix.trace_mul_comm]
  pos k g c := by
    have h := (Matrix.posSemidef_conjTranspose_mul_self (∑ i, c i • Q.act (g i))).trace_nonneg
    convert h using 1
    rw [Matrix.conjTranspose_sum, Matrix.sum_mul]
    simp only [Matrix.conjTranspose_smul, Matrix.mul_sum, Matrix.trace_sum, Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul,
      Q.act_comp, Q.act_echo, mul_assoc]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => mul_left_comm _ _ _
  bounded x a := by
    rw [← joined_comp (fun g : L.Hom x x => Q.act g) (fun g h => Q.act_comp g h)]
    exact joined_trace_zero _
  one x := by rw [Q.act_id, Matrix.trace_one, Fintype.card_fin]

theorem Base.joined_value {G : Type*} [Monoid G] [StarMul G] {W : G → ℂ} (H : Base W) (k : ℕ)
    (y : Fin k → ℂ[G]) : joined H.value k (fun i => (y i : H.Fact)) = joined (ext W) k y :=
  joined_comp (fun a : ℂ[G] => (a : H.Fact)) (fun _ _ => rfl) H.value k y

/-- Rule 3 inside a corner need only be checked on single loops. -/
theorem corner_ext {G : Type*} [Monoid G] (τ : ℂ[G] →ₗ[ℂ] ℂ) (d : ℂ[G]) (k : ℕ)
    (h : ∀ v : Fin k → G, joined τ k (fun i => d * single (v i) 1 * d) = 0) (y : Fin k → ℂ[G]) :
    joined τ k (fun i => d * y i * d) = 0 := by
  let S : ℂ[G] →ₗ[ℂ] ℂ[G] :=
    { toFun := fun a => d * a * d
      map_add' := fun a b => by rw [mul_add, add_mul]
      map_smul' := fun z a => by rw [mul_smul_comm, smul_mul_assoc]; rfl }
  have hz : (joinedM τ k).compLinearMap (fun _ => S) = 0 := by
    refine Module.Basis.ext_multilinear (fun _ => MonoidAlgebra.basis G ℂ) fun v => ?_
    simp only [basis_apply]
    exact h v
  exact congrArg (fun f => f y) hz

/-! ## All links as one collection of steps -/

/-- A step in the web: a link, staying put wherever one is, or nothing possible. -/
inductive Links.Step (L : Links.{u, v} V) : Type (max u v)
  | nil : L.Step
  | stay : L.Step
  | link {x y : V} (g : L.Hom x y) : L.Step

open Classical in
/-- Links that do not meet join to nothing. -/
noncomputable def Links.Step.mul : L.Step → L.Step → L.Step
  | .nil, _ => .nil
  | .stay, b => b
  | .link _, .nil => .nil
  | .link g, .stay => .link g
  | .link (x := y) g, .link (y := y') h => if e : y' = y then .link (L.comp g (e ▸ h)) else .nil

namespace Links.Step

noncomputable instance : Mul L.Step := ⟨Links.Step.mul⟩
instance : One L.Step := ⟨.stay⟩

theorem one_eq : (1 : L.Step) = .stay := rfl
theorem nil_mul (a : L.Step) : .nil * a = .nil := rfl
theorem stay_mul (a : L.Step) : .stay * a = a := rfl
theorem mul_nil (a : L.Step) : a * .nil = .nil := by cases a <;> rfl
theorem mul_stay (a : L.Step) : a * .stay = a := by cases a <;> rfl

theorem link_mul {x y z : V} (g : L.Hom y z) (h : L.Hom x y) :
    (.link g : L.Step) * .link h = .link (L.comp g h) := by
  change Links.Step.mul _ _ = _
  simp [Links.Step.mul]

theorem link_mul_ne {x y y' z : V} (g : L.Hom y z) (h : L.Hom x y') (e : y' ≠ y) :
    (.link g : L.Step) * .link h = .nil := by
  change Links.Step.mul _ _ = _
  simp [Links.Step.mul, e]

noncomputable instance : Monoid L.Step where
  mul_assoc a b c := by
    cases a with
    | nil => rfl
    | stay => rfl
    | @link y z g =>
      cases b with
      | nil => rw [mul_nil, nil_mul, mul_nil]
      | stay => rw [mul_stay, stay_mul]
      | @link x y' h =>
        cases c with
        | nil => rw [mul_nil, mul_nil, mul_nil]
        | stay => rw [mul_stay, mul_stay]
        | @link w x' k =>
          by_cases e1 : y' = y
          · subst e1
            by_cases e2 : x' = x
            · subst e2; rw [link_mul, link_mul, link_mul, link_mul, L.assoc]
            · rw [link_mul, link_mul_ne _ _ e2, link_mul_ne _ _ e2, mul_nil]
          · rw [link_mul_ne _ _ e1, nil_mul]
            by_cases e2 : x' = x
            · subst e2; rw [link_mul, link_mul_ne _ _ e1]
            · rw [link_mul_ne _ _ e2, mul_nil]
  one_mul := stay_mul
  mul_one := mul_stay

instance : StarMul L.Step where
  star
    | .nil => .nil
    | .stay => .stay
    | .link g => .link (L.echo g)
  star_involutive a := by
    cases a with
    | nil => rfl
    | stay => rfl
    | link g => exact congrArg link (L.echo_echo g)
  star_mul a b := by
    cases a with
    | nil => exact (mul_nil _).symm
    | stay => exact (mul_stay _).symm
    | @link y z g =>
      cases b with
      | nil => rfl
      | stay => rfl
      | @link x y' h =>
        by_cases e : y' = y
        · subst e
          rw [link_mul]
          exact (congrArg link (L.echo_comp g h)).trans (link_mul _ _).symm
        · rw [link_mul_ne _ _ e]
          exact (link_mul_ne _ _ (Ne.symm e)).symm

theorem star_link {x y : V} (g : L.Hom x y) : star (.link g : L.Step) = .link (L.echo g) := rfl
theorem star_nil : star (.nil : L.Step) = .nil := rfl
theorem star_stay : star (.stay : L.Step) = .stay := rfl

end Links.Step

open Links.Step

section Finite

variable [Fintype V]

open Classical in
/-- The value of a step: that of a round trip, and zero for a step that does not return. -/
noncomputable def total (n : V → ℕ) (W : ∀ x, L.Hom x x → ℂ) : L.Step → ℂ
  | .nil => 0
  | .stay => ∑ x, (n x : ℂ)
  | .link (x := x) (y := y) g => if e : y = x then W x (e ▸ g) else 0

theorem total_nil : total n W .nil = 0 := rfl
theorem total_stay : total n W .stay = ∑ x, (n x : ℂ) := rfl
theorem total_loop {x : V} (g : L.Hom x x) : total n W (.link g) = W x g := by simp [total]
theorem total_ne {x y : V} (g : L.Hom x y) (h : y ≠ x) : total n W (.link g) = 0 := by
  simp [total, h]

open Classical in
/-- The part of a step that leads from `x` to `y`. -/
noncomputable def part (x y : V) : L.Step → Option (L.Hom x y)
  | .nil => none
  | .stay => if e : x = y then some (e ▸ L.id x) else none
  | .link (x := x') (y := y') g => if e : x' = x ∧ y' = y then some (e.1 ▸ e.2 ▸ g) else none

theorem part_link {x y : V} (g : L.Hom x y) : part x y (.link g) = some g := by simp [part]
theorem part_link_ne {x y x' y' : V} (g : L.Hom x' y') (h : ¬ (x' = x ∧ y' = y)) :
    part x y (.link g) = none := by simp only [part, dif_neg h]
theorem part_stay (x : V) : part x x (.stay : L.Step) = some (L.id x) := by simp [part]
theorem part_stay_ne {x y : V} (h : x ≠ y) : part x y (.stay : L.Step) = none := by simp [part, h]

/-- What two steps have in common on the way from `x` to `y`. -/
noncomputable def pair (W : ∀ x, L.Hom x x → ℂ) (x y : V) (a b : L.Step) : ℂ :=
  match part x y a, part x y b with
  | some g, some h => W x (L.comp (L.echo g) h)
  | _, _ => 0

theorem pair_some {x y : V} {a b : L.Step} {g h : L.Hom x y} (ha : part x y a = some g)
    (hb : part x y b = some h) : pair W x y a b = W x (L.comp (L.echo g) h) := by
  simp only [pair, ha, hb]
theorem pair_left {x y : V} {a b : L.Step} (ha : part x y a = none) : pair W x y a b = 0 := by
  simp only [pair, ha]
theorem pair_right {x y : V} {a b : L.Step} (hb : part x y b = none) : pair W x y a b = 0 := by
  simp only [pair, hb]
  cases part x y a <;> rfl

variable (H : WebRules L n W)
include H

theorem total_pair (a b : L.Step) : total n W (star a * b) = ∑ x, ∑ y, pair W x y a b := by
  classical
  have only : ∀ (F : V → V → ℂ) (x' y' : V), (∀ x y, ¬ (x' = x ∧ y' = y) → F x y = 0) →
      ∑ x, ∑ y, F x y = F x' y' := by
    intro F x' y' h
    rw [Finset.sum_eq_single x' (fun x _ hx => Finset.sum_eq_zero fun y _ =>
        h x y fun e => hx e.1.symm) (by simp),
      Finset.sum_eq_single y' (fun y _ hy => h x' y fun e => hy e.2.symm) (by simp)]
  cases a with
  | nil =>
    rw [star_nil, nil_mul, total_nil]
    exact (Finset.sum_eq_zero fun x _ => Finset.sum_eq_zero fun y _ => pair_left rfl).symm
  | stay =>
    rw [star_stay, stay_mul]
    cases b with
    | nil =>
      exact (Finset.sum_eq_zero fun x _ => Finset.sum_eq_zero fun y _ => pair_right rfl).symm
    | stay =>
      rw [total_stay]
      refine Finset.sum_congr rfl fun x _ => ?_
      rw [Finset.sum_eq_single x (fun y _ hy => pair_left (part_stay_ne hy.symm)) (by simp),
        pair_some (part_stay x) (part_stay x), L.comp_id, L.echo_id, H.one]
    | @link x' y' g =>
      rw [only _ x' y' fun x y h => pair_right (part_link_ne g h)]
      by_cases e : x' = y'
      · subst e
        rw [pair_some (part_stay _) (part_link g), total_loop, L.echo_id, L.id_comp]
      · rw [pair_left (part_stay_ne e), total_ne _ (Ne.symm e)]
  | @link x' y' g =>
    rw [only _ x' y' fun x y h => pair_left (part_link_ne g h), star_link]
    cases b with
    | nil => rw [mul_nil, pair_right rfl, total_nil]
    | stay =>
      rw [mul_stay]
      by_cases e : x' = y'
      · subst e
        rw [pair_some (part_link g) (part_stay _), total_loop, L.comp_id]
      · rw [pair_right (part_stay_ne e), total_ne _ e]
    | @link x y h =>
      by_cases e : y = y'
      · subst e
        rw [link_mul]
        by_cases e' : x = x'
        · subst e'
          rw [total_loop, pair_some (part_link g) (part_link h)]
        · rw [total_ne _ (Ne.symm e'), pair_right (part_link_ne h fun k => e' k.1)]
      · rw [link_mul_ne _ _ e, total_nil, pair_right (part_link_ne h fun k => e k.2)]

theorem total_base : Base (total n W) where
  cyc a b := by
    cases a with
    | nil => rw [nil_mul, mul_nil]
    | stay => rw [stay_mul, mul_stay]
    | @link y z g =>
      cases b with
      | nil => rw [nil_mul, mul_nil]
      | stay => rw [stay_mul, mul_stay]
      | @link x y' h =>
        by_cases e1 : y' = y
        · subst e1
          rw [link_mul]
          by_cases e2 : z = x
          · subst e2
            rw [link_mul, total_loop, total_loop, H.cyc]
          · rw [link_mul_ne _ _ e2, total_ne _ e2, total_nil]
        · rw [link_mul_ne _ _ e1, total_nil]
          by_cases e2 : z = x
          · subst e2
            rw [link_mul, total_ne _ e1]
          · rw [link_mul_ne _ _ e2, total_nil]
  pos s c := by
    classical
    simp only [total_pair H, Finset.mul_sum]
    have swap : ∑ a ∈ s, ∑ b ∈ s, ∑ x, ∑ y, star (c a) * c b * pair W x y a b
        = ∑ x, ∑ y, ∑ a ∈ s, ∑ b ∈ s, star (c a) * c b * pair W x y a b := by
      simp only [Finset.sum_comm (s := s) (t := (Finset.univ : Finset V))]
    rw [swap]
    refine Finset.sum_nonneg fun x _ => Finset.sum_nonneg fun y _ => ?_
    by_cases hne : Nonempty (L.Hom x y)
    · obtain ⟨d⟩ := hne
      let g : L.Step → L.Hom x y := fun a => (part x y a).getD d
      let c' : L.Step → ℂ := fun a => if (part x y a).isSome then c a else 0
      have h := H.pos s.card (fun i => g (s.equivFin.symm i)) (fun i => c' (s.equivFin.symm i))
      convert h using 1
      rw [← Finset.sum_coe_sort s, ← s.equivFin.symm.sum_comp]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_coe_sort s, ← s.equivFin.symm.sum_comp]
      refine Finset.sum_congr rfl fun j _ => ?_
      generalize ((s.equivFin.symm i : s) : L.Step) = a
      generalize ((s.equivFin.symm j : s) : L.Step) = b
      simp only [pair, g, c']
      cases part x y a <;> cases part x y b <;> simp
    · have : ∀ a : L.Step, part x y a = none := fun a => by
        cases h : part x y a with
        | none => rfl
        | some g => exact absurd ⟨g⟩ hne
      exact (Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ => by
        rw [pair_left (this a), mul_zero]).ge

theorem total_whole (a : L.Step) : ∑ x, total n W (a * .link (L.id x)) = total n W a := by
  cases a with
  | nil => simp [nil_mul, total_nil]
  | stay => simp only [stay_mul, total_loop, H.one, total_stay]
  | @link x y g =>
    classical
    rw [Finset.sum_eq_single x (fun x' _ h => by rw [link_mul_ne _ _ h, total_nil]) (by simp),
      link_mul, L.comp_id]

omit H [Fintype V] in
theorem joined_absorb {M : Type*} [Mul M] (W : M → ℂ) (z : M) (hl : ∀ x, z * x = z)
    (hr : ∀ x, x * z = z) (hW : W z = 0) :
    ∀ (k : ℕ) (a : Fin k → M) (i : Fin k), a i = z → joined W k a = 0 := by
  intro k
  induction k with
  | zero => intro a i; exact i.elim0
  | succ k ih =>
    intro a i hi
    rw [joined]
    refine i.cases (fun hi => ?_) (fun i hi => ?_) hi
    · rw [hi, hW, zero_mul, Finset.sum_eq_zero fun j _ => ih _ j (by rw [Function.update_self, hr]),
        sub_zero]
    · rw [ih (Fin.tail a) i hi, mul_zero, Finset.sum_eq_zero fun j _ => ih _ i ?_, sub_zero]
      by_cases h : i = j
      · subst h
        rw [Function.update_self]
        change a i.succ * _ = z
        rw [hi, hl]
      · rw [Function.update_of_ne h]; exact hi

theorem total_bounded (x : V) (v : Fin (n x + 1) → L.Step) :
    joined (total n W) (n x + 1) (fun i => .link (L.id x) * v i * .link (L.id x)) = 0 := by
  by_cases h : ∃ i, (.link (L.id x) * v i * .link (L.id x) : L.Step) = .nil
  · obtain ⟨i, hi⟩ := h
    exact joined_absorb _ .nil nil_mul mul_nil total_nil _ _ i hi
  · push Not at h
    have : ∀ i, ∃ g : L.Hom x x, (.link (L.id x) * v i * .link (L.id x) : L.Step) = .link g := by
      intro i
      have hi := h i
      generalize v i = a at hi ⊢
      cases a with
      | nil => exact absurd (by rw [mul_nil, nil_mul]) hi
      | stay => exact ⟨L.id x, by rw [mul_stay, link_mul, L.comp_id]⟩
      | @link y z g =>
        by_cases e1 : z = x
        · subst e1
          rw [link_mul, L.id_comp] at hi ⊢
          by_cases e2 : z = y
          · subst e2; exact ⟨g, by rw [link_mul, L.comp_id]⟩
          · exact absurd (link_mul_ne _ _ e2) hi
        · exact absurd (by rw [link_mul_ne _ _ e1, nil_mul]) hi
    choose g hg using this
    simp only [hg]
    rw [joined_comp (fun g : L.Hom x x => (.link g : L.Step)) (fun g h => (link_mul g h).symm)]
    simp only [total_loop]
    exact H.bounded x g

omit H [Fintype V] in
/-- The record of one observer within the web. -/
noncomputable def spot (L : Links.{u, v} V) (x : V) : ℂ[L.Step] := single (.link (L.id x)) 1

omit H [Fintype V] in
theorem spot_rec (x : V) : Rec (spot L x) :=
  ⟨by rw [spot, star_single, star_one, star_link, L.echo_id],
   by rw [spot, single_mul_single, link_mul, L.comp_id, one_mul]⟩

theorem spot_bounded (x : V) (y : Fin (n x + 1) → ℂ[L.Step]) :
    joined (ext (total n W)) (n x + 1) (fun i => spot L x * y i * spot L x) = 0 := by
  refine corner_ext _ _ _ (fun v => ?_) y
  simp only [spot, single_mul_single, one_mul]
  rw [joined_comp (fun g : L.Step => (single g 1 : ℂ[L.Step]))
    (fun g h => by rw [single_mul_single, one_mul])]
  simp only [ext_one]
  exact total_bounded H x v

theorem spot_fits (x : V) : Fits (total_base H).value ((spot L x : ℂ[L.Step]) : (total_base H).Fact) := by
  refine ⟨n x, fun a => ?_⟩
  choose y hy using fun i => Quotient.exists_rep (s := (total_base H).same.toSetoid) (a i)
  have e : (fun i => ((spot L x : ℂ[L.Step]) : (total_base H).Fact) * a i * (spot L x : ℂ[L.Step]))
      = fun i => ((spot L x * y i * spot L x : ℂ[L.Step]) : (total_base H).Fact) := by
    funext i
    rw [RingCon.coe_mul, RingCon.coe_mul]
    exact congrArg (fun b => _ * b * _) (hy i).symm
  rw [e, (total_base H).joined_value]
  exact spot_bounded H x y

theorem spot_apart {x y : V} (h : x ≠ y) : (total_base H).same (spot L x * spot L y) 0 := fun c => by
  have : spot L x * spot L y = single .nil 1 := by
    rw [spot, spot, single_mul_single, link_mul_ne _ _ h.symm, one_mul]
  rw [this, mul_zero, map_zero]
  induction c using MonoidAlgebra.induction_linear with
  | zero => simp
  | add a b ha hb => rw [add_mul, map_add, ha, hb, add_zero]
  | single g z => rw [single_mul_single, ext_single, mul_nil, total_nil, mul_zero]

theorem spot_sum : (total_base H).same (∑ x, spot L x) 1 := fun c => by
  rw [mul_one, Finset.mul_sum, map_sum]
  induction c using MonoidAlgebra.induction_linear with
  | zero => simp
  | add a b ha hb => simp only [add_mul, map_add, Finset.sum_add_distrib, ha, hb]
  | single g z =>
    simp only [spot, single_mul_single, ext_single, mul_one, ← Finset.mul_sum, total_whole H]

/-- The whole web obeys one account, with the capacities added up. -/
theorem total_account : Account (total_base H).value (∑ x, n x) where
  cyc := by rintro ⟨a⟩ ⟨b⟩; exact (total_base H).ext_cyc a b
  herm := by rintro ⟨a⟩; exact (total_base H).ext_herm a
  pos := by
    rintro ⟨a⟩ h
    by_contra hc
    refine h (Quotient.sound (s := (total_base H).same.toSetoid) (b := (0 : ℂ[L.Step])) fun c => ?_)
    rw [(total_base H).null (not_lt.mp hc) c, mul_zero, map_zero]
  whole := by
    refine ⟨Fintype.card V, fun i => ((spot L ((Fintype.equivFin V).symm i) : ℂ[L.Step]) :
      (total_base H).Fact), fun i => ⟨⟨?_, ?_⟩, spot_fits H _⟩, fun i j hij => ?_, ?_⟩
    · exact congrArg (Quot.mk _) (spot_rec _).star
    · exact congrArg (Quot.mk _) (spot_rec _).idem
    · exact Quotient.sound (s := (total_base H).same.toSetoid)
        (spot_apart H fun h => hij ((Fintype.equivFin V).symm.injective h))
    · rw [(Fintype.equivFin V).symm.sum_comp fun x =>
        ((spot L x : ℂ[L.Step]) : (total_base H).Fact)]
      exact (map_sum (total_base H).same.mk' (spot L) Finset.univ).symm.trans
        (Quotient.sound (s := (total_base H).same.toSetoid) (spot_sum H))
  one := by
    change ext (total n W) 1 = _
    rw [one_def, ext_one, one_eq, total_stay]
    push_cast; rfl

/-! ## The finite web -/

omit H [Fintype V] in
theorem frame_full {N k : ℕ} (P : Matrix (Fin N) (Fin N) ℂ) (h1 : P.conjTranspose = P)
    (h2 : P * P = P) (hk : P.trace = k) :
    ∃ u : Matrix (Fin N) (Fin k) ℂ, u.conjTranspose * u = 1 ∧ u * u.conjTranspose = P := by
  obtain ⟨u, hu, hPu⟩ := frame P h1 h2 k hk
  refine ⟨u, hu, ?_⟩
  have huP : u.conjTranspose * P = u.conjTranspose := by
    have := congrArg Matrix.conjTranspose hPu
    rwa [Matrix.conjTranspose_mul, h1] at this
  have e : (P - u * u.conjTranspose).conjTranspose * (P - u * u.conjTranspose)
      = P - u * u.conjTranspose := by
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, h1,
      Matrix.mul_sub, Matrix.sub_mul, Matrix.sub_mul, h2, ← Matrix.mul_assoc P, hPu,
      Matrix.mul_assoc u _ P, huP, Matrix.mul_assoc u _ (u * _), ← Matrix.mul_assoc _ u, hu,
      Matrix.one_mul, sub_self, sub_zero]
  have t0 : (P - u * u.conjTranspose).trace = 0 := by
    rw [Matrix.trace_sub, Matrix.trace_mul_comm, hu, hk, Matrix.trace_one, Fintype.card_fin, sub_self]
  rw [← e, Matrix.trace_conjTranspose_mul_self_eq_zero_iff] at t0
  exact (sub_eq_zero.mp t0).symm

/-- **The finite web.** Values that obey the rules come from a web of quantum records. -/
theorem WebRules.quantum_finite : ∃ Q : RecordWeb L n, ∀ x g, (Q.act g).trace = W x g := by
  obtain ⟨Q, hQ⟩ := quantum_of_account (total_base H) (total_account H)
  have frames : ∀ x, ∃ u : Matrix (Fin (∑ x, n x)) (Fin (n x)) ℂ, u.conjTranspose * u = 1 ∧
      u * u.conjTranspose = Q.act (.link (L.id x)) := fun x =>
    frame_full _ (by rw [← Q.echo, star_link, L.echo_id]) (by rw [← map_mul, link_mul, L.comp_id])
      (by rw [hQ, total_loop, H.one])
  choose u hu1 hu2 using frames
  refine ⟨⟨fun {x y} g => (u y).conjTranspose * Q.act (.link g) * u x, fun x => ?_,
    fun {x y z} g h => ?_, fun {x y} g => ?_⟩, fun x g => ?_⟩
  · rw [← hu2, Matrix.mul_assoc, Matrix.mul_assoc, hu1, Matrix.mul_one, hu1]
  · have : Q.act (.link (L.comp g h)) = Q.act (.link g) * (u y * (u y).conjTranspose) * Q.act (.link h) := by
      rw [hu2, ← map_mul, ← map_mul, link_mul, link_mul, L.comp_id]
    rw [this]
    simp only [Matrix.mul_assoc]
  · rw [← star_link, Q.echo, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc]
  · change ((u x).conjTranspose * Q.act (.link g) * u x).trace = _
    rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, hu2, ← map_mul, link_mul, L.id_comp, hQ, total_loop]

omit H in
/-- The separate records of all observers, laid side by side. -/
theorem side_by_side (n : V → ℕ) : ∃ J : ∀ x, Matrix (Fin (∑ x, n x)) (Fin (n x)) ℂ,
    (∀ x, (J x).conjTranspose * J x = 1) ∧ (∀ x y, x ≠ y → (J x).conjTranspose * J y = 0) ∧
    ∑ x, J x * (J x).conjTranspose = 1 := by
  classical
  let φ : (Σ x, Fin (n x)) ≃ Fin (∑ x, n x) := Fintype.equivFinOfCardEq (by simp)
  have e : ∀ x y, (Matrix.of fun p i => if φ.symm p = ⟨x, i⟩ then (1 : ℂ) else 0 :
        Matrix (Fin (∑ x, n x)) (Fin (n x)) ℂ).conjTranspose
      * (Matrix.of fun p i => if φ.symm p = ⟨y, i⟩ then (1 : ℂ) else 0 :
        Matrix (Fin (∑ x, n x)) (Fin (n y)) ℂ)
      = Matrix.of fun i j => if (⟨x, i⟩ : Σ x, Fin (n x)) = ⟨y, j⟩ then 1 else 0 := by
    intro x y
    ext i j
    rw [Matrix.mul_apply, ← φ.sum_comp]
    simp only [Matrix.conjTranspose_apply, Matrix.of_apply, Equiv.symm_apply_apply]
    rw [Finset.sum_eq_single (⟨x, i⟩ : Σ x, Fin (n x)) (fun p _ hp => by simp [hp]) (by simp)]
    simp
  refine ⟨fun x => Matrix.of fun p i => if φ.symm p = ⟨x, i⟩ then 1 else 0, fun x => ?_,
    fun x y h => ?_, ?_⟩
  · rw [e]; ext i j; simp [Matrix.one_apply]
  · rw [e]; ext i j; simp [h]
  · ext p q
    rw [Matrix.sum_apply]
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.of_apply]
    rw [← Fintype.sum_sigma' fun (x : V) (i : Fin (n x)) =>
      (if φ.symm p = ⟨x, i⟩ then (1 : ℂ) else 0) * star (if φ.symm q = ⟨x, i⟩ then (1 : ℂ) else 0)]
    rw [Finset.sum_eq_single (φ.symm p) (fun r _ hr => by simp [Ne.symm hr]) (by simp),
      Matrix.one_apply]
    by_cases h : p = q
    · simp [h]
    · simp [h, Ne.symm h]

omit H in
/-- A whole web seen as the records of a single onlooker. Used only inside proofs. -/
theorem RecordWeb.whole (Q : RecordWeb L n) (J : ∀ x, Matrix (Fin (∑ x, n x)) (Fin (n x)) ℂ)
    (h1 : ∀ x, (J x).conjTranspose * J x = 1) (h0 : ∀ x y, x ≠ y → (J x).conjTranspose * J y = 0) :
    ∃ T : QuantumWeb L.Step (∑ x, n x),
      (∀ {x y} (g : L.Hom x y), T.act (.link g) = J y * Q.act g * (J x).conjTranspose) ∧
      ∀ a, (T.act a).trace = total n (fun _ g => (Q.act g).trace) a := by
  let f : L.Step → Matrix (Fin (∑ x, n x)) (Fin (∑ x, n x)) ℂ
    | .nil => 0
    | .stay => 1
    | .link (x := x) (y := y) g => J y * Q.act g * (J x).conjTranspose
  refine ⟨⟨{ toFun := f, map_one' := rfl, map_mul' := fun a b => ?_ }, fun a => ?_⟩, fun g => rfl,
    fun a => ?_⟩
  · cases a with
    | nil => exact (Matrix.zero_mul _).symm
    | stay => exact (Matrix.one_mul _).symm
    | @link y z g =>
      cases b with
      | nil => exact (Matrix.mul_zero _).symm
      | stay => exact (Matrix.mul_one _).symm
      | @link x y' h =>
        by_cases e : y' = y
        · subst e
          rw [link_mul]
          change J z * Q.act (L.comp g h) * (J x).conjTranspose
            = J z * Q.act g * (J y').conjTranspose * (J y' * Q.act h * (J x).conjTranspose)
          have : (J y').conjTranspose * (J y' * Q.act h * (J x).conjTranspose)
              = Q.act h * (J x).conjTranspose := by
            rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, h1, Matrix.one_mul]
          rw [Matrix.mul_assoc _ (J y').conjTranspose, this, Q.act_comp]
          simp only [Matrix.mul_assoc]
        · rw [link_mul_ne _ _ e]
          change 0 = J z * Q.act g * (J y).conjTranspose * (J y' * Q.act h * (J x).conjTranspose)
          have : (J y).conjTranspose * (J y' * Q.act h * (J x).conjTranspose) = 0 := by
            rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, h0 _ _ (Ne.symm e), Matrix.zero_mul,
              Matrix.zero_mul]
          rw [Matrix.mul_assoc _ (J y).conjTranspose, this, Matrix.mul_zero]
  · cases a with
    | nil => exact Matrix.conjTranspose_zero.symm
    | stay => exact Matrix.conjTranspose_one.symm
    | @link x y g =>
      change J x * Q.act (L.echo g) * (J y).conjTranspose
        = (J y * Q.act g * (J x).conjTranspose).conjTranspose
      rw [Q.act_echo, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
        Matrix.conjTranspose_conjTranspose, Matrix.mul_assoc]
  · cases a with
    | nil => exact Matrix.trace_zero _ _
    | stay =>
      change (1 : Matrix _ _ ℂ).trace = _
      rw [Matrix.trace_one, Fintype.card_fin, total_stay]; push_cast; rfl
    | @link x y g =>
      change (J y * Q.act g * (J x).conjTranspose).trace = _
      rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc]
      by_cases e : y = x
      · subst e
        rw [h1, Matrix.one_mul, total_loop]
      · rw [h0 _ _ (Ne.symm e), Matrix.zero_mul, Matrix.trace_zero, total_ne _ e]

omit H in
/-- **Uniqueness, finite web.** Two webs of records with the same round-trip values differ only by a
change of private frame for each observer. -/
theorem RecordWeb.unique_finite (P Q : RecordWeb L n)
    (h : ∀ x (g : L.Hom x x), (P.act g).trace = (Q.act g).trace) :
    ∃ U : ∀ x, Matrix (Fin (n x)) (Fin (n x)) ℂ, (∀ x, (U x).conjTranspose * U x = 1) ∧
      ∀ {x y} (g : L.Hom x y), Q.act g = (U y).conjTranspose * P.act g * U x := by
  obtain ⟨J, h1, h0, -⟩ := side_by_side n
  obtain ⟨P', hP, hPt⟩ := P.whole J h1 h0
  obtain ⟨Q', hQ, hQt⟩ := Q.whole J h1 h0
  have hW : (fun x (g : L.Hom x x) => (Q.act g).trace) = fun x g => (P.act g).trace := by
    funext x g; exact (h x g).symm
  rw [hW] at hQt
  obtain ⟨U, hU, -, hPQ⟩ := P'.unique_of_account Q' (total_base P.rules) (total_account P.rules) hPt hQt
  have key : ∀ {x y} (g : L.Hom x y),
      Q.act g = ((J y).conjTranspose * U * J y).conjTranspose * P.act g * ((J x).conjTranspose * U * J x) := by
    intro x y g
    have e1 : Q.act g = (J y).conjTranspose * Q'.act (.link g) * J x := by
      rw [hQ]
      calc Q.act g = ((J y).conjTranspose * J y) * Q.act g * ((J x).conjTranspose * J x) := by
            rw [h1, h1, Matrix.one_mul, Matrix.mul_one]
        _ = _ := by simp only [Matrix.mul_assoc]
    rw [e1, hPQ, hP, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_conjTranspose]
    simp only [Matrix.mul_assoc]
  refine ⟨fun x => (J x).conjTranspose * U * J x, fun x => ?_, key⟩
  have := key (L.id x)
  rw [Q.act_id, P.act_id, Matrix.mul_one] at this
  exact this.symm

end Finite

/-! ## Webs with any number of observers -/

/-- If every finite part of a problem about bounded matrices can be solved, so can the whole. -/
theorem compact_glue {I V : Type*} {r s : I → ℕ} (B : I → ℝ)
    (C : Finset V → Set (∀ i, Matrix (Fin (r i)) (Fin (s i)) ℂ)) (anti : ∀ F G, F ⊆ G → C G ⊆ C F)
    (closed : ∀ F, IsClosed (C F)) (ne : ∀ F, ∃ a ∈ C F, ∀ i p q, ‖a i p q‖ ≤ B i) :
    ∃ a, ∀ F, a ∈ C F := by
  classical
  let K : Set (∀ i, Matrix (Fin (r i)) (Fin (s i)) ℂ) :=
    Set.univ.pi fun i => Set.univ.pi fun _ => Set.univ.pi fun _ => Metric.closedBall (0 : ℂ) (B i)
  have hK : IsCompact K := isCompact_univ_pi fun i => isCompact_univ_pi fun _ =>
    isCompact_univ_pi fun _ => isCompact_closedBall _ _
  have hKc : IsClosed K := isClosed_set_pi fun i _ => isClosed_set_pi fun _ _ =>
    isClosed_set_pi fun _ _ => Metric.isClosed_closedBall
  have hne : ∀ F, (K ∩ C F).Nonempty := fun F => by
    obtain ⟨a, ha, hB⟩ := ne F
    refine ⟨a, fun i _ p _ q _ => ?_, ha⟩
    rw [mem_closedBall_zero_iff]; exact hB i p q
  obtain ⟨a, ha⟩ := IsCompact.nonempty_iInter_of_directed_nonempty_isCompact_isClosed
    (fun F => K ∩ C F)
    (fun F G => ⟨F ∪ G, Set.inter_subset_inter_right _ (anti _ _ Finset.subset_union_left),
      Set.inter_subset_inter_right _ (anti _ _ Finset.subset_union_right)⟩)
    hne (fun F => hK.inter_right (closed F)) (fun F => hKc.inter (closed F))
  exact ⟨a, fun F => (Set.mem_iInter.mp ha F).2⟩

/-- No entry of a matrix exceeds what its echo reports. -/
theorem entry_bound {r s : ℕ} (A : Matrix (Fin r) (Fin s) ℂ) (p : Fin r) (q : Fin s) :
    ‖A p q‖ ≤ Real.sqrt (A.conjTranspose * A).trace.re := by
  apply Real.le_sqrt_of_sq_le
  have : (A.conjTranspose * A).trace.re = ∑ j, ∑ i, ‖A i j‖ ^ 2 := by
    rw [Matrix.trace, Complex.re_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Matrix.diag_apply, Matrix.mul_apply, Complex.re_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Matrix.conjTranspose_apply, Complex.star_def, mul_comm, Complex.mul_conj, Complex.ofReal_re,
      Complex.normSq_eq_norm_sq]
  rw [this]
  exact (Finset.single_le_sum (f := fun i => ‖A i q‖ ^ 2) (fun i _ => sq_nonneg _)
    (Finset.mem_univ p)).trans (Finset.single_le_sum (f := fun j => ∑ i, ‖A i j‖ ^ 2)
      (fun j _ => Finset.sum_nonneg fun i _ => sq_nonneg _) (Finset.mem_univ q))

theorem RecordWeb.echo_value (Q : RecordWeb L n) (hQ : ∀ x (g : L.Hom x x), (Q.act g).trace = W x g)
    {x y : V} (g : L.Hom x y) :
    ((Q.act g).conjTranspose * Q.act g).trace = W x (L.comp (L.echo g) g) := by
  rw [← Q.act_echo, ← Q.act_comp, hQ]

/-- The part of a web that joins the observers in `F`. -/
def Links.sub (L : Links.{u, v} V) (F : Finset V) : Links.{u, v} F where
  Hom x y := L.Hom x y
  id x := L.id x
  comp g h := L.comp g h
  echo g := L.echo g
  id_comp := L.id_comp
  comp_id := L.comp_id
  assoc := L.assoc
  echo_echo := L.echo_echo
  echo_comp := L.echo_comp

theorem WebRules.sub (H : WebRules L n W) (F : Finset V) :
    WebRules (L.sub F) (fun x => n x) (fun x g => W x g) where
  cyc g h := H.cyc (L := L) g h
  pos k g c := H.pos (L := L) k g c
  bounded x a := H.bounded x a
  one x := H.one x

def RecordWeb.sub (Q : RecordWeb L n) (F : Finset V) : RecordWeb (L.sub F) (fun x => n x) where
  act g := Q.act (L := L) g
  act_id x := Q.act_id x
  act_comp g h := Q.act_comp (L := L) g h
  act_echo g := Q.act_echo (L := L) g

/-- **Theorem 1 for a web of any number of observers, forward half.** -/
theorem WebRules.quantum (H : WebRules L n W) : ∃ Q : RecordWeb L n, ∀ x g, (Q.act g).trace = W x g := by
  classical
  let I := Σ x y : V, L.Hom x y
  let r : I → ℕ := fun i => n i.2.1
  let s : I → ℕ := fun i => n i.1
  let at' : (∀ i : I, Matrix (Fin (r i)) (Fin (s i)) ℂ) → ∀ {x y}, L.Hom x y →
    Matrix (Fin (n y)) (Fin (n x)) ℂ := fun a {x y} g => a ⟨x, y, g⟩
  let C : Finset V → Set (∀ i : I, Matrix (Fin (r i)) (Fin (s i)) ℂ) := fun F =>
    {a | (∀ x ∈ F, at' a (L.id x) = 1) ∧
      (∀ x ∈ F, ∀ y ∈ F, ∀ z ∈ F, ∀ (g : L.Hom y z) (h : L.Hom x y),
        at' a (L.comp g h) = at' a g * at' a h) ∧
      (∀ x ∈ F, ∀ y ∈ F, ∀ g : L.Hom x y, at' a (L.echo g) = (at' a g).conjTranspose) ∧
      (∀ x ∈ F, ∀ g : L.Hom x x, (at' a g).trace = W x g)}
  have cont : ∀ {x y} (g : L.Hom x y), Continuous fun a => at' a g := fun {x y} g =>
    continuous_apply (⟨x, y, g⟩ : I)
  have anti : ∀ F G, F ⊆ G → C G ⊆ C F := by
    rintro F G h a ⟨h1, h2, h3, h4⟩
    exact ⟨fun x hx => h1 x (h hx), fun x hx y hy z hz => h2 x (h hx) y (h hy) z (h hz),
      fun x hx y hy => h3 x (h hx) y (h hy), fun x hx => h4 x (h hx)⟩
  have closed : ∀ F, IsClosed (C F) := by
    intro F
    simp only [C, Set.setOf_and, Set.setOf_forall]
    refine IsClosed.inter ?_ (IsClosed.inter ?_ (IsClosed.inter ?_ ?_))
    · exact isClosed_iInter fun x => isClosed_iInter fun _ => isClosed_eq (cont _) continuous_const
    · exact isClosed_iInter fun x => isClosed_iInter fun _ => isClosed_iInter fun y =>
        isClosed_iInter fun _ => isClosed_iInter fun z => isClosed_iInter fun _ =>
        isClosed_iInter fun g => isClosed_iInter fun h =>
        isClosed_eq (cont _) ((cont g).matrix_mul (cont h))
    · exact isClosed_iInter fun x => isClosed_iInter fun _ => isClosed_iInter fun y =>
        isClosed_iInter fun _ => isClosed_iInter fun g =>
        isClosed_eq (cont _) (cont g).matrix_conjTranspose
    · exact isClosed_iInter fun x => isClosed_iInter fun _ => isClosed_iInter fun g =>
        isClosed_eq (cont g).matrix_trace continuous_const
  have ne : ∀ F, ∃ a ∈ C F, ∀ i p q, ‖a i p q‖ ≤ Real.sqrt (W i.1 (L.comp (L.echo i.2.2) i.2.2)).re := by
    intro F
    obtain ⟨Q, hQ⟩ := (H.sub F).quantum_finite
    let a : ∀ i : I, Matrix (Fin (r i)) (Fin (s i)) ℂ := fun i =>
      if h : i.1 ∈ F ∧ i.2.1 ∈ F then Q.act (x := ⟨i.1, h.1⟩) (y := ⟨i.2.1, h.2⟩) i.2.2 else 0
    have ha : ∀ {x y} (hx : x ∈ F) (hy : y ∈ F) (g : L.Hom x y),
        at' a g = Q.act (x := ⟨x, hx⟩) (y := ⟨y, hy⟩) g := fun hx hy g => dif_pos ⟨hx, hy⟩
    refine ⟨a, ⟨fun x hx => ?_, fun x hx y hy z hz g h => ?_, fun x hx y hy g => ?_,
      fun x hx g => ?_⟩, ?_⟩
    · rw [ha hx hx]; exact Q.act_id ⟨x, hx⟩
    · rw [ha hx hz, ha hy hz, ha hx hy]
      exact Q.act_comp (x := ⟨x, hx⟩) (y := ⟨y, hy⟩) (z := ⟨z, hz⟩) g h
    · rw [ha hy hx, ha hx hy]; exact Q.act_echo (x := ⟨x, hx⟩) (y := ⟨y, hy⟩) g
    · rw [ha hx hx]; exact hQ ⟨x, hx⟩ g
    · rintro ⟨x, y, g⟩ p q
      by_cases h : x ∈ F ∧ y ∈ F
      · have e : a ⟨x, y, g⟩ = Q.act (x := ⟨x, h.1⟩) (y := ⟨y, h.2⟩) g := dif_pos h
        rw [e]
        refine (entry_bound _ p q).trans (le_of_eq ?_)
        exact congrArg (fun z : ℂ => Real.sqrt z.re) (Q.echo_value hQ (x := ⟨x, h.1⟩) (y := ⟨y, h.2⟩) g)
      · have e : a ⟨x, y, g⟩ = 0 := dif_neg h
        rw [e, Matrix.zero_apply, norm_zero]
        exact Real.sqrt_nonneg _
  obtain ⟨a, ha⟩ := compact_glue _ C anti closed ne
  refine ⟨⟨fun g => at' a g, fun x => (ha {x}).1 x (by simp), fun {x y z} g h =>
    (ha {x, y, z}).2.1 x (by simp) y (by simp) z (by simp) g h, fun {x y} g =>
    (ha {x, y}).2.2.1 x (by simp) y (by simp) g⟩, fun x g => (ha {x}).2.2.2 x (by simp) g⟩

/-- **Theorem 1 for a web of any number of observers.** The values of the round trips obey rules 1
to 3 exactly when they are the traces of a web of quantum records, with capacity `n x` at the
observer `x`. -/
theorem web_rules_iff_quantum (L : Links.{u, v} V) (n : V → ℕ) (W : ∀ x, L.Hom x x → ℂ) :
    WebRules L n W ↔ ∃ Q : RecordWeb L n, ∀ x g, (Q.act g).trace = W x g := by
  refine ⟨fun H => H.quantum, ?_⟩
  rintro ⟨Q, hQ⟩
  have : W = fun x g => (Q.act g).trace := funext fun x => funext fun g => (hQ x g).symm
  rw [this]
  exact Q.rules

/-- **Uniqueness for a web of any number of observers.** Two webs of records with the same
round-trip values differ only by a change of private frame for each observer. -/
theorem RecordWeb.unique (P Q : RecordWeb L n)
    (h : ∀ x (g : L.Hom x x), (P.act g).trace = (Q.act g).trace) :
    ∃ U : ∀ x, Matrix (Fin (n x)) (Fin (n x)) ℂ,
      (∀ x, (U x).conjTranspose * U x = 1 ∧ U x * (U x).conjTranspose = 1) ∧
      ∀ {x y} (g : L.Hom x y), Q.act g = (U y).conjTranspose * P.act g * U x := by
  classical
  let C : Finset V → Set (∀ x, Matrix (Fin (n x)) (Fin (n x)) ℂ) := fun F =>
    {U | (∀ x ∈ F, (U x).conjTranspose * U x = 1) ∧
      ∀ x ∈ F, ∀ y ∈ F, ∀ g : L.Hom x y, Q.act g = (U y).conjTranspose * P.act g * U x}
  have anti : ∀ F G, F ⊆ G → C G ⊆ C F := by
    rintro F G h U ⟨h1, h2⟩
    exact ⟨fun x hx => h1 x (h hx), fun x hx y hy => h2 x (h hx) y (h hy)⟩
  have closed : ∀ F, IsClosed (C F) := by
    intro F
    simp only [C, Set.setOf_and, Set.setOf_forall]
    refine IsClosed.inter ?_ ?_
    · exact isClosed_iInter fun x => isClosed_iInter fun _ => isClosed_eq
        ((continuous_apply x).matrix_conjTranspose.matrix_mul (continuous_apply x)) continuous_const
    · exact isClosed_iInter fun x => isClosed_iInter fun _ => isClosed_iInter fun y =>
        isClosed_iInter fun _ => isClosed_iInter fun g => isClosed_eq continuous_const
          (((continuous_apply y).matrix_conjTranspose.matrix_mul continuous_const).matrix_mul
            (continuous_apply x))
  have ne : ∀ F, ∃ a ∈ C F, ∀ i p q, ‖a i p q‖ ≤ Real.sqrt (n i) := by
    intro F
    obtain ⟨U, hU1, hU2⟩ := (P.sub F).unique_finite (Q.sub F) fun x g => h x g
    let U' : ∀ x, Matrix (Fin (n x)) (Fin (n x)) ℂ := fun x => if hx : x ∈ F then U ⟨x, hx⟩ else 0
    have e : ∀ {x} (hx : x ∈ F), U' x = U ⟨x, hx⟩ := fun hx => dif_pos hx
    refine ⟨U', ⟨fun x hx => ?_, fun x hx y hy g => ?_⟩, fun x p q => ?_⟩
    · rw [e hx]; exact hU1 ⟨x, hx⟩
    · rw [e hx, e hy]; exact hU2 (x := ⟨x, hx⟩) (y := ⟨y, hy⟩) g
    · by_cases hx : x ∈ F
      · rw [e hx]
        refine (entry_bound _ p q).trans (le_of_eq ?_)
        rw [hU1, Matrix.trace_one, Fintype.card_fin, Complex.natCast_re]
      · have : U' x = 0 := dif_neg hx
        rw [this, Matrix.zero_apply, norm_zero]
        exact Real.sqrt_nonneg _
  obtain ⟨U, hU⟩ := compact_glue _ C anti closed ne
  refine ⟨U, fun x => ?_, fun {x y} g => (hU {x, y}).2 x (by simp) y (by simp) g⟩
  have := (hU {x}).1 x (by simp)
  exact ⟨this, mul_eq_one_comm.mp this⟩

end InsideKernel.Reconstruction
