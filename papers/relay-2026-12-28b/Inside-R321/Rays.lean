import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! A response invariant built from three quadratic readings on each of four modes. -/
namespace Rays321
noncomputable section

abbrev Row := ℝ × ℝ
abbrev Data := ℝ × ℝ × ℝ

def read (g : ℝ) (x : Row) : Data :=
  (g*x.1^2, g*x.2^2, g*(x.1+x.2)^2)

def cross (d : Data) : ℝ := (d.2.2 - d.1 - d.2.1)/2
def pair (d e : Data) : ℝ :=
  d.1 * e.2.1 + d.2.1 * e.1 - 2 * cross d * cross e
def wedge (x y : Row) : ℝ := x.1*y.2 - x.2*y.1
def blend (x y : Row) (k : ℝ) : Row := (x.1+k*y.1,x.2+k*y.2)
def witness (a b c d : Data) : ℝ := pair a d * pair b c / (pair a c * pair b d)

theorem recover_cross (g : ℝ) (x : Row) : cross (read g x) = g*x.1*x.2 := by
  simp [read,cross]
  ring

theorem pair_wedge (g h : ℝ) (x y : Row) :
    pair (read g x) (read h y) = g*h*(wedge x y)^2 := by
  unfold pair
  rw [recover_cross, recover_cross]
  simp only [read,wedge]
  ring

theorem left_blend (x y : Row) (k : ℝ) :
    wedge x (blend x y k) = k*wedge x y := by
  simp only [wedge,blend]
  ring

theorem right_blend (x y : Row) (k : ℝ) :
    wedge y (blend x y k) = -wedge x y := by
  simp only [wedge,blend]
  ring

theorem four_readings (x y : Row) (k a b c d : ℝ)
    (hx : wedge x y ≠ 0) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    witness (read a x) (read b y) (read c (blend x y 1)) (read d (blend x y k)) = k^2 := by
  unfold witness
  simp only [pair_wedge,left_blend,right_blend]
  field_simp

theorem common_frame (x y : Row) (a b c d : ℝ)
    (hx : wedge x y ≠ 0) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    witness (read a x) (read b y) (read c (blend x y 1)) (read d (blend x y 2)) = 4 := by
  rw [four_readings x y 2 a b c d hx ha hb hc hd]
  norm_num

theorem discrepancy (x y : Row) (a b c d s : ℝ)
    (hx : wedge x y ≠ 0) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hh : s^2 < 1) :
    witness (read a x) (read b y) (read c (blend x y 1))
      (read d (blend x y (2*s))) < 4 := by
  rw [four_readings x y (2*s) a b c d hx ha hb hc hd]
  nlinarith

theorem raw_gap (x y : Row) (a b c d s : ℝ) :
    4 * (pair (read a x) (read c (blend x y 1)) *
         pair (read b y) (read d (blend x y (2*s)))) -
        pair (read a x) (read d (blend x y (2*s))) *
         pair (read b y) (read c (blend x y 1)) =
        4 * a*b*c*d*(wedge x y)^4*(1-s^2) := by
  simp only [pair_wedge,left_blend,right_blend]
  ring

theorem separated_intervals (r s e : ℝ) (he : 0 ≤ e) (he' : e < 1)
    (hs : s*(1+e)^4 < r*(1-e)^4) :
    s * ((1+e)/(1-e))^2 < r * ((1-e)/(1+e))^2 := by
  have h₁ : 0 < 1+e := by linarith
  have h₂ : 0 < 1-e := by linarith
  rw [div_pow, div_pow, ← mul_div_assoc, ← mul_div_assoc]
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  linarith only [hs]

theorem three_four_check : (3:ℝ)*(1+3/100)^4 < 4*(1-3/100)^4 := by
  norm_num

open Polynomial

/-- Even the freedom to choose an unobserved sign at each sample
does not allow all these tests to pass. -/
theorem signed_tests (p : Polynomial ℝ) (s : Finset ℝ)
    (hp : p ≠ 0) (hone : p.eval 1 = 0)
    (hx : ∀ x ∈ s, 0 < x ∧ x < 1) (hd : p.natDegree ≤ s.card) :
    ∃ x ∈ s, p.eval x ≠ 0 ∧ p.eval (-x) ≠ 0 := by
  classical
  by_contra! no
  let g : ℝ → ℝ := fun x => if p.eval x = 0 then x else -x
  have hg (x : ℝ) (h : x ∈ s) : p.eval (g x) = 0 := by
    unfold g
    split
    · assumption
    · exact no x h (by assumption)
  have hi : Set.InjOn g ↑s := by
    intro x hx' y hy' e
    have a := (hx x hx').1
    have b := (hx y hy').1
    unfold g at e
    split_ifs at e <;> linarith
  have hn : (1:ℝ) ∉ s.image g := by
    intro h
    obtain ⟨x,hm,he⟩ := Finset.mem_image.mp h
    have h₁ := (hx x hm).1
    have h₂ := (hx x hm).2
    unfold g at he
    split_ifs at he <;> linarith
  apply hp
  apply Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero' p (insert 1 (s.image g))
  · intro x hm
    rcases Finset.mem_insert.mp hm with he|he
    · rw [he]
      exact hone
    · obtain ⟨y,hy,rfl⟩ := Finset.mem_image.mp he
      exact hg y hy
  · rw [Finset.card_insert_of_notMem hn, Finset.card_image_of_injOn hi]
    exact Nat.lt_succ_of_le hd

end

#print axioms recover_cross
#print axioms pair_wedge
#print axioms left_blend
#print axioms right_blend
#print axioms four_readings
#print axioms common_frame
#print axioms discrepancy
#print axioms raw_gap
#print axioms separated_intervals
#print axioms three_four_check
#print axioms signed_tests

end Rays321
