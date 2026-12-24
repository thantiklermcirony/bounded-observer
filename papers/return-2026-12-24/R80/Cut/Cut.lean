import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Data.Matrix.Mul
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- The upper bound models complex amplitudes with a specified left charge.
   The constructive part uses pairs of finite sets of occupied sites.
   See the paper for the interpretation of the final local analysers. -/
namespace Cut
open Finset Real
noncomputable section
variable {I J K : Type*}

-- Both directed inequalities are used to keep distances exact in ℕ.
def Near (a b k : ℕ) : Prop := a ≤ b+k ∧ b ≤ a+k

theorem triangle {a b c m n : ℕ} (x : Near a b m) (y : Near b c n) :
    Near a c (m+n) := by
  unfold Near at *
  omega

def Band (x : I → ℕ) (y : J → ℕ) (k : ℕ) (A : Matrix I J ℂ) : Prop :=
  ∀ i j, A i j ≠ 0 → Near (x i) (y j) k

variable {x : I → ℕ} {y : J → ℕ} {z : K → ℕ} {m n : ℕ}
variable {A : Matrix I J ℂ} {B : Matrix J K ℂ}

theorem localGate (h : ∀ i j, A i j ≠ 0 → x i = y j) :
    Band x y 0 A := by
  intro i j nz
  rw [h i j nz]
  exact ⟨le_rfl, le_rfl⟩

-- Off the contacted site the occupation count is unchanged.
theorem crossing (h : ∀ i j, A i j ≠ 0 → ∃ a : ℕ,
    a ≤ x i ∧ x i ≤ a+1 ∧ a ≤ y j ∧ y j ≤ a+1) :
    Band x y 1 A := by
  intro i j nz
  obtain ⟨a,h1,h2,h3,h4⟩ := h i j nz
  unfold Near
  omega

theorem adjoint (h : Band x y m A) : Band y x m A.conjTranspose := by
  intro j i nz
  have a : A i j ≠ 0 := by
    intro e
    apply nz
    rw [Matrix.conjTranspose_apply,e,star_zero]
  exact ⟨(h i j a).2,(h i j a).1⟩

theorem compose [Fintype J] (h : Band x y m A) (g : Band y z n B) :
    Band x z (m+n) (A*B) := by
  intro i k nz
  by_contra bad
  apply nz
  rw [Matrix.mul_apply]
  apply Finset.sum_eq_zero
  intro j _
  by_cases a : A i j = 0
  · rw [a,zero_mul]
  by_cases b : B j k = 0
  · rw [b,mul_zero]
  exact (bad (triangle (h i j a) (g j k b))).elim

theorem addBranch {C : Matrix I J ℂ} (h : Band x y m A) (g : Band x y m C) :
    Band x y m (A+C) := by
  intro i j nz
  by_cases a : A i j = 0
  · exact g i j (by simpa [a] using nz)
  exact h i j a

theorem scale (c : ℂ) (h : Band x y m A) : Band x y m (c • A) := by
  intro i j nz
  apply h i j
  intro ha
  exact nz (by simp [ha])

theorem widen (h : Band x y m A) (hm : m ≤ n) : Band x y n A := by
  intro i j nz
  have c := h i j nz
  unfold Near at *
  omega

theorem branches {T : Type*} (F : Finset T) (C : T → Matrix I J ℂ)
    (h : ∀ t ∈ F, Band x y m (C t)) : Band x y m (∑ t ∈ F, C t) := by
  intro i j nz
  by_contra bad
  apply nz
  rw [Matrix.sum_apply]
  apply Finset.sum_eq_zero
  intro t ht
  by_contra a
  exact bad (h t ht i j a)

theorem readout [Fintype I] {P : Matrix I I ℂ}
    (h : Band x y m A) (p : Band x x 0 P) :
    Band y y (2*m) (A.conjTranspose*P*A) := by
  have b := compose (compose (adjoint h) p) h
  simpa only [Nat.add_zero,two_mul] using b

-- Different branch lengths, old ancilla records and classical mixtures are allowed.
theorem instrument [Fintype I] {T : Type*} (F : Finset T)
    (U : T → Matrix I J ℂ) (P : T → Matrix I I ℂ) (k : T → ℕ)
    (w : T → ℂ) (bound : ∀ t ∈ F, k t ≤ m)
    (h : ∀ t ∈ F, Band x y (k t) (U t))
    (p : ∀ t ∈ F, Band x x 0 (P t)) :
    Band y y (2*m) (∑ t ∈ F, w t • ((U t).conjTranspose*P t*U t)) := by
  apply branches
  intro t ht
  exact scale _ (readout (widen (h t ht) (bound t ht)) (p t ht))

theorem appendCharge (s : ℕ) (U : Matrix I J ℂ)
    (h : ∀ i j, U i j ≠ 0 → x i = y j+s) :
    Band x (fun j => y j+s) 0 U :=
  localGate h

theorem pullback [Fintype I] (s : ℕ) {E : Matrix I I ℂ}
    (h : Band x x m E) (a : ∀ i j, A i j ≠ 0 → x i = y j+s) :
    Band y y m (A.conjTranspose*E*A) := by
  have aux := appendCharge (x:=x) (y:=y) s A a
  have b := compose (compose (adjoint aux) h) aux
  intro i j nz
  have step := b i j nz
  change Near (y i+s) (y j+s) (0+m+0) at step
  unfold Near at *
  omega

def gap (a b : ℕ) := a-b+(b-a)

theorem forbidden {E : Matrix I I ℂ} (h : Band x x (2*m) E)
    (i j : I) (dist : 2*m < gap (x i) (x j)) : E i j = 0 := by
  by_contra nz
  have near := h i j nz
  unfold Near at near
  unfold gap at dist
  omega

theorem lower {E : Matrix I I ℂ} (h : Band x x (2*m) E)
    (i j : I) (nz : E i j ≠ 0) : (gap (x i) (x j)+1)/2 ≤ m := by
  by_contra bad
  exact nz (forbidden h i j (by omega))

-- Gate chains use types at a fixed stage size. compose also covers changing types.
inductive Chain [Fintype I] (q : I → ℕ) : ℕ → Matrix I I ℂ → Prop
| free (A : Matrix I I ℂ) (ok : Band q q 0 A) : Chain q 0 A
| more {k : ℕ} {A : Matrix I I ℂ} (B : Matrix I I ℂ)
    (prev : Chain q k A) (ok : Band q q 1 B) : Chain q (k+1) (B*A)
| post {k : ℕ} {A : Matrix I I ℂ} (B : Matrix I I ℂ)
    (prev : Chain q k A) (ok : Band q q 0 B) : Chain q k (B*A)

theorem propagation [Fintype I] {U : Matrix I I ℂ} (h : Chain x m U) :
    Band x x m U := by
  induction h with
  | free _ ok => exact ok
  | more _ _ ok ih => simpa only [Nat.add_comm 1] using compose ok ih
  | post _ _ ok ih => simpa only [Nat.zero_add] using compose ok ih

theorem cut [Fintype I] {U P : Matrix I I ℂ} (h : Chain x m U)
    (p : Band x x 0 P) (i j : I) (dist : 2*m < gap (x i) (x j)) :
    (U.conjTranspose*P*U) i j = 0 :=
  forbidden (readout (propagation h) p) i j dist


section Words
variable [DecidableEq I] [DecidableEq J]

-- a,c are the first word in the two labs. b,d are the second.
-- A half gate followed by projection onto the contact pattern 10
-- keeps both paths. A full swap deterministically reroutes both.
inductive Resolve : Finset I → Finset I → Finset J → Finset J → ℕ → Prop
| done {a b : Finset I} {c d : Finset J} (hl : a.card=b.card) (hr : c.card=d.card) :
    Resolve a b c d 0
| half {a b : Finset I} {c d : Finset J} (i : I) (j : J)
    (ia : i∈a) (ib : i∉b) (jc : j∉c) (jd : j∈d)
    (hl : a.card=b.card+1) (hr : d.card=c.card+1) : Resolve a b c d 1
| swap {a b : Finset I} {c d : Finset J} {k : ℕ}
    (i : I) (j : J) (ia : i∈a) (ib : i∉b) (jc : j∉c) (jd : j∈d)
    (more : b.card+2 ≤ a.card)
    (tail : Resolve (a.erase i) (insert i b) (insert j c) (d.erase j) k) :
    Resolve a b c d (k+1)

theorem routed (n : ℕ) (a b : Finset I) (c d : Finset J)
    (tot : a.card+c.card=b.card+d.card) (charge : a.card=b.card+n) :
    Resolve a b c d ((n+1)/2) := by
  induction n using Nat.strong_induction_on generalizing a b c d with
  | ind n ih =>
    by_cases zero : n=0
    · have hn : (n+1)/2=0 := by omega
      rw [hn]
      exact .done (by omega) (by omega)
    obtain ⟨i,ia,ib⟩ := Finset.exists_mem_notMem_of_card_lt_card (show b.card<a.card by omega)
    obtain ⟨j,jd,jc⟩ := Finset.exists_mem_notMem_of_card_lt_card (show c.card<d.card by omega)
    by_cases one : n=1
    · have hn : (n+1)/2=1 := by omega
      rw [hn]
      exact .half i j ia ib jc jd (by omega) (by omega)
    have hn : (n+1)/2=(n-2+1)/2+1 := by omega
    rw [hn]
    apply Resolve.swap i j ia ib jc jd (by omega)
    apply ih (n-2) (by omega)
    · rw [Finset.card_erase_of_mem ia,Finset.card_insert_of_notMem ib,
          Finset.card_insert_of_notMem jc,Finset.card_erase_of_mem jd]
      omega
    · rw [Finset.card_erase_of_mem ia,Finset.card_insert_of_notMem ib]
      omega

theorem route (a b : Finset I) (c d : Finset J)
    (tot : a.card+c.card=b.card+d.card) :
    Resolve a b c d ((gap a.card b.card+1)/2) ∨
    Resolve b a d c ((gap a.card b.card+1)/2) := by
  rcases le_total b.card a.card with h | h
  · exact Or.inl (routed _ _ _ _ _ tot (by unfold gap; omega))
  · exact Or.inr (routed _ _ _ _ _ tot.symm (by unfold gap; omega))

theorem cost {a b : Finset I} {c d : Finset J} (h : Resolve a b c d m) :
    (gap a.card b.card+1)/2 = m := by
  induction h with
  | done hl _ => unfold gap; omega
  | half _ _ _ _ _ _ hl _ => unfold gap; omega
  | swap _ _ ia ib _ _ more _ ih =>
    rw [Finset.card_erase_of_mem ia,Finset.card_insert_of_notMem ib] at ih
    unfold gap at *
    omega

-- Local equal-weight testing bra. The set removes duplicates on unchanged sides.
def bra (a b x : Finset I) : ℝ :=
  if x ∈ ({a,b} : Finset (Finset I)) then
    1 / √((({a,b} : Finset (Finset I)).card : ℝ)) else 0

theorem braNorm (a b : Finset I) :
    ∑ x ∈ ({a,b} : Finset (Finset I)), (bra a b x)^2 = 1 := by
  let s := ({a,b} : Finset (Finset I))
  have hp : 0 < (s.card : ℝ) := by
    have : 0 < s.card := Finset.card_pos.mpr ⟨a,by simp [s]⟩
    positivity
  calc
    _ = ∑ _x ∈ s, (1 / √(s.card : ℝ))^2 := by
      apply Finset.sum_congr rfl
      intro x hx
      rw [bra,ite_eq_left hx]
    _ = 1 := by
      rw [Finset.sum_const,nsmul_eq_mul,div_pow,Real.sq_sqrt hp.le,one_pow]
      exact mul_one_div_cancel hp.ne'

theorem braSupport {a b x : Finset I} (h : a.card=b.card) (nz : bra a b x ≠ 0) :
    x.card = a.card := by
  by_cases hx : x ∈ ({a,b} : Finset (Finset I))
  · simp only [Finset.mem_insert,Finset.mem_singleton] at hx
    rcases hx with rfl | rfl <;> omega
  exact (nz (ite_eq_right hx)).elim

theorem braPositive (a b : Finset I) : 0 < bra a b a ∧ 0 < bra a b b := by
  have hp : 0 < ({a,b} : Finset (Finset I)).card := Finset.card_pos.mpr ⟨a,by simp⟩
  constructor <;> unfold bra <;> rw [ite_eq_left (by simp)] <;> positivity

-- Pair amplitude of a selected branch. A half gate is followed by selecting 10.
-- Both words then have common left and common right charges.
inductive Overlap : Finset I → Finset I → Finset J → Finset J → ℕ → ℝ → Prop
| localTest {a b : Finset I} {c d : Finset J} (hl : a.card=b.card) (hr : c.card=d.card) :
    Overlap a b c d 0 (bra a b a * bra c d c * (bra a b b * bra c d d))
| split {a b : Finset I} {c d : Finset J} {w : ℝ} (i : I) (j : J)
    (ia : i∈a) (ib : i∉b) (jc : j∉c) (jd : j∈d)
    (test : Overlap a (insert i b) c (d.erase j) 0 w) :
    Overlap a b c d 1 (w/2)
| exchange {a b : Finset I} {c d : Finset J} {k : ℕ} {w : ℝ} (i : I) (j : J)
    (ia : i∈a) (ib : i∉b) (jc : j∉c) (jd : j∈d)
    (test : Overlap (a.erase i) (insert i b) (insert j c) (d.erase j) k w) :
    Overlap a b c d (k+1) w

theorem common {a b : Finset I} {c d : Finset J}
    (hl : a.card=b.card) (hr : c.card=d.card) :
    ∃ w, 0 < w ∧ Overlap a b c d 0 w := by
  obtain ⟨ha,hb⟩ := braPositive a b
  obtain ⟨hc,hd⟩ := braPositive c d
  exact ⟨_,mul_pos (mul_pos ha hc) (mul_pos hb hd),.localTest hl hr⟩

theorem witness {a b : Finset I} {c d : Finset J} (h : Resolve a b c d m) :
    ∃ w, 0 < w ∧ Overlap a b c d m w := by
  induction h with
  | done hl hr => exact common hl hr
  | @half a b c d i j ia ib jc jd hl hr =>
    have l : a.card=(insert i b).card := by rw [Finset.card_insert_of_notMem ib,hl]
    have r : c.card=(d.erase j).card := by rw [Finset.card_erase_of_mem jd,hr]; omega
    obtain ⟨w,wp,t⟩ := common l r
    exact ⟨w/2,by positivity,.split i j ia ib jc jd t⟩
  | swap i j ia ib jc jd _ _ ih =>
    obtain ⟨w,wp,t⟩ := ih
    exact ⟨w,wp,.exchange i j ia ib jc jd t⟩

theorem overlapBound {a b : Finset I} {c d : Finset J} {w : ℝ}
    (h : Overlap a b c d m w) :
    a.card+c.card=b.card+d.card ∧ gap a.card b.card ≤ 2*m := by
  induction h with
  | localTest hl hr => unfold gap; omega
  | split i j _ ib _ jd _ ih =>
    have pd := Finset.card_pos.mpr ⟨j,jd⟩
    rw [Finset.card_insert_of_notMem ib,Finset.card_erase_of_mem jd] at ih
    unfold gap at *
    omega
  | exchange i j ia ib jc jd _ ih =>
    have pd := Finset.card_pos.mpr ⟨j,jd⟩
    have pa := Finset.card_pos.mpr ⟨i,ia⟩
    rw [Finset.card_erase_of_mem ia,Finset.card_insert_of_notMem ib,
        Finset.card_insert_of_notMem jc,Finset.card_erase_of_mem jd] at ih
    unfold gap at *
    omega

theorem exactBudget (a b : Finset I) (c d : Finset J) (k : ℕ) :
    (∃ m ≤ k, ∃ w, 0 < w ∧ (Overlap a b c d m w ∨ Overlap b a d c m w)) ↔
    (a.card+c.card=b.card+d.card ∧ (gap a.card b.card+1)/2 ≤ k) := by
  constructor
  · rintro ⟨m,mk,w,_,h|h⟩ <;> have aux := overlapBound h <;> unfold gap at * <;> omega
  rintro ⟨tot,hk⟩
  refine ⟨_,hk,?_⟩
  rcases route a b c d tot with h | h
  · obtain ⟨w,wp,t⟩ := witness h
    exact ⟨w,wp,Or.inl t⟩
  · obtain ⟨w,wp,t⟩ := witness h
    exact ⟨w,wp,Or.inr t⟩
end Words

-- The real 10/01 gate preserves the Euclidean norm of the two amplitudes.
-- Applied to real and imaginary parts, this also gives complex norm preservation.
theorem halfNorm (u v : ℝ) :
    ((u+v)/√2)^2+((u-v)/√2)^2 = u^2+v^2 := by
  rw [div_pow,div_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  ring

theorem halfOverlap (u v : ℝ) (hu : u ≠ 0) (hv : v ≠ 0) :
    (u/√2)*(v/√2) = u*v/2 ∧ (u/√2)*(v/√2) ≠ 0 := by
  rw [div_mul_div_comm, ← sq, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  exact ⟨rfl,div_ne_zero (mul_ne_zero hu hv) (by norm_num)⟩

-- Count of allowed coefficients using displacement zero and both signs of d+1.
def window (l r k : ℕ) :=
  Nat.choose (2*l) l * Nat.choose (2*r) r +
    2*(∑ d ∈ Finset.range (2*k), Nat.choose (2*l) (l+d+1)*Nat.choose (2*r) (r+d+1))

theorem count : window 2 1 0 = 12 ∧ window 2 1 1 = 20 := by
  norm_num [window,Finset.sum_range_succ,Nat.choose]

-- The rest is scalar algebra conditional on the physical edge bounds.
theorem disk {p u v : ℝ} (p0 : 0 ≤ p) (p1 : p ≤ 1) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (a : u ≤ √p) (b : v ≤ √(1-p)) : u^2+v^2 ≤ 1 := by
  have h := (sq_le_sq₀ hu (Real.sqrt_nonneg _)).mpr a
  have e := (sq_le_sq₀ hv (Real.sqrt_nonneg _)).mpr b
  rw [Real.sq_sqrt p0] at h
  rw [Real.sq_sqrt (sub_nonneg.mpr p1)] at e
  linarith

theorem capacities {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) :
    (∃ p : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ u ≤ √p ∧ v ≤ √(1-p)) ↔ u^2+v^2 ≤ 1 := by
  constructor
  · rintro ⟨p,p0,p1,a,b⟩
    exact disk p0 p1 hu hv a b
  intro h
  have h1 : u^2 ≤ 1 := by linarith [sq_nonneg v]
  refine ⟨u^2,sq_nonneg _,h1,(Real.sqrt_sq hu).ge,?_⟩
  apply (sq_le_sq₀ hv (Real.sqrt_nonneg _)).mp
  rw [Real.sq_sqrt (sub_nonneg.mpr h1)]
  linarith

theorem symmetric {t : ℝ} (ht : 0 ≤ t) :
    (∃ p : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ t ≤ √p ∧ t ≤ √(1-p)) ↔ t ≤ 1 / √2 := by
  rw [capacities ht ht, ← sq_le_sq₀ ht (show (0:ℝ) ≤ 1 / √2 by positivity)]
  rw [div_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  constructor <;> intro h <;> linarith

theorem attained :
    ∃ p : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ 1 / √2 ≤ √p ∧ 1 / √2 ≤ √(1-p) :=
  (symmetric (by positivity : (0:ℝ) ≤ 1 / √2)).mpr le_rfl

-- On a three-level ladder an interior weight is counted for both neighbours.
theorem interior :
    ∃ a b c : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ a+b+c=1 ∧
      √(a+b) = 1 ∧ √(b+c) = 1 := by
  exact ⟨0,1,0,by norm_num⟩

theorem noPerfectPair :
    ¬ ∃ p : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ 1 ≤ √p ∧ 1 ≤ √(1-p) := by
  rw [capacities (by norm_num : (0:ℝ) ≤ 1) (by norm_num : (0:ℝ) ≤ 1)]
  norm_num

end
end Cut

#print axioms Cut.triangle
#print axioms Cut.localGate
#print axioms Cut.crossing
#print axioms Cut.adjoint
#print axioms Cut.compose
#print axioms Cut.addBranch
#print axioms Cut.scale
#print axioms Cut.widen
#print axioms Cut.branches
#print axioms Cut.readout
#print axioms Cut.instrument
#print axioms Cut.appendCharge
#print axioms Cut.pullback
#print axioms Cut.forbidden
#print axioms Cut.lower
#print axioms Cut.propagation
#print axioms Cut.cut
#print axioms Cut.routed
#print axioms Cut.route
#print axioms Cut.cost
#print axioms Cut.braNorm
#print axioms Cut.braSupport
#print axioms Cut.braPositive
#print axioms Cut.common
#print axioms Cut.witness
#print axioms Cut.overlapBound
#print axioms Cut.exactBudget
#print axioms Cut.halfNorm
#print axioms Cut.halfOverlap
#print axioms Cut.count
#print axioms Cut.disk
#print axioms Cut.capacities
#print axioms Cut.symmetric
#print axioms Cut.attained
#print axioms Cut.interior
#print axioms Cut.noPerfectPair
