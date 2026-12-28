import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R334. Three-message construction for two questions. A branch selects one
of four edges 01, 02, 13, 23. The endpoints share a message. The two
remaining rows each have their own message. Coordinates are N, O, C.
The parameter ranges and the binary score are supplied by the application.
-/

namespace Merge334
noncomputable section

abbrev Vec := ℝ × ℝ × ℝ

def total (x : Vec) : ℝ := x.1 + x.2.1 + x.2.2

def Reserve (x : Vec) (t : ℝ) : Prop :=
  0 ≤ x.1 ∧ 0 ≤ x.2.1 ∧ 0 ≤ x.2.2 ∧ total x = t

/-- Componentwise domination and the total incident branch probability. -/
def Fits (x y p : Vec) : Prop :=
  x.1 + y.1 ≤ p.1 ∧ x.2.1 + y.2.1 ≤ p.2.1 ∧ x.2.2 + y.2.2 ≤ p.2.2 ∧
  total x + total y ≤ 1

def cycleOK (a b : ℝ) (e01 e02 e13 e23 p0 p1 p2 p3 : Vec) : Prop :=
  0 ≤ a ∧ 0 ≤ b ∧ 2*a + 2*b = 1 ∧
  Reserve e01 a ∧ Reserve e02 a ∧ Reserve e13 b ∧ Reserve e23 b ∧
  Fits e01 e02 p0 ∧ Fits e01 e13 p1 ∧ Fits e02 e23 p2 ∧ Fits e13 e23 p3

/-- Each row has exactly enough mass left for its private messages. -/
theorem remainder {x y p : Vec} (h : Fits x y p) (hp : total p = 1) :
    Reserve (p.1-x.1-y.1, p.2.1-x.2.1-y.2.1, p.2.2-x.2.2-y.2.2)
      (1-total x-total y) := by
  obtain ⟨hn,ho,hc,_⟩ := h
  simp only [Reserve,total] at *
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem exchange {x y p : Vec} (h : Fits x y p) : Fits y x p := by
  obtain ⟨hn,ho,hc,ht⟩ := h
  exact ⟨(add_comm _ _).trans_le hn, (add_comm _ _).trans_le ho,
    (add_comm _ _).trans_le hc, (add_comm _ _).trans_le ht⟩

/-- Question B exchanges rows 1 and 2. Both swaps preserve branch weights. -/
theorem swap {a b : ℝ} {e01 e02 e13 e23 p0 p1 p2 p3 : Vec}
    (h : cycleOK a b e01 e02 e13 e23 p0 p1 p2 p3) :
    cycleOK a b e02 e01 e23 e13 p0 p2 p1 p3 := by
  obtain ⟨ha,hb,ht,h01,h02,h13,h23,h0,h1,h2,h3⟩ := h
  exact ⟨ha,hb,ht,h02,h01,h23,h13,exchange h0,h2,h1,exchange h3⟩

/-- The mass left on C when the first two coordinates have been filled. -/
theorem leftover (a u r : ℝ) (hr : 0 ≤ r) :
    a - min a u - min r (a-min a u) = max 0 (a-u-r) := by
  rcases le_total a u with hu | hu
  · rw [min_eq_left hu, sub_self, min_eq_right hr, sub_self, max_eq_left (by linarith)]
  · rw [min_eq_right hu]
    rcases le_total r (a-u) with h | h
    · rw [min_eq_left h,max_eq_right (by linarith)]
    · rw [min_eq_right h,sub_self,max_eq_left (by linarith)]

/-- For these chosen branch sizes the C budget in row 2 is exactly
where the binary threshold enters. -/
theorem rowTwo {u v w r z : ℝ} (hr : 0 ≤ r) (hrw : r+w ≤ 1) :
    let a := 1/2 - (v+1-z)
    let m := min a u
    let j := min r (a-m)
    a-m-j ≤ 1-w-r ↔ (2-u-v+w+z)/4 ≤ 7/8 := by
  intro a m j
  have he : a-m-j = max 0 (a-u-r) := leftover a u r hr
  rw [he, max_le_iff]
  unfold a
  constructor
  · rintro ⟨_,h⟩
    linarith
  · intro h
    constructor <;> linarith

/-- The inequality w ≤ 1 already follows from r ≥ 0 and r+w ≤ 1. -/
theorem construction {u o v w r z : ℝ}
    (hu : 0 ≤ u) (hu' : u ≤ 1/3)
    (ho : 0 ≤ o) (hov : o ≤ v) (hv : v ≤ 1/512)
    (hr : 0 ≤ r) (hro : r ≤ o)
    (hw : 1/2 ≤ w) (hrw : r+w ≤ 1)
    (hz : 3/5 ≤ z) (hz' : z ≤ 1)
    (hs : (2-u-v+w+z)/4 ≤ 7/8) :
    let b := v+1-z
    let a := 1/2-b
    let m := min a u
    let j := min r (a-m)
    cycleOK a b (0,0,a) (m,j,a-m-j) (v,(1-z)/2,(1-z)/2) (b,0,0)
      (u,o,1-u-o) (v,(1-v)/2,(1-v)/2) (w,r,1-w-r) (z,(1-z)/2,(1-z)/2) := by
  intro b a m j
  have hb : 0 ≤ b := by unfold b; linarith
  have ha : 0 ≤ a := by unfold a b; linarith
  have hab : a + b = 1/2 := by unfold a; ring
  have hvb : v ≤ b := by unfold b; linarith
  have hbz : v+b ≤ z := by unfold b; linarith
  have hzv : b = v+1-z := rfl
  have hm : 0 ≤ m := le_min ha hu
  have hma : m ≤ a := min_le_left _ _
  have hmu : m ≤ u := min_le_right _ _
  have hj : 0 ≤ j := le_min hr (sub_nonneg.mpr hma)
  have hjr : j ≤ r := min_le_left _ _
  have hjm : j ≤ a-m := min_le_right _ _
  have h0c : a+(a-m-j) ≤ 1-u-o := by
    rcases le_total a u with h | h
    · have hma' : m = a := min_eq_left h
      linarith
    · have hmu' : m = u := min_eq_right h
      linarith
  have h2c : a-m-j ≤ 1-w-r := (rowTwo (u:=u) (v:=v) (z:=z) hr hrw).mpr hs
  refine ⟨ha,hb,by linarith,?_,?_,?_,?_,?_,?_,?_,?_⟩
  all_goals simp only [Reserve,Fits,total]
  all_goals refine ⟨?_,?_,?_,?_⟩ <;> linarith

end

#print axioms remainder
#print axioms exchange
#print axioms swap
#print axioms leftover
#print axioms rowTwo
#print axioms construction

end Merge334
