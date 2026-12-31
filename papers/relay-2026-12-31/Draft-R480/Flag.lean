import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Basic

noncomputable section

/-! Coherent source records with independent spectral labels.
J indexes replicas, H counts, A angles, S source basis states, E readout
indices including any passive record, B launch spins, C discarded carriers. -/
namespace Flag480

variable {J H A S E B C : Type*}

abbrev Phase (A : Type*) := A × Bool

def signed (x : A → ℤ) (p : Phase A) : ℤ :=
  if p.2 then x p.1 else -x p.1

theorem unit (x : A → ℤ) (u : ∀ a, x a = 1 ∨ x a = -1) (p : Phase A) :
    signed x p = 1 ∨ signed x p = -1 := by
  have h := u p.1
  unfold signed
  split <;> omega

theorem separates (p q : Phase A)
    (same : ∀ x : A → ℤ, (∀ a, x a = 1 ∨ x a = -1) →
      signed x p = signed x q) : p = q := by
  classical
  have h := same (fun _ => 1) (by simp)
  have e : p.2 = q.2 := by
    unfold signed at h
    cases a : p.2 <;> cases b : q.2 <;> simp_all
  have z := same (fun a => if a = p.1 then 1 else -1)
    (by intro a; split <;> omega)
  apply Prod.ext _ e
  by_contra bad
  simp [signed, e, Ne.symm bad] at z
  split at z <;> omega

variable [Fintype J] [Fintype A] [DecidableEq A]

def Relation (r : J → H → ℤ) (d : J → ℤ) : Prop :=
  ∀ h, ∑ j, r j h * d j = 0

def Blind (r : J → H → ℤ) : Prop :=
  ∀ d, (∀ j, -1 ≤ d j ∧ d j ≤ 1) → Relation r d → ∀ j, d j = 0

def point (a b : A) : ℤ := if b = a then 1 else 0

def Survives (r : J → H → ℤ) (p q : J → Phase A) : Prop :=
  ∀ a, Relation r (fun j => signed (point a) (p j) - signed (point a) (q j))

theorem signed_expand (x : A → ℤ) (s : Phase A) :
    signed x s = ∑ a, x a * signed (point a) s := by
  rcases s with ⟨a,b⟩
  cases b <;> simp [point, signed, mul_ite]

variable {r : J → H → ℤ} {p q : J → Phase A}

theorem project (ok : Survives r p q) (x : A → ℤ) :
    Relation r (fun j => signed x (p j) - signed x (q j)) := by
  intro h
  have eq : ∀ j, signed x (p j) - signed x (q j) =
      ∑ a, x a * (signed (point a) (p j) - signed (point a) (q j)) := by
    intro j
    simp_rw [mul_sub, Finset.sum_sub_distrib]
    rw [← signed_expand, ← signed_expand]
  simp_rw [eq, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro a _
  simp_rw [mul_left_comm (r _ h) (x a)]
  rw [← Finset.mul_sum, ok a h, mul_zero]

theorem survival_iff (blind : Blind r) : Survives r p q ↔ p = q := by
  constructor
  · intro ok
    funext j
    apply separates
    intro x hx
    let d (i : J) := (signed x (p i) - signed x (q i)) / 2
    have bd : ∀ i, -1 ≤ d i ∧ d i ≤ 1 := by
      intro i
      have a := unit x hx (p i)
      have b := unit x hx (q i)
      dsimp [d]
      omega
    have e : ∀ i, signed x (p i) - signed x (q i) = 2 * d i := by
      intro i
      have a := unit x hx (p i)
      have b := unit x hx (q i)
      dsimp [d]
      omega
    have rel : Relation r d := by
      intro h
      have z := project ok x h
      have w : ∀ i, r i h * (signed x (p i) - signed x (q i)) =
          2 * (r i h * d i) := by
        intro i
        rw [e i]
        ring
      simp_rw [w] at z
      rw [← Finset.mul_sum] at z
      omega
    have h := blind d bd rel j
    have c := e j
    omega
  · rintro rfl a h
    simp

variable [DecidableEq J]

open scoped Classical in
def retained (r : J → H → ℤ) (f : J → Phase A → Phase A → ℂ) : ℂ :=
  ∑ p : J → Phase A, ∑ q : J → Phase A,
    if Survives r p q then ∏ j, f j (p j) (q j) else 0

theorem factor (blind : Blind r) (f : J → Phase A → Phase A → ℂ) :
    retained r f = ∏ j, ∑ a, f j a a := by
  unfold retained
  simp only [survival_iff blind]
  rw [Fintype.prod_sum]
  simp

/- The spectral data of one device at each site. A common angle has owner
none. A source-specific angle carries the source index as owner. -/
structure Device (J S E A B C : Type*) where
  right : J → E → Bool
  branch : J → E → Bool
  owner : A → Option S
  amp : J → S → E → B → Phase A → C → ℂ

variable [Fintype C] [DecidableEq B]

def gram (M : Device J S E A B C) (j : J) (s t : S) (x y : E) (u v : B)
    (a b : Phase A) : ℂ :=
  ∑ c, M.amp j s x u a c * star (M.amp j t y v b c)

def localSum (M : Device J S E A B C) (j : J) (s t : S) (x y : E) (u v : B) : ℂ :=
  ∑ a, gram M j s t x y u v a a

def tag (s : S) (b : Bool) : Option S := if b then some s else none

/- Single-device inputs. The reversed right branches are orthogonal at
each matched phase. No global identity for source blocks is assumed. -/
structure LocalLaw (M : Device J S E A B C) : Prop where
  support : ∀ j s x u a c, M.amp j s x u a c ≠ 0 →
    M.owner a.1 = tag s (M.right j x)
  common : ∀ j s t x u a c, M.right j x = false →
    M.amp j s x u a c = M.amp j t x u a c
  fixed : ∀ j s x y u a c, M.right j x = M.right j y →
    M.branch j x = M.branch j y → M.amp j s x u a c = M.amp j s y u a c
  normalized : ∀ j s x u v, localSum M j s s x x u v = if u = v then 1 else 0
  reversed : ∀ j s x y u v a, M.right j x = true → M.right j y = true →
    M.branch j x ≠ M.branch j y → gram M j s s x y u v a a = 0

variable {M : Device J S E A B C}

section
omit [Fintype J] [DecidableEq A] [DecidableEq J]

theorem gram_support (law : LocalLaw M) {j : J} {s t : S} {x y : E} {u v : B}
    {a b : Phase A} (nz : gram M j s t x y u v a b ≠ 0) :
    M.owner a.1 = tag s (M.right j x) ∧ M.owner b.1 = tag t (M.right j y) := by
  obtain ⟨c, _, e⟩ := Finset.exists_ne_zero_of_sum_ne_zero nz
  constructor
  · apply law.support j s x u a c
    intro h
    simp [h] at e
  · apply law.support j t y v b c
    intro h
    simp [h] at e

theorem different_tag (law : LocalLaw M) {j : J} {s t : S} {x y : E}
    (h : tag s (M.right j x) ≠ tag t (M.right j y)) (u v : B) :
    localSum M j s t x y u v = 0 := by
  apply Finset.sum_eq_zero
  intro a _
  by_contra bad
  obtain ⟨p₁, p₂⟩ := gram_support law bad
  exact h (p₁.symm.trans p₂)

theorem shared_left (law : LocalLaw M) (j : J) (s t z : S) (x y : E)
    (hx : M.right j x = false) (hy : M.right j y = false) (u v : B) :
    localSum M j s t x y u v = localSum M j z z x y u v := by
  unfold localSum gram
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro c _
  rw [law.common j s z x u a c hx, law.common j t z y v a c hy]

theorem right_value (law : LocalLaw M) (j : J) (s : S) (x y : E)
    (hx : M.right j x = true) (hy : M.right j y = true) (u v : B) :
    localSum M j s s x y u v =
      if M.branch j x = M.branch j y then (if u = v then 1 else 0) else 0 := by
  split
  next h =>
    rw [← law.normalized j s x u v]
    unfold localSum gram
    apply Finset.sum_congr rfl
    intro a _
    apply Finset.sum_congr rfl
    intro c _
    rw [law.fixed j s y x v a c (hy.trans hx.symm) h.symm]
  next h =>
    exact Finset.sum_eq_zero fun a _ => law.reversed j s x y u v a hx hy h

theorem basis_local (law : LocalLaw M) (j : J) (s z : S) (x y : E) (u v : B) :
    localSum M j s s x y u v = localSum M j z z x y u v := by
  cases hx : M.right j x <;> cases hy : M.right j y
  · exact shared_left law j s s z x y hx hy u v
  · rw [different_tag law (s := s) (t := s) (j := j) (x := x) (y := y)
       (by simp [tag, hx, hy]), different_tag law (by simp [tag, hx, hy])]
  · rw [different_tag law (s := s) (t := s) (j := j) (x := x) (y := y)
       (by simp [tag, hx, hy]), different_tag law (by simp [tag, hx, hy])]
  · rw [right_value law j s x y hx hy, right_value law j z x y hx hy]

end

/- w is an arbitrary launch matrix on the complete readout and spin basis,
with no product assumption within the array. -/
abbrev Launch (J E B : Type*) := E → E → (J → B) → (J → B) → ℂ

variable [Fintype B]

def block (M : Device J S E A B C) (r : J → H → ℤ) (w : Launch J E B)
    (s t : S) (x y : E) : ℂ :=
  ∑ u : J → B, ∑ v : J → B, w x y u v *
    retained r (fun j => gram M j s t x y (u j) (v j))

def Left (M : Device J S E A B C) (x : E) : Prop := ∀ j, M.right j x = false

variable (w : Launch J E B)

omit [DecidableEq B] in
theorem block_product (blind : Blind r) (s t : S) (x y : E) :
    block M r w s t x y =
      ∑ u : J → B, ∑ v : J → B, w x y u v * ∏ j, localSum M j s t x y (u j) (v j) := by
  simp only [block, factor blind, localSum]

theorem common_basis (law : LocalLaw M) (blind : Blind r) (s z : S) (x y : E) :
    block M r w s s x y = block M r w z z x y := by
  simp_rw [block_product w blind, basis_local law _ s z]

theorem block_tags (law : LocalLaw M) (blind : Blind r)
    {s t : S} {x y : E} (nz : block M r w s t x y ≠ 0) :
    ∀ j, tag s (M.right j x) = tag t (M.right j y) := by
  intro j
  by_contra ne
  apply nz
  rw [block_product w blind]
  apply Finset.sum_eq_zero
  intro u _
  apply Finset.sum_eq_zero
  intro v _
  rw [Finset.prod_eq_zero (Finset.mem_univ j) (different_tag law ne (u j) (v j)), mul_zero]

theorem basis_sector (law : LocalLaw M) (blind : Blind r) {s : S} {x y : E}
    (nz : block M r w s s x y ≠ 0) : Left M x ↔ Left M y := by
  have e := block_tags w law blind nz
  constructor
  · intro hx j
    have d := e j
    cases hy : M.right j y <;> simp_all [tag, hx j]
  · intro hy j
    have d := e j
    cases hx : M.right j x <;> simp_all [tag, hy j]

theorem cross_zero (law : LocalLaw M) (blind : Blind r) {s t : S} (st : s ≠ t)
    {x y : E} (outside : ¬(Left M x ∧ Left M y)) : block M r w s t x y = 0 := by
  by_contra nz
  have h : ∀ j, M.right j x = false ∧ M.right j y = false := by
    intro j
    have u := block_tags w law blind nz j
    cases hx : M.right j x <;> cases hy : M.right j y <;>
      simp_all [tag]
  exact outside ⟨fun j => (h j).1, fun j => (h j).2⟩

theorem cross_kept (law : LocalLaw M) (s t z : S) {x y : E}
    (hx : Left M x) (hy : Left M y) : block M r w s t x y = block M r w z z x y := by
  unfold block
  apply Finset.sum_congr rfl
  intro u _
  apply Finset.sum_congr rfl
  intro v _
  congr 2
  funext j a b
  unfold gram
  apply Finset.sum_congr rfl
  intro c _
  rw [law.common j s z x (u j) a c (hx j), law.common j t z y (v j) b c (hy j)]

theorem conserved (law : LocalLaw M) (blind : Blind r) (s : S) (x : E) :
    block M r w s s x x = ∑ u, w x x u u := by
  rw [block_product w blind]
  apply Finset.sum_congr rfl
  intro u _
  rw [Finset.sum_eq_single u]
  · simp [law.normalized]
  · intro v _ ne
    have h : ∃ j, u j ≠ v j := by
      by_contra bad
      exact ne (funext (fun j => (not_not.mp (fun e => bad ⟨j,e⟩)).symm))
    obtain ⟨j, diff⟩ := h
    rw [Finset.prod_eq_zero (Finset.mem_univ j) (by rw [law.normalized, ite_eq_right diff]), mul_zero]
  · simp

/- Without blindness, every right-hand mask in a nonzero cross block
must separately have a balanced partition of its own rate rows. -/
def Balanced (r : J → H → ℤ) (mask : J → Bool) : Prop :=
  ∃ d, Relation r d ∧
    ∀ j, if mask j then d j = 1 ∨ d j = -1 else d j = 0

omit [DecidableEq J] in
theorem balance_one (ok : Survives r p q) (o : A → Option S) {s t : S} (st : s ≠ t)
    (l m : J → Bool)
    (hp : ∀ j, o (p j).1 = tag s (l j)) (hq : ∀ j, o (q j).1 = tag t (m j)) :
    Balanced r l := by
  classical
  let x (a : A) : ℤ := if o a = some s then 1 else 0
  refine ⟨_, project ok x, ?_⟩
  intro j
  have ts := Ne.symm st
  have z : signed x (q j) = 0 := by
    cases h : m j <;> simp [signed, x, hq, tag, h, ts]
  rw [z, sub_zero]
  cases h : l j <;> simp [signed, x, hp, tag, h]

omit [DecidableEq J] [Fintype A] in
theorem survival_reverse (ok : Survives r p q) : Survives r q p := by
  intro a h
  have e := ok a h
  simp_rw [mul_sub, Finset.sum_sub_distrib] at e ⊢
  exact sub_eq_zero.mpr (sub_eq_zero.mp e).symm

theorem necessary_partitions (law : LocalLaw M) {s t : S} (st : s ≠ t)
    {x y : E} (nz : block M r w s t x y ≠ 0) :
    Balanced r (fun j => M.right j x) ∧ Balanced r (fun j => M.right j y) := by
  obtain ⟨u, _, hu⟩ := Finset.exists_ne_zero_of_sum_ne_zero nz
  obtain ⟨v, _, hv⟩ := Finset.exists_ne_zero_of_sum_ne_zero hu
  have h := (mul_ne_zero_iff.mp hv).2
  unfold retained at h
  obtain ⟨p, _, hp⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  obtain ⟨q, _, hq⟩ := Finset.exists_ne_zero_of_sum_ne_zero hp
  split at hq
  next ok =>
    have tagpair := fun j => gram_support law
        (Finset.prod_ne_zero_iff.mp hq j (Finset.mem_univ j))
    exact ⟨balance_one ok M.owner st _ _
        (fun j => (tagpair j).1) (fun j => (tagpair j).2),
      balance_one (survival_reverse ok) M.owner (Ne.symm st) _ _
        (fun j => (tagpair j).2) (fun j => (tagpair j).1)⟩
  next => exact (hq rfl).elim

/- If no proper subset supports a nonzero ternary relation, a cross
entry can couple only uniform masks, each all left or all right. -/
def NoProper (r : J → H → ℤ) : Prop :=
  ∀ d, (∀ j, -1 ≤ d j ∧ d j ≤ 1) → Relation r d →
    (∃ j, d j = 0) → ∀ j, d j = 0

def Uniform (mask : J → Bool) : Prop :=
  (∀ j, mask j = false) ∨ (∀ j, mask j = true)

omit [DecidableEq J] in
theorem uniform_mask (small : NoProper r) {mask : J → Bool}
    (bal : Balanced r mask) : Uniform mask := by
  obtain ⟨d, rel, h⟩ := bal
  by_cases empty : ∃ j, d j = 0
  · have bd : ∀ j, -1 ≤ d j ∧ d j ≤ 1 := by
      intro j
      have t := h j
      split at t <;> omega
    have zero := small d bd rel empty
    left
    intro j
    have t := h j
    cases e : mask j <;> simp_all
  · right
    intro j
    have t := h j
    have nz : d j ≠ 0 := fun z => empty ⟨j,z⟩
    cases e : mask j <;> simp_all

theorem uniform_cross (law : LocalLaw M) (small : NoProper r) {s t : S}
    (st : s ≠ t) {x y : E} (nz : block M r w s t x y ≠ 0) :
    Uniform (fun j => M.right j x) ∧ Uniform (fun j => M.right j y) := by
  have masks := necessary_partitions w law st nz
  exact ⟨uniform_mask small masks.1, uniform_mask small masks.2⟩

/- Source and outside reference Q may share an arbitrary matrix ρ.
The array launch w is independent of them. -/
variable {Q : Type*}

def joint (M : Device J S E A B C) (r : J → H → ℤ) (w : Launch J E B)
    (ρ : S → Q → S → Q → ℂ) (s : S) (i : Q) (t : S) (k : Q) (x y : E) : ℂ :=
  ρ s i t k * block M r w s t x y

open scoped Classical in
def keep (M : Device J S E A B C) (D : E → E → ℂ) (x y : E) : ℂ :=
  if Left M x ∧ Left M y then D x y else 0

open scoped Classical in
def rest (M : Device J S E A B C) (D : E → E → ℂ) (x y : E) : ℂ :=
  if ¬Left M x ∧ ¬Left M y then D x y else 0

theorem split_basis (law : LocalLaw M) (blind : Blind r) (z : S) (x y : E) :
    block M r w z z x y =
    keep M (block M r w z z) x y + rest M (block M r w z z) x y := by
  by_cases h : block M r w z z x y = 0
  · simp [keep, rest, h]
  have iff := basis_sector w law blind h
  by_cases hx : Left M x
  · simp [keep, rest, hx, iff.mp hx]
  · simp [keep, rest, hx, mt iff.mpr hx]

theorem cross_block (law : LocalLaw M) (blind : Blind r) {s t : S} (st : s ≠ t)
    (z : S) (x y : E) : block M r w s t x y = keep M (block M r w z z) x y := by
  unfold keep
  split
  next h => exact cross_kept w law s t z h.1 h.2
  next h => exact cross_zero w law blind st h

variable (ρ : S → Q → S → Q → ℂ)

theorem flag_decomposition [DecidableEq S] (law : LocalLaw M) (blind : Blind r)
    (z s t : S) (i k : Q) (x y : E) :
    joint M r w ρ s i t k x y =
    ρ s i t k * keep M (block M r w z z) x y +
    (if s = t then ρ s i t k else 0) * rest M (block M r w z z) x y := by
  unfold joint
  by_cases eq : s = t
  · subst t
    rw [common_basis w law blind s z, split_basis w law blind z x y, mul_add]
    simp
  · rw [cross_block w law blind eq z, ite_eq_right eq, zero_mul, add_zero]

theorem record_only [Fintype S] [Fintype Q] (law : LocalLaw M) (blind : Blind r)
    (one : (∑ s, ∑ i, ρ s i s i) = 1) (z : S) (x y : E) :
    (∑ s, ∑ i, joint M r w ρ s i s i x y) = block M r w z z x y := by
  calc
    _ = ∑ s, ∑ i, ρ s i s i * block M r w z z x y := by
      apply Finset.sum_congr rfl
      intro s _
      simp only [joint, common_basis w law blind s z]
    _ = _ := by simp_rw [← Finset.sum_mul, one, one_mul]

variable [Fintype E]

open scoped Classical in
def weight (M : Device J S E A B C) (w : Launch J E B) : ℂ :=
  ∑ x, if Left M x then ∑ u, w x x u u else 0

theorem keep_trace (law : LocalLaw M) (blind : Blind r) (z : S) :
    (∑ x, keep M (block M r w z z) x x) = weight M w := by
  apply Finset.sum_congr rfl
  intro x _
  by_cases h : Left M x <;> simp [keep, conserved w law blind, h]

theorem source_only [DecidableEq S] (law : LocalLaw M) (blind : Blind r)
    (one : (∑ x, ∑ u, w x x u u) = 1) (s t : S) (i k : Q) :
    (∑ x, joint M r w ρ s i t k x x) =
      ρ s i t k * (if s = t then 1 else weight M w) := by
  unfold joint
  rw [← Finset.mul_sum]
  by_cases eq : s = t
  · subst t
    simp [conserved w law blind, one]
  · simp only [cross_block w law blind eq s, keep_trace w law blind, ite_eq_right eq]

end Flag480

#print axioms Flag480.unit
#print axioms Flag480.separates
#print axioms Flag480.signed_expand
#print axioms Flag480.project
#print axioms Flag480.survival_iff
#print axioms Flag480.factor
#print axioms Flag480.gram_support
#print axioms Flag480.different_tag
#print axioms Flag480.shared_left
#print axioms Flag480.right_value
#print axioms Flag480.basis_local
#print axioms Flag480.block_product
#print axioms Flag480.common_basis
#print axioms Flag480.block_tags
#print axioms Flag480.basis_sector
#print axioms Flag480.cross_zero
#print axioms Flag480.cross_kept
#print axioms Flag480.conserved
#print axioms Flag480.balance_one
#print axioms Flag480.survival_reverse
#print axioms Flag480.necessary_partitions
#print axioms Flag480.uniform_mask
#print axioms Flag480.uniform_cross
#print axioms Flag480.split_basis
#print axioms Flag480.cross_block
#print axioms Flag480.flag_decomposition
#print axioms Flag480.record_only
#print axioms Flag480.keep_trace
#print axioms Flag480.source_only
