import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Group.List.Basic
namespace Wire482
set_option maxHeartbeats 7500000
set_option maxRecDepth 32768

abbrev P := List Nat
def id6 : P := [0,1,2,3,4,5]
def applyAt (p : P) (i : Nat) := p[i]?.getD 99
def shift (i j k : Nat) : Nat :=
  if k == i then j else if k == j then i else k
def edge (e : Nat) (p : P) : List P :=
  let t := shift (e/10-1) (e%10-1)
  [p.map t, id6.map fun i => applyAt p (t i)]
def expand (w : List Nat) := w.foldl (fun l e => l.flatMap (edge e)) [id6]
def port (p q : P) (k : Nat) : Nat :=
  if k < 6 then
    let i := applyAt p k
    if i < 3 then i else i+6
  else
    let i := applyAt q (k-6)
    if i < 3 then i+6 else i
def erasePin (a : P × Nat) (k : Nat) : P × Nat :=
  let u := applyAt a.1 k
  (a.1.map (fun i => if i == k then u else i),a.2 + (if k == u then 1 else 0))
def sew (p q : P) : P × Nat :=
  let a := [3,4,5,9,10,11].foldl erasePin ((List.range 12).map (port p q),0)
  ([0,1,2,6,7,8].map (fun i => let j := applyAt a.1 i; if j < 3 then j else j - 3),a.2)
def left1 : P := [25,36,15,26,14]
def right1 : P := [23,13,36,15]
def left2 : P := [35,13,16,24]
def right2 : P := [35,34,23,15,36]
def left3 : P := [12,23,14,25,26]
def right3 : P := [16,36,45,24,34]

def unique (x y : P) :=
  (expand x).eraseDups.flatMap fun p => (expand y).eraseDups.map fun q => sew p q
def uniform (x : P) (k : Nat) :=
  let l := expand x
  l.eraseDups.all (fun p => l.count p == k)
def powers : List (P × Bool) := [([0,1,2],true),([1,2,0],true),([2,0,1],true),
               ([0,2,1],false),([1,0,2],false),([2,1,0],false)]
def actions := powers.flatMap fun (a,s) =>
  powers.map fun (b,t) =>
    let g := a ++ b.map (· + 3)
    let h := id6.map (fun i => g.idxOf i)
    (s == t,g,h)
def key (p : P) (n : Nat) := p.foldl (fun a b => 10*a + b) n
def change (p : P) (g h : P) :=
  h.map fun k => applyAt g (applyAt p k)

abbrev Diagram := P × Nat
abbrev Term := Bool × Diagram
def act (i : Nat) := actions[i%36]?.getD (true,id6,id6)
def turn (t : Term) (i : Nat) : Option Term :=
  let (s,g,h) := act i
  let u := change t.2.1 g h
  if 36 ≤ i ∧ s = false ∧ u = t.2.1 then none
  else some (s == t.1,u,t.2.2)
def trim (ts : List Term) (w : P) : List Term :=
  (ts.zip w).filterMap fun (t,i) => turn t i

def label (s : Bool) (j : Nat) (l : List Diagram) : List Term :=
  l.map fun (p,k) => (s,p,k+j)
def t1 := label true 0 (unique left1 right1)
def t2 := label false 0 (unique left2 right2)
def t3 := label true 1 (unique left3 right3)
def ref : Diagram := ([1,2,0,4,5,3],2)
def w1 : P := [39, 21, 33, 40, 30, 41, 30, 32, 39, 21, 33, 40, 30, 41, 30, 32, 13, 5, 16, 14, 13, 17, 54, 12, 13, 5, 16, 14, 13, 17, 54, 12, 33, 54, 30, 35, 33, 32, 18, 34, 33, 54, 30, 35, 33, 32, 18, 34, 5, 5, 41, 4, 40, 1, 0, 39, 5, 5, 41, 4, 40, 1, 0, 39]
def w2 : P := [41, 20, 18, 18, 21, 40, 39, 21, 22, 22, 21, 24, 66, 19, 21, 18, 32, 34, 5, 18, 54, 35, 15, 2, 8, 0, 25, 60, 33, 11, 25, 28, 2, 4, 7, 6, 60, 5, 27, 10, 4, 30, 13, 54, 3, 1, 13, 16, 11, 6, 11, 66, 17, 8, 7, 8, 7, 39, 40, 0, 7, 10, 17, 41]
def w3 : P := [22, 41, 23, 66, 26, 22, 23, 39, 22, 22, 19, 66, 26, 20, 25, 66, 18, 18, 21, 27, 66, 23, 66, 29, 39, 21, 39, 21, 18, 19, 41, 23, 24, 41, 26, 60, 26, 24, 26, 39, 0, 22, 4, 66, 2, 3, 17, 9, 18, 4, 2, 3, 66, 0, 8, 13, 39, 30, 30, 21, 54, 31, 41, 31, 12, 41, 14, 54, 14, 12, 14, 39, 30, 10, 23, 66, 32, 2, 29, 21, 6, 34, 3, 33, 66, 19, 20, 25, 39, 0, 0, 9, 60, 1, 41, 1, 12, 41, 16, 3, 14, 39, 14, 39, 6, 66, 10, 66, 8, 9, 8, 9, 66, 10, 8, 9, 66, 6, 8, 9, 39, 10, 10, 9, 66, 9, 41, 9]
def checkList :=
  let u := trim t2 w2
  let v := trim t3 w3
  trim t1 w1 ++ u ++ u ++ v ++ v ++ List.replicate 4 (true,ref)
def part (b : Bool) (l : List Term) := (l.filter fun t => t.1 == b).map Prod.snd
def radix : Nat → List Diagram → List Diagram
  | 0, l => l
  | n+1, l =>
    let f := fun d : Diagram => key d.1 d.2 / (2^n) % 2 == 0
    let (u,v) := l.partition f
    radix n u ++ radix n v

theorem counts :
    (uniform left1 4 && uniform right1 2 && uniform left2 4 && uniform right2 2 &&
     uniform left3 2 && uniform right3 4) = true := by decide +kernel


theorem sizes : t1.length = w1.length ∧ t2.length = w2.length ∧ t3.length = w3.length := by
  decide +kernel
theorem matchTerms :
  radix 22 (part true checkList) = radix 22 (part false checkList) := by decide +kernel

theorem radix_perm (n : Nat) (l : List Diagram) : (radix n l).Perm l := by
  induction n generalizing l with
  | zero => exact List.Perm.refl _
  | succ n ih =>
    simp only [radix, List.partition_eq_filter_filter]
    exact ((ih _).append (ih _)).trans (List.filter_append_perm _ _)

theorem paired : (part true checkList).Perm (part false checkList) := by
  have e := radix_perm 22 (part true checkList)
  rw [matchTerms] at e
  exact e.symm.trans (radix_perm _ _)

def Alternates (f : Diagram → ℝ) : Prop :=
  ∀ (i : Nat) (p : P) (n : Nat),
   f (change p (act i).2.1 (act i).2.2,n) = if (act i).1 then f (p,n) else -f (p,n)

noncomputable def value (f : Diagram → ℝ) (t : Term) := if t.1 then f t.2 else -f t.2
noncomputable def total (f : Diagram → ℝ) (l : List Term) := (l.map (value f)).sum

theorem step (f : Diagram → ℝ) (h : Alternates f) (t : Term) (i : Nat) :
    (turn t i).elim (0:ℝ) (value f) = value f t := by
  rcases t with ⟨b,p,n⟩
  have eq := h i p n
  simp only [turn]
  split
  · rename_i h₀
    rw [h₀.2.1,h₀.2.2] at eq
    simp only [Bool.false_eq_true,ite_false] at eq
    have z : f (p,n) = 0 := by linarith
    simp [value,z]
  · cases b <;> cases q : (act i).1 <;> simp [value,eq,q]

theorem trim_ok (f : Diagram → ℝ) (h : Alternates f) (l : List Term) (w : P)
    (n : l.length=w.length) : total f (trim l w) = total f l := by
  induction l generalizing w with
  | nil => cases w <;> simp_all [total,trim]
  | cons t l ih =>
    cases w with
    | nil => simp at n
    | cons i w =>
      have a := ih w (Nat.succ.inj n)
      have b := step f h t i
      unfold total trim at a ⊢
      cases e : turn t i <;> simp [e] at b ⊢ <;> rw [a] <;> simp [← b]

theorem apart (f : Diagram → ℝ) (l : List Term) :
    total f l = ((part true l).map f).sum - ((part false l).map f).sum := by
  induction l with
  | nil => simp [total,part]
  | cons t l ih =>
    rcases t with ⟨b,x⟩
    unfold total part at ih ⊢
    cases b <;> simp [value] at ih ⊢ <;> linarith

theorem cancellation (f : Diagram → ℝ) (h : Alternates f) :
    total f t1 + 2 * total f t2 + 2 * total f t3 = -4 * f ref := by
  have z := apart f checkList
  rw [(paired.map f).sum_eq,sub_self] at z
  have app (l r : List Term) : total f (l++r) = total f l + total f r := by
    simp [total]
  have rr : total f (List.replicate 4 (true,ref)) = 4 * f ref := by
    simp [total,value]
    linarith
  unfold checkList at z
  simp only [app,rr,trim_ok f h t1 w1 sizes.1,trim_ok f h t2 w2 sizes.2.1,
    trim_ok f h t3 w3 sizes.2.2] at z
  linarith

end Wire482

#print axioms Wire482.counts
#print axioms Wire482.sizes
#print axioms Wire482.matchTerms
#print axioms Wire482.radix_perm
#print axioms Wire482.paired
#print axioms Wire482.step
#print axioms Wire482.trim_ok
#print axioms Wire482.apart
#print axioms Wire482.cancellation
