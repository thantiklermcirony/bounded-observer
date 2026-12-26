import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Card

namespace Window
open Finset
noncomputable section

def read (x y : ℝ) : ℝ := (1+x) / (y^2 + (1+x)^2)

theorem best {x y : ℝ} (hx : 0 ≤ x) : read x y ≤ (1+x)⁻¹ := by
  have u : 0 < 1+x := by linarith
  rw [read, inv_eq_one_div, div_le_div_iff₀ (add_pos_of_nonneg_of_pos
    (sq_nonneg y) (pow_pos u 2)) u]
  nlinarith [sq_nonneg y]

theorem tuned {x : ℝ} (hx : 0 ≤ x) : read x 0 = (1+x)⁻¹ := by
  have h : 0 < 1+x := by linarith
  rw [read, zero_pow (by decide : 2 ≠ 0), zero_add, inv_eq_one_div]
  field_simp

theorem cap {x y p : ℝ} (hx : 0 ≤ x) (hr : p ≤ read x y) :
    p*x ≤ 1-p := by
  have d : 0 < 1+x := by linarith
  have h := hr.trans (best hx)
  rw [inv_eq_one_div, le_div_iff₀ d] at h
  linarith

theorem tile {x y p w h : ℝ} (hx : 0 ≤ x) (hp : 0 < p)
    (hr : p ≤ read x y) (hh : 0 ≤ h) (hw : w ≤ h*x) :
    p*w ≤ h*(1-p) := by
  refine (mul_le_mul_of_nonneg_left hw hp.le).trans ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (cap hx hr) hh

theorem grid {n : ℕ} (w x y : Fin n → ℝ) {p h m : ℝ} (hp : 0 < p)
    (hh : 0 ≤ h) (cover : m ≤ ∑ i, w i) (hx : ∀ i, 0 ≤ x i)
    (localMass : ∀ i, w i ≤ h*x i) (hit : ∀ i, p ≤ read (x i) (y i)) :
    p*m ≤ (n:ℝ)* (h*(1-p)) := by
  have t := (mul_le_mul_of_nonneg_left cover hp.le)
  rw [mul_sum] at t
  have b := t.trans (sum_le_sum (fun i _ => tile (hx i) hp (hit i) hh (localMass i)))
  simpa only [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] using b

def Sweep (p W m : ℝ) : Prop :=
  0 < p ∧ ∀ n : ℕ, 0 < n → ∃ w x y : Fin n → ℝ,
    m ≤ ∑ i, w i ∧ (∀ i, 0 ≤ x i) ∧
    (∀ i, w i ≤ (2*(W/(2*n))^2)*x i) ∧ (∀ i, p ≤ read (x i) (y i))

theorem finite {p W m : ℝ} (s : Sweep p W m) (n : ℕ) (hn : 0 < n) :
    (n:ℝ)*(p*m) ≤ W^2*(1-p)/2 := by
  obtain ⟨w,x,y,c,h,u,v⟩ := s.2 n hn
  have b := grid w x y s.1 (mul_nonneg (by linarith : (0:ℝ) ≤ 2)
    (sq_nonneg (W/(2*(n:ℝ))))) c h u v
  have pos : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  refine (mul_le_mul_of_nonneg_left b pos.le).trans_eq ?_
  field_simp

theorem vanishes {p W m : ℝ} (s : Sweep p W m) : m ≤ 0 := by
  by_contra! bad
  have pm := mul_pos s.1 bad
  obtain ⟨n,hn⟩ := exists_nat_gt (W^2*(1-p)/2/(p*m))
  have bigger := (div_lt_iff₀ pm).mp hn
  have up := finite s (n+1) (Nat.succ_pos n)
  rw [Nat.cast_add,Nat.cast_one] at up
  linarith only [bigger,up,pm]

def Readable (mass : ℝ → ℝ → ℝ) (E : ℝ) : Prop :=
  ∃ p a, a < E ∧ ∀ l, a < l → l < E → Sweep p (E-l) (mass l E)

def OpenAbove (mass : ℝ → ℝ → ℝ) (T : ℝ) : Prop :=
  ∀ l r, T < l → l < r → 0 < mass l r

theorem threshold {E T : ℝ} {mass : ℝ → ℝ → ℝ} (s : Readable mass E)
    (continuum : OpenAbove mass T) : E ≤ T := by
  by_contra! bad
  obtain ⟨p,a,lt,line⟩ := s
  obtain ⟨l,low,high⟩ := exists_between (max_lt lt bad)
  exact (continuum l E (lt_of_le_of_lt (le_max_right _ _) low) high).not_ge
    (vanishes (line l (lt_of_le_of_lt (le_max_left _ _) low) high))

def Test (E T : ℝ) : Prop :=
  ∃ mass : ℝ → ℝ → ℝ, Readable mass E ∧ OpenAbove mass T

theorem ceiling {E T : ℝ} (h : Test E T) : E ≤ T := by
  obtain ⟨_,s,c⟩ := h
  exact threshold s c

end
end Window

#print axioms Window.best
#print axioms Window.tuned
#print axioms Window.cap
#print axioms Window.tile
#print axioms Window.grid
#print axioms Window.finite
#print axioms Window.vanishes
#print axioms Window.threshold
#print axioms Window.ceiling
