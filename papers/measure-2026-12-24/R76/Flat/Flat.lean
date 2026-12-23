import Mathlib.Order.Preorder.Finite
import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Flat

variable {E G : Type} [PartialOrder E] [DecidableEq E] [Group G]

def Cut (x : Finset E) : Prop := ∀ a ∈ x, ∀ b, b ≤ a → b ∈ x

def Edge (x y : Finset E) : Prop := Cut x ∧ Cut y ∧ ∃ a ∈ y, y.erase a = x

theorem rank {x y : Finset E} (h : Edge x y) : y.card = x.card + 1 := by
  obtain ⟨_, _, a, ha, rfl⟩ := h
  exact (Finset.card_erase_add_one ha).symm

theorem meet {x y z : Finset E} (ex : Edge x z) (ey : Edge y z) (ne : x ≠ y) :
    ∃ w, Edge w x ∧ Edge w y := by
  obtain ⟨cx, _, a, ha, rfl⟩ := ex
  obtain ⟨cy, _, b, hb, rfl⟩ := ey
  have ab : a ≠ b := by rintro rfl; exact ne rfl
  have cw : Cut (z.erase a ∩ z.erase b) := by
    intro i hi j hj
    obtain ⟨u,v⟩ := Finset.mem_inter.mp hi
    exact Finset.mem_inter.mpr ⟨cx i u j hj,cy i v j hj⟩
  refine ⟨_, ⟨cw,cx,b,Finset.mem_erase.mpr ⟨ab.symm,hb⟩,?_⟩,
    ⟨cw,cy,a,Finset.mem_erase.mpr ⟨ab,ha⟩,?_⟩⟩
  · ext i
    simp only [Finset.mem_erase,Finset.mem_inter]
    tauto
  · ext i
    simp only [Finset.mem_erase,Finset.mem_inter]
    tauto

variable (u : Finset E → Finset E → G)

inductive Run : Finset E → G → Prop
  | start : Run ∅ 1
  | advance {x y : Finset E} {a : G} : Run x a → Edge x y → Run y (u x y * a)

theorem reach (x : Finset E) (hx : Cut x) : ∃ a, Run u x a := by
  induction x using Finset.strongInductionOn with
  | _ x ih =>
    by_cases h : x = ∅
    · subst x
      exact ⟨1,Run.start⟩
    obtain ⟨a,ha,maxa⟩ := Finset.exists_maximal (Finset.ne_empty_iff_nonempty.mp h)
    have hc : Cut (x.erase a) := by
      intro i hi j hj
      obtain ⟨ne,mem⟩ := Finset.mem_erase.mp hi
      refine Finset.mem_erase.mpr ⟨?_,hx i mem j hj⟩
      rintro rfl
      exact ne (le_antisymm (maxa mem hj) hj)
    obtain ⟨p,r⟩ := ih (x.erase a) (Finset.erase_ssubset ha) hc
    exact ⟨_, Run.advance r ⟨hc,hx,a,ha,rfl⟩⟩

structure Cost (G : Type) [Group G] where
  d : G → G → ℝ
  zero : ∀ a, d a a = 0
  sep : ∀ a b, d a b ≤ 0 → a = b
  symm : ∀ a b, d a b = d b a
  triangle : ∀ a b c, d a c ≤ d a b + d b c
  left : ∀ a b c, d (c*a) (c*b) = d a b
  right : ∀ a b c, d (a*c) (b*c) = d a b

variable (d : Cost G) (ε : ℝ)

def Local : Prop := ∀ w x y z : Finset E,
    Edge w x → Edge w y → Edge x z → Edge y z →
    d.d (u x z * u w x) (u y z * u w y) ≤ ε

theorem bringLast (pos : 0 ≤ ε) (h : Local u d ε) {z : Finset E} {q : G} (rq : Run u z q) :
    ∀ {y : Finset E}, Edge y z →
      ∃ p, Run u y p ∧ d.d q (u y z * p) ≤ y.card * ε := by
  induction rq with
  | start =>
    intro y e
    have a := rank e
    simp at a
  | @advance x z b rb ex ih =>
    intro y ey
    by_cases eq : x = y
    · subst y
      exact ⟨b,rb, by rw [d.zero]; exact mul_nonneg (Nat.cast_nonneg _) pos⟩
    obtain ⟨w,wx,wy⟩ := meet ex ey eq
    obtain ⟨a,ra,bound⟩ := ih wx
    refine ⟨_,Run.advance ra wy,?_⟩
    apply le_trans (d.triangle _ (u x z * (u w x * a)) _)
    rw [d.left,← mul_assoc,← mul_assoc,d.right,rank wy,Nat.cast_add,Nat.cast_one]
    linarith [h w x y z wx wy ex ey]

theorem pathBound (pos : 0 ≤ ε) (h : Local u d ε) {x : Finset E} {p : G} (rp : Run u x p) :
    ∀ {q}, Run u x q → 2 * d.d p q ≤ (x.card : ℝ) * (x.card - 1 : ℝ) * ε := by
  induction rp with
  | start =>
    intro q rq
    cases rq with
    | start => simp [d.zero]
    | advance _ e => have a := rank e; simp at a
  | @advance x z a _ ex ih =>
    intro q rq
    obtain ⟨b,rb,hb⟩ := bringLast u d ε pos h rq ex
    have h₁ := d.triangle (u x z * a) (u x z * b) q
    rw [d.left,d.symm (u x z * b) q] at h₁
    rw [rank ex,Nat.cast_add,Nat.cast_one]
    linarith [ih rb]

theorem frame (h : Local u d 0) :
    ∃ V : Finset E → G, ∀ x y, Edge x y → u x y * V x = V y := by
  classical
  let V (x : Finset E) := if hx : Cut x then (reach u x hx).choose else 1
  have run (x : Finset E) (hx : Cut x) : Run u x (V x) := by
    dsimp [V]
    simp only [hx, ↓reduceDIte]
    exact (reach u x hx).choose_spec
  refine ⟨V,?_⟩
  intro x y e
  have b := pathBound u d 0 le_rfl h (Run.advance (run x e.1) e) (run y e.2.1)
  apply d.sep
  linarith

theorem equivalence : Local u d 0 ↔
    ∃ V : Finset E → G, ∀ x y, Edge x y → u x y * V x = V y := by
  refine ⟨frame u d,?_⟩
  rintro ⟨V,f⟩ w x y z wx wy xz yz
  rw [← d.right _ _ (V w),mul_assoc,mul_assoc,f w x wx,f w y wy,f x z xz,f y z yz,d.zero]


inductive Travel (s : Finset E) : Finset E → G → Prop
  | stay : Travel s s 1
  | forward {x y : Finset E} {a : G} :
      Travel s x a → Edge x y → Travel s y (u x y * a)
  | back {x y : Finset E} {a : G} :
      Travel s y a → Edge x y → Travel s x ((u x y)⁻¹ * a)

theorem transport {V : Finset E → G} (f : ∀ x y, Edge x y → u x y * V x = V y)
    {x y : Finset E} {a : G} (r : Travel u x y a) : a * V x = V y := by
  induction r with
  | stay => rw [one_mul]
  | forward _ e ih => rw [mul_assoc,ih,f _ _ e]
  | back _ e ih => rw [mul_assoc,ih,← f _ _ e,inv_mul_cancel_left]

theorem allRoutes (h : Local u d 0) {x y : Finset E} {a b : G}
    (ra : Travel u x y a) (rb : Travel u x y b) : a = b := by
  obtain ⟨V,f⟩ := frame u d h
  exact mul_right_cancel ((transport u f ra).trans (transport u f rb).symm)

theorem loopCriterion : Local u d 0 ↔
    ∀ x a, Travel u x x a → a = 1 := by
  constructor
  · intro h x a r
    exact allRoutes u d h r Travel.stay
  · intro h w x y z wx wy xz yz
    have r := h _ _ (Travel.back (Travel.back
      (Travel.forward (Travel.forward Travel.stay wx) xz) yz) wy)
    rw [mul_one,inv_mul_eq_iff_eq_mul,mul_one,inv_mul_eq_iff_eq_mul] at r
    rw [r,d.zero]

theorem contour (a b : G) : a⁻¹ * b = 1 ↔ b = a := by
  rw [inv_mul_eq_iff_eq_mul,mul_one]

theorem fourthGap (weight dim overlap gap : ℝ) (sq : gap = 2 * dim - 2 * overlap) :
    8 * weight * dim - 8 * weight * overlap = 4 * weight * gap := by
  rw [sq]
  ring

theorem localLoss (a b c : ℝ) :
    (a+b)^2 / 4 - (a^2 + b^2 + 2*a*b*c) / 4 = a*b*(2-2*c)/4 := by ring

theorem detect (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : c < 1) :
    (a^2 + b^2 + 2*a*b*c) / 4 < (a+b)^2 / 4 := by
  apply sub_pos.mp
  rw [localLoss]
  exact div_pos (mul_pos (mul_pos ha hb) (by linarith)) (by norm_num)

theorem phaseRecovery (v q : ℝ) :
    (2+2*v)/4 - (2-2*v)/4 = v ∧ (2+2*q)/4 - (2-2*q)/4 = q := by
  constructor <;> ring


theorem strictTrace {S : Type} (s : Finset S) (w r : S → ℝ)
    (pw : ∀ i ∈ s, 0 < w i) (nn : ∀ i ∈ s, 0 ≤ r i) :
    (∑ i ∈ s, 4*w i*r i) = 0 ↔ ∀ i ∈ s, r i = 0 := by
  have nonneg : ∀ i ∈ s, 0 ≤ 4*w i*r i := fun i hi =>
    mul_nonneg (mul_pos (by norm_num) (pw i hi)).le (nn i hi)
  rw [Finset.sum_eq_zero_iff_of_nonneg nonneg]
  constructor
  · intro h i hi
    exact (mul_eq_zero.mp (h i hi)).resolve_left (mul_pos (by norm_num) (pw i hi)).ne'
  · intro h i hi
    rw [h i hi, mul_zero]

theorem twoRates (a b α : ℝ) (h : a^2+b^2=4) (k : a^2-b^2=4*α) :
    a^2=2+2*α ∧ b^2=2-2*α := by constructor <;> linarith

theorem stableRead (u v p q k : ℝ)
    (ha : k*(u-v) ≤ p-q) (hb : k*(u+v) ≤ p+q)
    (h : 0 ≤ k*(u-v)) (nn : 0 ≤ k*(u+v)) :
    k^2/8 * ((2*u^2-1)-(2*v^2-1)) ≤ p^2/4-q^2/4 := by
  have hf := mul_le_mul ha hb (by linarith) (by linarith)
  linarith

theorem errorRadius (x y p q m r : ℝ) (pm : 0 < m)
    (mon : m * |x-y| ≤ |p-q|) (err : |p-q| ≤ r) :
    |x-y| ≤ r/m := by
  rw [le_div_iff₀ pm,mul_comm]
  exact mon.trans err

#print axioms rank
#print axioms meet
#print axioms reach
#print axioms bringLast
#print axioms pathBound
#print axioms frame
#print axioms equivalence
#print axioms transport
#print axioms allRoutes
#print axioms loopCriterion
#print axioms contour
#print axioms fourthGap
#print axioms localLoss
#print axioms detect
#print axioms phaseRecovery
#print axioms strictTrace
#print axioms twoRates
#print axioms stableRead
#print axioms errorRadius

end Flat
