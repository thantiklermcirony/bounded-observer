import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Set.Finite.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- A constant shift in a cost row does not change any choice of target.
   Only the displayed midpoint laws constrain the merge operation. -/
namespace Merge
open Set
noncomputable section
variable {X : Type*}

def pref (c : X → X → ℝ) (z w x : X) : ℝ := c x z - c x w

def midway (c : X → X → ℝ) (m : X → X → X) : Prop :=
  ∀ x y z w, pref c z w (m x y) = (pref c z w x + pref c z w y)/2

def balanced (c : X → X → ℝ) (m : X → X → X) : Prop :=
  ∀ x y, c x (m x y) = c y (m x y)

def approximate (c : X → X → ℝ) (m : X → X → X) (ε : ℝ) : Prop :=
  ∀ x y z w, |pref c z w (m x y) - (pref c z w x + pref c z w y)/2| ≤ ε

def pairCost (c : X → X → ℝ) (x y : X) : ℝ :=
  sInf (Set.range (fun z => (c x z+c y z)/2))

variable (c : X → X → ℝ) (m : X → X → X)

theorem exact_approx (h : midway c m) : approximate c m 0 := by
  intro x y z w
  rw [h,sub_self,abs_zero]

theorem row (h0 : ∀ x, c x x=0) (h : midway c m) (x y z : X) :
    (c x z+c y z)/2 = c (m x y) z + (c x (m x y)+c y (m x y))/2 := by
  have e := h x y z (m x y)
  unfold pref at e
  rw [h0] at e
  linarith only [e]

theorem additive (h0 : ∀ x, c x x=0) (h : midway c m) (b : balanced c m)
    (x y z : X) :
    (c x z+c y z)/2 = c (m x y) z + c x (m x y) := by
  linarith only [row c m h0 h x y z,b x y]

theorem pair_minimum (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (x y z : X) :
    (c x (m x y)+c y (m x y))/2 ≤ (c x z+c y z)/2 := by
  linarith only [row c m h0 h x y z,hc (m x y) z]

theorem infimum (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (x y : X) :
    pairCost c x y = (c x (m x y)+c y (m x y))/2 := by
  have low : (c x (m x y)+c y (m x y))/2 ∈
      lowerBounds (Set.range (fun z => (c x z+c y z)/2)) := by
    rintro _ ⟨z,rfl⟩
    exact pair_minimum c m hc h0 h x y z
  apply le_antisymm
  · exact csInf_le ⟨_,low⟩ (Set.mem_range_self (m x y))
  · exact le_csInf ⟨_,Set.mem_range_self (m x y)⟩ low

theorem balanced_infimum (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (b : balanced c m) (x y : X) :
    pairCost c x y = c x (m x y) := by
  linarith only [infimum c m hc h0 h x y,b x y]

theorem symmetric_scale (h0 : ∀ x, c x x=0) (h : midway c m)
    (b : balanced c m) (sym : ∀ x z, c x z=c z x) (x y : X) :
    4*c x (m x y) = c x y := by
  have a := additive c m h0 h b x y y
  rw [h0,sym (m x y) y,← b x y] at a
  linarith only [a]

theorem symmetric_midpoint (h0 : ∀ x, c x x=0) (h : midway c m)
    (b : balanced c m) (sym : ∀ x z, c x z=c z x) (x y z : X) :
    c (m x y) z = (c x z+c y z)/2 - c x y/4 := by
  linarith only [additive c m h0 h b x y z,symmetric_scale c m h0 h b sym x y]

theorem approval_gap (h0 : ∀ x, c x x=0) (x y : X) :
    pref c y x x - pref c y x y = c x y + c y x := by
  unfold pref
  rw [h0,h0]
  ring

theorem split_gap (a b r ε : ℝ) (h : |r-(a+b)/2| ≤ ε) (p : 2*ε < b-a) :
    a < r ∧ r < b := by
  obtain ⟨l,u⟩ := abs_le.mp h
  constructor <;> linarith

theorem least_gap (ε : ℝ) (h : approximate c m ε) (z w x y : X)
    (mn : ∀ a b, pref c z w a < pref c z w b →
      pref c z w y-pref c z w x ≤ pref c z w b-pref c z w a) :
    pref c z w y-pref c z w x ≤ 2*ε := by
  by_contra! k
  obtain ⟨l,u⟩ := split_gap _ _ _ _ (h x y z w) k
  linarith only [u,mn x (m x y) l]

theorem no_positive_minimum (h : midway c m) (z w x y : X)
    (lt : pref c z w x < pref c z w y) :
    ∃ a b, 0 < pref c z w b-pref c z w a ∧
      pref c z w b-pref c z w a < pref c z w y-pref c z w x := by
  refine ⟨x,m x y,?_⟩
  rw [h]
  constructor <;> linarith

theorem minimum_exists [Finite X] (f : X → ℝ) (x y : X) (lt : f x < f y) :
    ∃ a b, f a < f b ∧ ∀ u v, f u < f v → f b-f a ≤ f v-f u := by
  let s : Set (X × X) := {p | f p.1 < f p.2}
  have e : s.Nonempty := ⟨(x,y),lt⟩
  obtain ⟨⟨a,b⟩,v,k⟩ := Set.exists_min_image s (fun p => f p.2-f p.1)
    (Set.toFinite s) e
  exact ⟨a,b,v,fun u w l => k (u,w) l⟩

theorem constant_preferences [Finite X] (h : midway c m) (z w x y : X) :
    pref c z w x = pref c z w y := by
  have no : ∀ a b, ¬ pref c z w a < pref c z w b := by
    intro a b lt
    obtain ⟨i,j,k,l⟩ := minimum_exists (pref c z w) a b lt
    have d := least_gap c m 0 (exact_approx c m h) z w i j l
    linarith only [d,k]
  exact le_antisymm (le_of_not_gt (no y x)) (le_of_not_gt (no x y))

theorem finite_collapse [Finite X] (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (x y : X) : c x y=0 := by
  have g := approval_gap c h0 x y
  rw [constant_preferences c m h y x x y] at g
  linarith only [g,hc x y,hc y x]


theorem immediate (ε : ℝ) (h : approximate c m ε) (z w x y : X)
    (gap : ∀ v, pref c z w x < pref c z w v → pref c z w y ≤ pref c z w v) :
    pref c z w y-pref c z w x ≤ 2*ε := by
  by_contra! k
  obtain ⟨l,u⟩ := split_gap _ _ _ _ (h x y z w) k
  exact (not_lt.mpr (gap (m x y) l)) u

section Capacity
variable [Fintype X]

def higher (f : X → ℝ) (x : X) : Finset X :=
  Finset.univ.filter (fun i => f x < f i)

theorem fewer (f : X → ℝ) (x y : X) (lt : f x < f y) :
    (higher f y).card < (higher f x).card := by
  apply Finset.card_lt_card
  constructor
  · intro z hz
    simp only [higher,Finset.mem_filter,Finset.mem_univ,true_and] at hz ⊢
    exact lt.trans hz
  · intro k
    have e : y ∈ higher f x := by simp [higher,lt]
    have t := k e
    simp [higher] at t

theorem count_bound (ε : ℝ) (he : 0 ≤ ε) (h : approximate c m ε)
    (z w y : X) (n : ℕ) (x : X) (rank : (higher (pref c z w) x).card ≤ n) :
    pref c z w y-pref c z w x ≤ 2*ε*n := by
  induction n generalizing x with
  | zero =>
    have v : pref c z w y ≤ pref c z w x := by
      by_contra! t
      have l := fewer _ x y t
      exact (Nat.not_lt_zero _) (l.trans_le rank)
    simpa using sub_nonpos.mpr v
  | succ n ih =>
    rcases le_or_gt (pref c z w y) (pref c z w x) with lt|lt
    · exact (sub_nonpos.mpr lt).trans (by positivity)
    · let s : Set X := {a | pref c z w x < pref c z w a}
      obtain ⟨a,v,k⟩ := Set.exists_min_image s (pref c z w) (Set.toFinite s) ⟨y,lt⟩
      have adj := immediate c m ε h z w x a (fun i l => k i l)
      have j := fewer (pref c z w) x a v
      have recu := ih a (Nat.le_of_lt_succ (j.trans_le rank))
      rw [Nat.cast_succ]
      linarith only [adj,recu]

theorem capacity (h0 : ∀ x, c x x=0)
    (ε : ℝ) (he : 0 ≤ ε) (h : approximate c m ε) (x y : X) :
    c x y + c y x ≤ 2*ε*((Fintype.card X : ℝ)-1) := by
  have l : (higher (pref c y x) y).card < Fintype.card X := by
    rw [← Finset.card_univ]
    apply Finset.card_lt_card
    constructor
    · exact Finset.subset_univ _
    · intro g
      have v := g (Finset.mem_univ y)
      simp [higher] at v
  have k : ((higher (pref c y x) y).card : ℝ) + 1 ≤ Fintype.card X := by
    exact_mod_cast l
  have a := count_bound c m ε he h y x x _ y le_rfl
  rw [approval_gap c h0 x y] at a
  exact a.trans (mul_le_mul_of_nonneg_left (by linarith only [k]) (by positivity))
end Capacity

theorem supporting_order (a b u v p q : ℝ) (hab : a < b)
    (left : v ≤ u+(b-a)*p) (right : u ≤ v+(a-b)*q) : q ≤ p := by
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hab)
  linarith only [left,right]

theorem second_differences (a b d e f : ℝ) (chord : f-a=2*(e-b)) :
    f-2*e+d=d-2*b+a := by
  linarith

theorem coarse_differences (a b d e f g i : ℝ)
    (h1 : f-a=2*(e-b)) (h2 : g-b=2*(f-d)) (h3 : i-d=2*(g-e)) :
    i-2*f+d=f-2*d+a := by
  linarith

theorem overhead (a b r c₁ c₂ c₃ k : ℝ)
    (u : (a+b)/2=r+k) (v : (c₁+c₂)/2=c₃+k) :
    r-c₃=((a-c₁)+(b-c₂))/2 := by
  linarith

theorem extension (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : 0=(a+b)/2) : a=0 := by linarith

/- Arbitrary finite binary trees. Each fork gives its children equal weight.
   The summary and its target-independent residual need no balance condition. -/
inductive Tree (α : Type*) where
  | leaf : α → Tree α
  | fork : Tree α → Tree α → Tree α

def summary : Tree X → X
  | .leaf x => x
  | .fork l r => m (summary l) (summary r)

def loss : Tree X → X → ℝ
  | .leaf x => c x
  | .fork l r => fun z => (loss l z+loss r z)/2

theorem tree_row (h0 : ∀ x, c x x=0) (h : midway c m) (t : Tree X) (z : X) :
    loss c t z = c (summary m t) z + loss c t (summary m t) := by
  induction t generalizing z with
  | leaf x =>
    simp [loss,summary,h0]
  | fork l r li ri =>
    simp only [loss,summary]
    have a := li z
    have b := ri z
    have d := li (m (summary m l) (summary m r))
    have e := ri (m (summary m l) (summary m r))
    linarith only [a,b,d,e,row c m h0 h (summary m l) (summary m r) z]

theorem tree_minimum (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (t : Tree X) (z : X) :
    loss c t (summary m t) ≤ loss c t z := by
  linarith only [tree_row c m h0 h t z,hc (summary m t) z]

theorem tree_infimum (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (t : Tree X) :
    sInf (Set.range (loss c t)) = loss c t (summary m t) := by
  have low : loss c t (summary m t) ∈ lowerBounds (Set.range (loss c t)) := by
    rintro _ ⟨z,rfl⟩
    exact tree_minimum c m hc h0 h t z
  exact le_antisymm (csInf_le ⟨_,low⟩ (Set.mem_range_self _))
    (le_csInf ⟨_,Set.mem_range_self (summary m t)⟩ low)

theorem same_summary_row (hc : ∀ x z, 0 ≤ c x z)
    (h0 : ∀ x, c x x=0) (h : midway c m) (l r : Tree X)
    (a : loss c l=loss c r) : c (summary m l)=c (summary m r) := by
  have e : loss c l (summary m l)=loss c r (summary m r) := by
    rw [← tree_infimum c m hc h0 h l,← tree_infimum c m hc h0 h r,a]
  funext z
  linarith only [tree_row c m h0 h l z,tree_row c m h0 h r z,e,congrFun a z]

theorem tree_chord (h0 : ∀ x, c x x=0) (h : midway c m) (b : balanced c m)
    (l r : Tree X) :
    let w := m (summary m l) (summary m r)
    loss c r w - loss c l w = loss c r (summary m r) - loss c l (summary m l) := by
  dsimp only
  have a := tree_row c m h0 h l (m (summary m l) (summary m r))
  have d := tree_row c m h0 h r (m (summary m l) (summary m r))
  linarith only [a,d,b (summary m l) (summary m r)]

/- Stability for the same recursion. The factor is the mean number of forks
   along a path sampled by taking a fair branch at every fork. -/
def meanDepth : Tree X → ℝ
  | .leaf _ => 0
  | .fork l r => 1+(meanDepth l+meanDepth r)/2

theorem tree_error (ε : ℝ) (h : approximate c m ε) (t : Tree X) (z w : X) :
    |pref c z w (summary m t) - (loss c t z-loss c t w)| ≤ meanDepth t * ε := by
  induction t with
  | leaf x => simp [summary,loss,meanDepth,pref]
  | fork l r li ri =>
    obtain ⟨u,v⟩ := abs_le.mp (h (summary m l) (summary m r) z w)
    obtain ⟨a,b⟩ := abs_le.mp li
    obtain ⟨d,e⟩ := abs_le.mp ri
    simp only [summary,loss,meanDepth]
    apply abs_le.mpr
    constructor <;> linarith only [u,v,a,b,d,e]

theorem tree_regret (hc : ∀ x z, 0 ≤ c x z) (h0 : ∀ x, c x x=0)
    (ε : ℝ) (h : approximate c m ε) (t : Tree X) :
    loss c t (summary m t) - sInf (Set.range (loss c t)) ≤ meanDepth t * ε := by
  suffices a : loss c t (summary m t)-meanDepth t*ε ≤ sInf (Set.range (loss c t)) by
    linarith only [a]
  refine le_csInf ⟨_,Set.mem_range_self (summary m t)⟩ ?_
  rintro _ ⟨z,rfl⟩
  have k := (abs_le.mp (tree_error c m ε h t (summary m t) z)).1
  unfold pref at k
  rw [h0] at k
  linarith only [k,hc (summary m t) z]
#print axioms exact_approx
#print axioms row
#print axioms additive
#print axioms pair_minimum
#print axioms infimum
#print axioms balanced_infimum
#print axioms symmetric_scale
#print axioms symmetric_midpoint
#print axioms approval_gap
#print axioms split_gap
#print axioms least_gap
#print axioms no_positive_minimum
#print axioms minimum_exists
#print axioms constant_preferences
#print axioms finite_collapse
#print axioms immediate
#print axioms fewer
#print axioms count_bound
#print axioms capacity
#print axioms supporting_order
#print axioms second_differences
#print axioms coarse_differences
#print axioms overhead
#print axioms extension
#print axioms tree_row
#print axioms tree_minimum
#print axioms tree_infimum
#print axioms same_summary_row
#print axioms tree_chord
#print axioms tree_error
#print axioms tree_regret
end
end Merge
