import Fork
noncomputable section
open Finset SimpleGraph
open scoped Classical
namespace RootRecord
variable {V : Type*} [Fintype V] [DecidableEq V]
abbrev State (V : Type*) := V → Bool
def sign (b : Bool) : ℝ := if b then -1 else 1
def flip (x : State V) : Equiv.Perm (State V) where
  toFun y i := xor (x i) (y i)
  invFun y i := xor (x i) (y i)
  left_inv y := by funext i; dsimp; cases x i <;> cases y i <;> rfl
  right_inv y := by funext i; dsimp; cases x i <;> cases y i <;> rfl

omit [Fintype V] [DecidableEq V] in
theorem times (x y : State V) (i : V) :
    sign (flip x y i) = sign (x i) * sign (y i) := by
  change sign (xor (x i) (y i)) = _
  cases x i <;> cases y i <;> norm_num [sign]

def link (x : State V) : Sym2 V → ℝ :=
  Sym2.lift ⟨fun i j => sign (x i)*sign (x j),fun _ _ => mul_comm _ _⟩
def weight (v : ℝ) (E : Finset (Sym2 V)) (x : State V) :=
  ∏ e ∈ E, (1+v*link x e)
def obs (v : ℝ) (E : Finset (Sym2 V)) (f : State V → ℝ) :=
  ∑ x, f x*weight v E x
def char (f : State V → ℝ) : Prop := ∀ x y, f (flip x y) = f x*f y
def two (i j : V) (x : State V) := sign (x i)*sign (x j)
def raw (v : ℝ) (E : Finset (Sym2 V)) (i j : V) := obs v E (two i j)

theorem base {f : State V → ℝ} (h : char f) : 0 ≤ ∑ y, f y := by
  by_cases c : ∀ x, f x = 1
  · simp [c]
  push Not at c
  obtain ⟨x,hx⟩ := c
  have w := Equiv.sum_comp (flip x) f
  simp_rw [h x,← Finset.mul_sum] at w
  have z : (f x-1)*(∑ y, f y) = 0 := by linarith
  exact ((mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr hx)).ge

theorem positiveObs {v : ℝ} (hv : 0 < v) (E : Finset (Sym2 V)) (f : State V → ℝ)
    (h : char f) : 0 ≤ obs v E f := by
  induction E using Finset.induction_on generalizing f with
  | empty => simpa [obs,weight] using base h
  | @insert e E he ih =>
    let g : State V → ℝ := fun x => f x * link x e
    have gg : char g := by
      intro x y
      have t : link (flip x y) e = link x e * link y e := by
        induction e using Sym2.inductionOn with
        | _ i j => simp [link,times]; ring
      unfold g
      rw [h x y,t]; ring
    have eq : obs v (insert e E) f = obs v E f + v * obs v E g := by
      unfold obs
      rw [Finset.mul_sum,← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro x _
      unfold weight g
      rw [Finset.prod_insert he]
      ring
    rw [eq]
    exact add_nonneg (ih _ h) (mul_nonneg hv.le (ih _ gg))

theorem positiveRaw {v : ℝ} (hv : 0 < v) (E : Finset (Sym2 V)) (i j : V) :
    0 ≤ raw v E i j := by
  apply positiveObs hv
  intro x y
  unfold two
  simp only [times]
  ring

theorem addEdge {v : ℝ} (E : Finset (Sym2 V)) (r i j : V) (he : s(i,j) ∈ E) :
    raw v E r j = raw v (E.erase s(i,j)) r j + v * raw v (E.erase s(i,j)) r i := by
  unfold raw obs
  rw [Finset.mul_sum,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl ?_
  intro x _
  have m : weight v E x = (1+v*link x s(i,j))*weight v (E.erase s(i,j)) x :=
    (Finset.mul_prod_erase _ _ he).symm
  rw [m]
  simp only [link,Sym2.lift_mk,two]
  have u : sign (x j)^2=1 := by cases x j <;> norm_num [sign]
  linear_combination v * sign (x r) * sign (x i) * weight v (E.erase s(i,j)) x * u

theorem both {v : ℝ} (E : Finset (Sym2 V)) (r i j : V) (he : s(i,j) ∈ E) :
    raw v E r i = raw v (E.erase s(i,j)) r i + v * raw v (E.erase s(i,j)) r j := by
  rw [@Sym2.eq_swap V i j] at he ⊢
  exact addEdge _ _ _ _ he

theorem self {v : ℝ} (hv : 0 < v) (ht : v < 1) (E : Finset (Sym2 V)) (r : V) :
    0 < raw v E r r := by
  apply Finset.sum_pos _ Finset.univ_nonempty
  intro x _
  have a : two r r x = 1 := by unfold two; cases x r <;> norm_num [sign]
  rw [a,one_mul]
  apply Finset.prod_pos
  intro e _
  induction e using Sym2.inductionOn with
  | _ i j =>
    simp only [link,Sym2.lift_mk]
    cases x i <;> cases x j <;> norm_num [sign] <;> linarith

def edges (G : SimpleGraph V) : Finset (Sym2 V) := G.edgeFinset

theorem moves {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) {i j : V} (r : V)
    (h : G.Adj i j) (z : raw v (edges G) r i = 0) : raw v (edges G) r j = 0 := by
  have e : s(i,j) ∈ edges G := mem_edgeFinset.mpr (G.mem_edgeSet.mpr h)
  have g := both (v:=v) _ r i j e
  have f := positiveRaw hv ((edges G).erase s(i,j)) r i
  have t := positiveRaw hv ((edges G).erase s(i,j)) r j
  have u : v*raw v ((edges G).erase s(i,j)) r j = 0 := by
    linarith [mul_nonneg hv.le t]
  have b := (mul_eq_zero.mp u).resolve_left hv.ne'
  have a : raw v ((edges G).erase s(i,j)) r i = 0 := by linarith
  rw [addEdge _ _ _ _ e,a,b];ring

theorem propagate {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) {i j : V} (r : V)
    (p : G.Walk i j) : raw v (edges G) r i = 0 → raw v (edges G) r j = 0 := by
  induction p with
  | nil => exact id
  | cons h _ ih => exact fun z => ih (moves hv r h z)

theorem support {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1) (r j : V) :
    raw v (edges G) r j = 0 ↔ ¬ G.Reachable r j := by
  constructor
  · rintro z ⟨p⟩
    exact (self hv ht _ r).ne' (propagate hv r p.reverse z)
  intro off
  let u : State V := fun i => decide (G.Reachable r i)
  have k (x : State V) : weight v (edges G) (flip u x) = weight v (edges G) x := by
    apply Finset.prod_congr rfl
    intro e
    induction e using Sym2.inductionOn with
    | _ i l =>
      intro h
      have z := G.mem_edgeSet.mp (mem_edgeFinset.mp h)
      have t : G.Reachable r i ↔ G.Reachable r l :=
        ⟨fun a => a.trans z.reachable,fun a => a.trans z.symm.reachable⟩
      have eq : u i = u l := by simp [u,t]
      simp only [link,Sym2.lift_mk,times,eq]
      cases u l <;> cases x i <;> cases x l <;> norm_num [sign]
  have rev (x : State V) : two r j (flip u x) = - two r j x := by
    have a : sign (u r) = -1 := by simp [sign,u]
    have b : sign (u j) = 1 := by simp [sign,u,off]
    simp only [two,times,a,b]
    ring
  have eq := Equiv.sum_comp (flip u) (fun x => two r j x * weight v (edges G) x)
  simp only [rev,k,neg_mul,Finset.sum_neg_distrib] at eq
  unfold raw obs
  linarith

def profile (G : SimpleGraph V) (v : ℝ) (r i : V) :=
  raw v (edges G) r i / raw v (edges G) r r

def quiet (G : SimpleGraph V) (v : ℝ) (r i j : V) : Prop :=
  profile G v r j = v*profile G v r i

theorem deletion (G : SimpleGraph V) (e : Sym2 V) :
    edges (G.deleteEdges {e}) = (edges G).erase e := by
  ext d
  simp [edges,SimpleGraph.edgeSet_deleteEdges,and_comm]

theorem balance {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    (r : V) {i j : V} (h : G.Adj i j) :
    quiet G v r i j ↔ ¬ (G.deleteEdges {s(i,j)}).Reachable r j := by
  rw [← support hv ht,deletion]
  have e : s(i,j) ∈ edges G := mem_edgeFinset.mpr (G.mem_edgeSet.mpr h)
  have den := (self hv ht (edges G) r).ne'
  unfold quiet profile
  rw [← mul_div_assoc,div_left_inj₀ den,addEdge _ _ _ _ e,both _ _ _ _ e]
  have k : 0 < 1-v^2 := by nlinarith
  constructor
  · intro eq
    apply (mul_eq_zero.mp (show (1-v^2)*raw v ((edges G).erase s(i,j)) r j = 0 by linarith)).resolve_left k.ne'
  · intro z
    rw [z];ring

theorem oneWay {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    (con : G.Connected) (r i j : V) (q : quiet G v r i j) : ¬ quiet G v r j i := by
  intro q'
  have nz : raw v (edges G) r i ≠ 0 := fun z => (support hv ht _ _).mp z (con r i)
  have p : profile G v r i ≠ 0 := div_ne_zero nz (self hv ht _ _).ne'
  unfold quiet at q q'
  rw [q] at q'
  have k : 0 < 1-v^2 := by nlinarith
  apply mul_ne_zero k.ne' p
  linarith

theorem tree {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    (con : G.Connected) (r : V) :
    (∀ i j, G.Adj i j → quiet G v r i j ∨ quiet G v r j i) ↔ G.IsTree := by
  constructor
  · intro a
    apply SimpleGraph.IsTree.mk con
    rw [isAcyclic_iff_forall_adj_isBridge]
    intro i j h
    by_contra nb
    rcases a i j h with q|q
    · exact (balance hv ht r h).mp q ((con r j).reachable_deleteEdges_of_not_isBridge nb)
    · rw [@Sym2.eq_swap V i j] at nb
      exact (balance hv ht r h.symm).mp q ((con r i).reachable_deleteEdges_of_not_isBridge nb)
  · intro t i j h
    have b := isAcyclic_iff_forall_adj_isBridge.mp t.isAcyclic h
    rw [balance hv ht r h,balance hv ht r h.symm,@Sym2.eq_swap V j i]
    by_contra! q
    exact (isBridge_iff.mp b) (q.2.symm.trans q.1)

theorem difference {G : SimpleGraph V} {v : ℝ} (r : V) {i j : V} (h : G.Adj i j) :
    profile G v r j - v * profile G v r i =
      (1-v^2)*raw v (edges (G.deleteEdges {s(i,j)})) r j / raw v (edges G) r r := by
  have e : s(i,j) ∈ edges G := mem_edgeFinset.mpr (G.mem_edgeSet.mpr h)
  unfold profile
  rw [deletion,← mul_div_assoc,← sub_div,addEdge _ _ _ _ e,both _ _ _ _ e]
  ring

theorem transmit {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    (r : V) {i j : V} (h : G.Adj i j) :
    v * profile G v r i ≤ profile G v r j := by
  rw [← sub_nonneg, difference r h]
  exact div_nonneg (mul_nonneg (by nlinarith) (positiveRaw hv _ _ _)) (self hv ht _ _).le

theorem floor {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    {i j : V} (r : V) (p : G.Walk i j) :
    v^p.length * profile G v r i ≤ profile G v r j := by
  induction p with
  | nil => simp
  | cons h p ih =>
    rw [SimpleGraph.Walk.length_cons,pow_succ,mul_assoc]
    exact le_trans (mul_le_mul_of_nonneg_left (transmit hv ht r h) (by positivity)) ih

theorem capacity {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    (r : V) {i j : V} (h : G.Adj i j) :
    raw v (edges G) r r ≤ (1+v)*raw v (edges (G.deleteEdges {s(i,j)})) r r := by
  have e : s(i,j) ∈ edges G := mem_edgeFinset.mpr (G.mem_edgeSet.mpr h)
  rw [deletion]
  unfold raw obs
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro x _
  have a : two r r x = 1 := by unfold two; cases x r <;> norm_num [sign]
  have w : weight v (edges G) x =
    (1+v*link x s(i,j))*weight v ((edges G).erase s(i,j)) x :=
      (Finset.mul_prod_erase _ _ e).symm
  rw [a,one_mul,one_mul,w]
  apply mul_le_mul_of_nonneg_right
  · simp only [link,Sym2.lift_mk]
    cases x i <;> cases x j <;> norm_num [sign] <;> linarith
  · unfold weight
    apply Finset.prod_nonneg
    intro f _
    induction f using Sym2.inductionOn with
    | _ k l =>
      simp only [link,Sym2.lift_mk]
      cases x k <;> cases x l <;> norm_num [sign] <;> linarith

theorem detour {G : SimpleGraph V} {v : ℝ} (hv : 0 < v) (ht : v < 1)
    {r i j : V} (h : G.Adj i j) (p : (G.deleteEdges {s(i,j)}).Walk r j) :
    (1-v)*v^p.length ≤ profile G v r j - v * profile G v r i := by
  rw [difference r h]
  have q := floor hv ht r p
  have d := self hv ht (edges (G.deleteEdges {s(i,j)})) r
  unfold profile at q
  rw [div_self d.ne',mul_one,le_div_iff₀ d] at q
  rw [le_div_iff₀ (self hv ht _ _)]
  have g := mul_le_mul_of_nonneg_left (capacity hv ht r h)
    (show 0 ≤ (1-v)*v^p.length from mul_nonneg (sub_nonneg.mpr ht.le) (by positivity))
  apply g.trans
  have m := mul_le_mul_of_nonneg_left q (show 0 ≤ 1-v^2 by nlinarith)
  convert m using 1
  ring
end RootRecord

#print axioms RootRecord.times
#print axioms RootRecord.base
#print axioms RootRecord.positiveObs
#print axioms RootRecord.positiveRaw
#print axioms RootRecord.addEdge
#print axioms RootRecord.both
#print axioms RootRecord.self
#print axioms RootRecord.moves
#print axioms RootRecord.propagate
#print axioms RootRecord.support
#print axioms RootRecord.deletion
#print axioms RootRecord.balance
#print axioms RootRecord.oneWay
#print axioms RootRecord.tree
#print axioms RootRecord.difference
#print axioms RootRecord.transmit
#print axioms RootRecord.floor
#print axioms RootRecord.capacity
#print axioms RootRecord.detour
