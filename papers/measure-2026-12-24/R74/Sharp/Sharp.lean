import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Sharp
open Finset

theorem slopeRatio (j m g : ℂ) :
    g^2*(j-1)*(2*m-(j-1)) - g^2*(j+1)*(2*m-(j+1)) = 4*g^2*(j-m) := by ring

theorem differentSlopes {i j m g : ℂ} (hg : g ≠ 0)
    (h : 4*g^2*(i-m) = 4*g^2*(j-m)) : i=j := by
  have h4 : (4:ℂ) ≠ 0 := by norm_num
  exact sub_left_inj.mp (mul_left_cancel₀ (mul_ne_zero h4 (pow_ne_zero 2 hg)) h)

theorem isolate {ι : Type} (s : Finset ι) (a : ι → ℂ) (ha : Function.Injective a)
    (c : ι → ℂ) (mom : ∀ n : ℕ, ∑ i ∈ s, a i ^ n * c i = 0) :
    ∀ i ∈ s, c i = 0 := by
  classical
  induction s using Finset.induction_on generalizing c with
  | empty => simp
  | @insert b t hb ih =>
    have hm : ∀ n : ℕ, ∑ i ∈ t, a i ^ n * ((a i - a b) * c i) = 0 := by
      intro n
      have h1 := mom (n+1)
      have h0 := mom n
      rw [sum_insert hb] at h1 h0
      calc
        _ = ∑ i ∈ t, (a i ^ (n+1) * c i - a b * (a i^n * c i)) := by
          apply sum_congr rfl
          intros
          ring
        _ = 0 := by
          rw [sum_sub_distrib, ← mul_sum]
          rw [pow_succ] at h1
          linear_combination h1 - a b * h0
    have ht : ∀ i ∈ t, c i = 0 := by
      intro i hi
      have hne : i ≠ b := by intro h; exact hb (h ▸ hi)
      exact (mul_eq_zero.mp (ih _ hm i hi)).resolve_left (sub_ne_zero.mpr (ha.ne hne))
    intro i hi
    rcases mem_insert.mp hi with rfl|hit
    · have h := mom 0
      rw [sum_insert hb, sum_eq_zero (fun j hj => by rw [ht j hj, mul_zero])] at h
      simpa using h
    · exact ht _ hit

structure Chain (C : Type) where
  bit : C → ℕ → Bool
  unique : Function.Injective bit
  bar : C → C
  opposite : ∀ x i, bit (bar x) i = !(bit x i)
  turn : ℕ → C → C
  twice : ∀ i x, turn i (turn i x) = x
  exchange : ∀ i x, turn i (bar x) = bar (turn i x)
  mix : ℕ → C → Bool
  patternEq : ∀ i x, mix i x = (bit x i != bit x (i+1))
  same : ∀ i x, mix i (turn i x) = mix i x
  order : C → ℕ
  root : C
  step : ∀ x, x = root ∨ ∃ i, mix i x = true ∧ order (turn i x) < order x

variable {C : Type} (c : Chain C)

theorem maskStep (a b d e : Bool) (h : (a != d) = (b != e)) :
    (a == b) = (d == e) := by
  cases a <;> cases b <;> cases d <;> cases e <;> simp_all

theorem maskDetermines (x y : C) (h : ∀ i, c.mix i x = c.mix i y) :
    y = x ∨ y = c.bar x := by
  have hh (n : ℕ) : (c.bit x n == c.bit y n) = (c.bit x 0 == c.bit y 0) := by
    induction n with
    | zero => rfl
    | succ i ih =>
      have t := h i
      rw [c.patternEq, c.patternEq] at t
      exact (maskStep _ _ _ _ t).symm.trans ih
  by_cases hz : c.bit x 0 = c.bit y 0
  · left
    apply c.unique
    funext i
    exact (beq_iff_eq.mp (by simpa [hz] using hh i : (c.bit x i == c.bit y i) = true)).symm
  · right
    apply c.unique
    funext i
    rw [c.opposite]
    have hi := hh i
    have hne : c.bit x i ≠ c.bit y i := by
      intro eq
      rw [eq, beq_self_eq_true] at hi
      exact hz (beq_iff_eq.mp hi.symm)
    revert hne
    cases c.bit x i <;> cases c.bit y i <;> simp

theorem oppositeMix (x : C) (i : ℕ) : c.mix i (c.bar x) = c.mix i x := by
  rw [c.patternEq,c.patternEq,c.opposite,c.opposite]
  cases c.bit x i <;> cases c.bit x (i+1) <;> rfl

def Balanced (A : C → C → ℂ) : Prop :=
  ∀ i x y, (if c.mix i x then A (c.turn i x) y else 0) =
           (if c.mix i y then A x (c.turn i y) else 0)

theorem support {A : C → C → ℂ} (h : Balanced c A) (x y : C) (nz : A x y ≠ 0) :
    y=x ∨ y=c.bar x := by
  apply maskDetermines c
  intro i
  have l := h i (c.turn i x) y
  have r := h i x (c.turn i y)
  rw [c.same,c.twice] at l r
  cases hx : c.mix i x <;> cases hy : c.mix i y <;> simp_all

theorem onOrbit (f : C → ℂ) (move : ∀ i x, c.mix i x = true → f (c.turn i x) = f x)
    (x : C) : f x = f c.root := by
  suffices ∀ n : ℕ, ∀ y, c.order y < n → f y = f c.root from
    this (c.order x+1) x (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero => intro y hy; exact (Nat.not_lt_zero _ hy).elim
  | succ n ih =>
    intro y hy
    rcases c.step y with eq|⟨i,hi,lt⟩
    · rw [eq]
    · exact (move i _ hi).symm.trans (ih _ (lt_of_lt_of_le lt (Nat.le_of_lt_succ hy)))

theorem diagonal {A : C → C → ℂ} (h : Balanced c A) (x : C) :
    A x x = A c.root c.root := by
  apply onOrbit c (fun z => A z z) _ x
  intro i y hy
  have t := h i y (c.turn i y)
  simpa [c.same,hy,c.twice] using t

theorem complement {A : C → C → ℂ} (h : Balanced c A) (x : C) :
    A x (c.bar x) = A c.root (c.bar c.root) := by
  apply onOrbit c (fun z => A z (c.bar z)) _ x
  intro i y hy
  have t := h i y (c.turn i (c.bar y))
  rw [c.same, oppositeMix, c.twice, c.exchange,hy] at t
  simpa using t

theorem noFixedBar (x : C) : c.bar x ≠ x := by
  intro h
  have t := c.opposite x 0
  rw [h] at t
  revert t
  cases c.bit x 0 <;> simp

theorem classify [DecidableEq C] {A : C → C → ℂ} (h : Balanced c A) :
    ∃ a b : ℂ, ∀ x y, A x y = (if y=x then a else 0) + (if y=c.bar x then b else 0) := by
  refine ⟨A c.root c.root,A c.root (c.bar c.root),?_⟩
  intro x y
  by_cases h1 : y=x
  · subst y
    simpa [(noFixedBar c x).symm] using diagonal c h x
  by_cases h2 : y=c.bar x
  · subst y
    simpa [h1] using complement c h x
  have z : A x y = 0 := by
    by_contra nz
    exact (support c h x y nz).elim h1 h2
  simp [h1,h2,z]

theorem sharpPairLoss (m g : ℝ) : (m*g)^2 + (m*g)^2 = 2*m^2*g^2 := by ring

def defect (A : C → C → ℂ) (x y : C) (i : ℕ) : ℂ :=
    (if c.mix i x then A (c.turn i x) y else 0) -
    (if c.mix i y then A x (c.turn i y) else 0)

theorem fromMoments [DecidableEq C] (A : C → C → ℂ)
    (mom : ∀ i x y, c.mix i x = true ∨ c.mix i y = true →
       ∃ (s : Finset ℕ) (a g : ℕ → ℂ), i ∈ s ∧ Function.Injective a ∧ g i ≠ 0 ∧
         ∀ n : ℕ, ∑ j ∈ s, a j ^ n * (g j * defect c A x y j) = 0) :
    ∃ a b : ℂ, ∀ x y, A x y = (if y=x then a else 0) + (if y=c.bar x then b else 0) := by
  apply classify c
  intro i x y
  by_cases act : c.mix i x = true ∨ c.mix i y = true
  · obtain ⟨s,a,g,hi,ha,hg,h⟩ := mom i x y act
    have dz := (mul_eq_zero.mp (isolate s a ha _ h i hi)).resolve_left hg
    exact sub_eq_zero.mp dz
  · exact (by simp [show c.mix i x ≠ true from fun h => act (.inl h),show c.mix i y ≠ true from fun h => act (.inr h)])

theorem pairCeiling (a b : ℝ) (hb : -a ≤ b) (ha : b ≤ a) :
    0 ≤ a + b ∧ a + b ≤ 2*a ∧ 0 ≤ a - b ∧ a - b ≤ 2*a := by
  constructor
  · linarith
  exact ⟨by linarith, by linarith, by linarith⟩

theorem frequencyGap (a b c d : ℝ)
    (h : 1/36 ≤ (a^2-b^2)-(c^2-d^2))
    (ha : 0 ≤ a+b) (hb : a+b ≤ 2) (hc : 0 ≤ c+d) (hd : c+d ≤ 2) :
    1/144 ≤ a-b ∨ 1/144 ≤ d-c := by
  by_cases hab : 1/144 ≤ a-b
  · exact Or.inl hab
  right
  by_contra hdc
  have hbad := And.intro (lt_of_not_ge hab) (lt_of_not_ge hdc)
  have t : a^2-b^2 < 1/72 := by
    by_cases he : a+b = 0
    · nlinarith
    nlinarith [mul_lt_mul_of_pos_right hbad.1 (lt_of_le_of_ne ha (Ne.symm he))]
  by_cases he : c+d = 0
  · nlinarith
  nlinarith [mul_lt_mul_of_pos_right hbad.2 (lt_of_le_of_ne hc (Ne.symm he))]

theorem twoFilters (e u v w : ℝ) (he : 0 ≤ e) (h : u ≤ 2*e)
    (f : v ≤ 2*u+4*680*3*e) (g : w ≤ 2*v+4*680*6*e) :
    (4*191+3*192*191/2)*(7*w)/2 ≤ 7000000000*e := by linarith

theorem rankFloor (r d e : ℝ) (hd : 0 < d) (he : e ≤ 1/1000000000000)
    (h : 1-r*2/d ≤ 7000000000*e) : (993/1000)*d/2 ≤ r := by
  have hv : 993/1000 ≤ r*2/d := by linarith
  linarith [(le_div_iff₀ hd).mp hv]
theorem cutLaw [Fintype C] [DecidableEq C] (A : C → C → ℂ)
    (mom : ∀ i x y, c.mix i x = true ∨ c.mix i y = true →
       ∃ (s : Finset ℕ) (a g : ℕ → ℂ), i ∈ s ∧ Function.Injective a ∧ g i ≠ 0 ∧
         ∀ n : ℕ, ∑ j ∈ s, a j ^ n * (g j * defect c A x y j) = 0)
    (tr : ∑ x, A x x = 1) (S : Finset C) :
    (Fintype.card C : ℂ) * (∑ x ∈ S, A x x) = (S.card : ℂ) ∧
    ∀ x : C, A x x ≠ 0 := by
  obtain ⟨a,b,form⟩ := fromMoments c A mom
  have diag (x : C) : A x x = a := by simpa [(noFixedBar c x).symm] using form x x
  have unit : (Fintype.card C : ℂ) * a = 1 := by simpa [diag] using tr
  constructor
  · calc
      _ = (S.card : ℂ) * ((Fintype.card C : ℂ)*a) := by
        simp only [diag,sum_const,nsmul_eq_mul]
        ring
      _ = _ := by rw [unit,mul_one]
  · intro x hx
    rw [diag] at hx
    rw [hx,mul_zero] at unit
    exact zero_ne_one unit

#print axioms slopeRatio
#print axioms differentSlopes
#print axioms isolate
#print axioms maskStep
#print axioms maskDetermines
#print axioms oppositeMix
#print axioms support
#print axioms onOrbit
#print axioms diagonal
#print axioms complement
#print axioms noFixedBar
#print axioms classify
#print axioms sharpPairLoss
#print axioms fromMoments
#print axioms pairCeiling
#print axioms frequencyGap
#print axioms twoFilters
#print axioms rankFloor
#print axioms cutLaw
end Sharp
