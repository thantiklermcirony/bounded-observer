import Mathlib.Data.Fintype.BigOperators
import Mathlib.Logic.Equiv.Fintype
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Prod
import Mathlib.Logic.Function.Iterate

/-!
R332. A finite deterministic update, observed without disturbance at a chosen
duration through T. A single permutation with a fixed readout attains the
minimum number of classical states. No freshness or locality condition is
imposed on the permutation. Only one launch is required per initial label.
-/

namespace Build332
open scoped Classical
noncomputable section

variable {X : Type*} (f : X → X) (T : ℕ)

abbrev Leaf := { y : X // y ∉ Set.range f }
abbrev Room := X ⊕ (Fin T × Leaf f)

/-- A permutation that chooses one predecessor of every label that has one.
The remaining inputs take the unused outputs. -/
theorem choosePredecessors [Fintype X] :
    ∃ q : Equiv.Perm X, ∀ y, y ∈ Set.range f → f (q y) = y := by
  let g : Set.range f → X := fun y => Classical.choose y.property
  have hg : ∀ y : Set.range f, f (g y) = y.val :=
    fun y => Classical.choose_spec y.property
  have hi : Function.Injective g := by
    intro a b h
    apply Subtype.ext
    rw [← hg a, ← hg b, h]
  obtain ⟨q, hq⟩ := Equiv.Perm.exists_extending_pair Subtype.val g Subtype.val_injective hi
  refine ⟨q, fun y hy => ?_⟩
  exact (congrArg f (hq ⟨y, hy⟩)).trans (hg ⟨y, hy⟩)

/-- Insert T extra slots just before each leaf. -/
def insert : Room f T → Room f T
  | .inl y =>
      if h : y ∈ Set.range f then .inl y
      else if ht : 0 < T then .inr (⟨0,ht⟩,⟨y,h⟩)
      else .inl y
  | .inr (i,y) =>
      if h : i.val + 1 < T then .inr (⟨i.val + 1,h⟩, y) else .inl y.val

def previous : Room f T → Room f T
  | .inl y =>
      if h : y ∈ Set.range f then .inl y
      else if ht : 0 < T then .inr (⟨T-1, by omega⟩,⟨y,h⟩)
      else .inl y
  | .inr (i,y) =>
      if h : 0 < i.val then .inr (⟨i.val-1,by omega⟩, y) else .inl y.val

theorem previous_insert : Function.LeftInverse (previous f T) (insert f T) := by
  rintro (y | ⟨i,y⟩)
  · by_cases h : y ∈ Set.range f
    · simp [insert, previous, h]
    · by_cases ht : 0 < T <;> simp [insert, previous, h, ht]
  · by_cases h : i.val + 1 < T
    · simp [insert, previous, h]
    · have ht : 0 < T := by omega
      simp [insert, previous, h, ht, y.property]
      apply Fin.ext
      simp
      omega

def rotate [Fintype X] : Equiv.Perm (Room f T) :=
  Equiv.ofBijective (insert f T) (previous_insert f T).injective.bijective_of_finite

/-- First permute the original X slots by q⁻¹, then rotate the extra slots. -/
def tick [Fintype X] (q : Equiv.Perm X) : Equiv.Perm (Room f T) :=
  (q.symm.sumCongr (Equiv.refl _)).trans (rotate f T)

def read (q : Equiv.Perm X) : Room f T → X
  | .inl x => x
  | .inr (i,y) => f^[i.val + 1] (q y.val)

def ready (t : ℕ) : Room f T → Prop
  | .inl _ => True
  | .inr (i,_) => i.val < t

theorem advance [Fintype X] (q : Equiv.Perm X)
    (hq : ∀ y, y ∈ Set.range f → f (q y) = y)
    (t : ℕ) (ht : t < T) (s : Room f T) (hs : ready f T t s) :
    ready f T (t+1) (tick f T q s) ∧
      read f T q (tick f T q s) = f (read f T q s) := by
  rcases s with x | ⟨i,y⟩
  · change ready f T (t+1) (insert f T (.inl (q.symm x))) ∧
      read f T q (insert f T (.inl (q.symm x))) = f x
    by_cases h : q.symm x ∈ Set.range f
    · have hx := hq (q.symm x) h
      simp only [Equiv.apply_symm_apply] at hx
      simp [insert, ready, read, ← hx]
    · have ht' : 0 < T := by omega
      simp [insert, ready, read, h, ht']
  · change i.val < t at hs
    have hi : i.val + 1 < T := by omega
    change ready f T (t+1) (insert f T (.inr (i,y))) ∧
      read f T q (insert f T (.inr (i,y))) = f (f^[i.val+1] (q y.val))
    simp only [insert, dite_eq_left hi, ready, read]
    exact ⟨by omega, Function.iterate_succ_apply' f _ _⟩

theorem replay [Fintype X] (q : Equiv.Perm X)
    (hq : ∀ y, y ∈ Set.range f → f (q y) = y)
    (x : X) (t : ℕ) (ht : t ≤ T) :
    ready f T t (((tick f T q) : Room f T → Room f T)^[t] (.inl x)) ∧
      read f T q (((tick f T q) : Room f T → Room f T)^[t] (.inl x)) = f^[t] x := by
  induction t with
  | zero => exact ⟨trivial,rfl⟩
  | succ t ih =>
    obtain ⟨ha,hb⟩ := ih (by omega)
    obtain ⟨hc,hd⟩ := advance f T q hq t ht _ ha
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply' f]
    exact ⟨hc, hd.trans (congrArg f hb)⟩

theorem roomSize [Fintype X] :
    Fintype.card (Room f T) = Fintype.card X + T * Fintype.card (Leaf f) := by
  rw [Fintype.card_sum, Fintype.card_prod, Fintype.card_fin]

theorem build [Fintype X] :
    Fintype.card (Room f T) = Fintype.card X + T * Fintype.card (Leaf f) ∧
    ∃ (U : Equiv.Perm (Room f T)) (r : Room f T → X),
      ∀ x : X, ∀ t ≤ T, r ((U : Room f T → Room f T)^[t] (.inl x)) = f^[t] x := by
  obtain ⟨q,hq⟩ := choosePredecessors f
  exact ⟨roomSize f T, tick f T q, read f T q, fun x t ht => (replay f T q hq x t ht).2⟩

/-! Conversely, every reversible device must contain all these histories.
A launch at a leaf cannot be reached at a tested positive time. -/

variable {Y : Type*} (U : Y → Y) (j : X → Y) (r : Y → X)

/-- Use time T for every label, plus times 0 through T-1 for every leaf.
This indexing of mandatory states is independent of the slots in the construction. -/
def witness : Room f T → Y
  | .inl x => U^[T] (j x)
  | .inr (i,y) => U^[i.val] (j y.val)

def output : Room f T → X
  | .inl x => f^[T] x
  | .inr (i,y) => f^[i.val] y.val

theorem output_witness (good : ∀ x, ∀ t ≤ T, r (U^[t] (j x)) = f^[t] x)
    (a : Room f T) : r (witness f T U j a) = output f T a := by
  rcases a with x | ⟨i,y⟩
  · exact good x T le_rfl
  · exact good y i.val i.isLt.le

theorem separate (hu : Function.Injective U)
    (good : ∀ x, ∀ t ≤ T, r (U^[t] (j x)) = f^[t] x)
    (x : X) (y : Leaf f) (s t : ℕ) (hst : s < t) (ht : t ≤ T) :
    U^[t] (j x) ≠ U^[s] (j y.val) := by
  intro he
  obtain ⟨k,hk⟩ : ∃ k, t = s + k.succ := ⟨t-s-1, by omega⟩
  rw [hk, Function.iterate_add_apply] at he
  have ha := hu.iterate s he
  have hb := good x k.succ (by omega)
  rw [ha, Function.iterate_succ_apply' f] at hb
  have hc : r (j y.val) = y.val := good y.val 0 (Nat.zero_le _)
  exact y.property ⟨_,hb.symm.trans hc⟩

theorem witness_injective (hu : Function.Injective U)
    (good : ∀ x, ∀ t ≤ T, r (U^[t] (j x)) = f^[t] x) :
    Function.Injective (witness f T U j) := by
  have hj : Function.Injective j := by
    have h : Function.LeftInverse r j := fun x => good x 0 (Nat.zero_le _)
    exact h.injective
  rintro (x | ⟨i,x⟩) (y | ⟨k,y⟩) h
  · exact congrArg Sum.inl (hj (hu.iterate T h))
  · exact (separate f T U j r hu good x y k.val T k.isLt le_rfl h).elim
  · exact (separate f T U j r hu good y x i.val T i.isLt le_rfl h.symm).elim
  · rcases lt_trichotomy i.val k.val with hk | hk | hk
    · exact (separate f T U j r hu good y x _ _ hk k.isLt.le h.symm).elim
    · have hki : i = k := Fin.ext hk
      subst k
      have hxy : x = y := Subtype.ext (hj (hu.iterate i.val h))
      rw [hxy]
    · exact (separate f T U j r hu good x y _ _ hk i.isLt.le h).elim

/-- Every exact classical realization must have at least the constructed size. -/
theorem lower [Fintype X] [Fintype Y] (hu : Function.Injective U)
    (good : ∀ x, ∀ t ≤ T, r (U^[t] (j x)) = f^[t] x) :
    Fintype.card X + T * Fintype.card (Leaf f) ≤ Fintype.card Y := by
  rw [← roomSize f T]
  exact Fintype.card_le_of_injective _ (witness_injective f T U j r hu good)

/-- This lower bound holds separately in every readout sector. -/
theorem sector [Fintype X] [Fintype Y] (hu : Function.Injective U)
    (good : ∀ x, ∀ t ≤ T, r (U^[t] (j x)) = f^[t] x) (b : X) :
    Fintype.card {a // output f T a = b} ≤ Fintype.card {y // r y = b} := by
  let e : {a // output f T a = b} → {y // r y = b} :=
    fun a => ⟨witness f T U j a.val, (output_witness f T U j r good a.val).trans a.property⟩
  apply Fintype.card_le_of_injective e
  intro a a' h
  exact Subtype.ext (witness_injective f T U j r hu good (congrArg Subtype.val h))

/-- Every capacity in the last theorem is attained at minimum total size. -/
theorem exactSector [Fintype X] [Fintype Y] (hu : Function.Injective U)
    (good : ∀ x, ∀ t ≤ T, r (U^[t] (j x)) = f^[t] x)
    (size : Fintype.card Y = Fintype.card X + T * Fintype.card (Leaf f)) (b : X) :
    Fintype.card {a // output f T a = b} = Fintype.card {y // r y = b} := by
  have hbij : Function.Bijective (witness f T U j) :=
    (Fintype.bijective_iff_injective_and_card _).mpr
      ⟨witness_injective f T U j r hu good, (roomSize f T).trans size.symm⟩
  let e : {a // output f T a = b} → {y // r y = b} :=
    fun a => ⟨witness f T U j a.val, (output_witness f T U j r good a.val).trans a.property⟩
  have he : Function.Bijective e := by
    constructor
    · intro a a' h
      exact Subtype.ext (hbij.1 (congrArg Subtype.val h))
    · intro y
      obtain ⟨a,ha⟩ := hbij.2 y.val
      have hb : output f T a = b := by
        rw [← output_witness f T U j r good a, ha, y.property]
      exact ⟨⟨a,hb⟩,Subtype.ext ha⟩
  exact Fintype.card_congr (Equiv.ofBijective e he)

/-- Required number of states carrying one visible label b. -/
def capacity [Fintype X] (b : X) : ℕ :=
  Fintype.card {x : X // f^[T] x = b} +
    ∑ i : Fin T, Fintype.card {l : Leaf f // f^[i.val] l.val = b}

theorem countSector [Fintype X] (b : X) :
    Fintype.card {a // output f T a = b} = capacity f T b := by
  let e : ({x : X // f^[T] x = b} ⊕
      (Σ i : Fin T, {l : Leaf f // f^[i.val] l.val = b})) ≃
      {a // output f T a = b} :=
    { toFun := fun a => match a with
        | .inl x => ⟨.inl x.val, x.property⟩
        | .inr ⟨i,l⟩ => ⟨.inr (i,l.val),l.property⟩
      invFun := fun a => match a with
        | ⟨.inl x,h⟩ => .inl ⟨x,h⟩
        | ⟨.inr (i,l),h⟩ => .inr ⟨i,⟨l,h⟩⟩
      left_inv := by rintro (⟨x,h⟩ | ⟨i,⟨l,h⟩⟩) <;> rfl
      right_inv := by rintro ⟨(x | ⟨i,l⟩),h⟩ <;> rfl }
  rw [← Fintype.card_congr e, Fintype.card_sum, Fintype.card_sigma]
  rfl

/-- The same fixed readout meets every sector bound at the same time. -/
theorem buildOptimal [Fintype X] :
    Fintype.card (Room f T) = Fintype.card X + T * Fintype.card (Leaf f) ∧
    ∃ (W : Equiv.Perm (Room f T)) (p : Room f T → X),
      (∀ x : X, ∀ t ≤ T, p ((W : Room f T → Room f T)^[t] (.inl x)) = f^[t] x) ∧
      (∀ b : X, Fintype.card {s // p s = b} = capacity f T b) := by
  obtain ⟨hs,W,p,hp⟩ := build f T
  refine ⟨hs,W,p,hp,fun b => ?_⟩
  exact (exactSector f T W Sum.inl p W.injective hp hs b).symm.trans (countSector f T b)

#print axioms choosePredecessors
#print axioms previous_insert
#print axioms advance
#print axioms replay
#print axioms roomSize
#print axioms build
#print axioms output_witness
#print axioms separate
#print axioms witness_injective
#print axioms lower
#print axioms sector
#print axioms exactSector
#print axioms countSector
#print axioms buildOptimal

end
end Build332
