import Mathlib

namespace ReaderSigns

def ask (k : Fin 6) (j : Nat) : Bool := decide (k.val + j ≤ 5)
def identify (p : Nat → Bool) : Nat :=
  if p 3 then
    if p 4 then (if p 5 then 0 else 1) else 2
  else
    if p 2 then 3 else (if p 1 then 4 else 5)

theorem tree : ∀ k : Fin 6, identify (ask k) = k.val := by decide

theorem needsEachCut (j : Nat) (hj : 1 ≤ j) (hu : j ≤ 5) :
    ∃ k l : Fin 6, k ≠ l ∧ ∀ i, i ≠ j → ask k i = ask l i := by
  refine ⟨⟨5-j, by omega⟩, ⟨6-j, by omega⟩, ?_, ?_⟩
  · intro h
    have h' := congrArg Fin.val h
    simp only at h'
    omega
  · intro i h
    simp only [ask, decide_eq_decide]
    omega

theorem twoBitsInsufficient (f : Fin 6 → Bool × Bool) : ¬ Function.Injective f := by
  intro h
  have hb := Fintype.card_le_of_injective f h
  norm_num at hb

theorem channel (a b u v x y z w : ℂ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hu : u ≠ 0) (hv : v ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) :
    (a * v * x) * (b * u * w) / ((a * u * y) * (b * v * z)) = x*w/(y*z) := by
  field_simp

theorem discSector (x y : ℝ) (h : (x-1)^2+y^2 ≤ (3/8:ℝ)^2) :
    0 < x ∧ |y| ≤ (41/100:ℝ)*x := by
  have hx : 0 < x := by nlinarith [sq_nonneg y]
  have hb : 55*y^2 ≤ 9*x^2 := by nlinarith [sq_nonneg (64*x-55)]
  refine ⟨hx, ?_⟩
  nlinarith [sq_abs y, sq_pos_of_pos hx, abs_nonneg y]

theorem twoFactors (x y u v : ℝ) (hx : 0 < x) (hu : 0 < u)
    (hy : |y| ≤ 41/100*x) (hv : |v| ≤ 41/100*u) :
    |x*v+y*u| < x*u-y*v := by
  have s : 0 < x*u := mul_pos hx hu
  have p := mul_le_mul hy hv (abs_nonneg v) (by positivity)
  have m := mul_le_mul_of_nonneg_left hv hx.le
  have n := mul_le_mul_of_nonneg_right hy hu.le
  have t := abs_add_le (x*v) (y*u)
  rw [abs_mul, abs_mul, abs_of_pos hx, abs_of_pos hu] at t
  rw [← abs_mul] at p
  nlinarith [le_abs_self (y*v)]

theorem fourFactors (a b c d : ℝ) (hab : |b| < a) (hcd : |d| < c) :
    0 < a*c - b*d := by
  have h := mul_lt_mul_of_le_of_lt_of_nonneg_of_pos hab.le hcd (abs_nonneg d) ((abs_nonneg b).trans_lt hab)
  rw [← abs_mul] at h
  exact sub_pos.mpr (lt_of_le_of_lt (le_abs_self _) h)

theorem cancelCubic (a b t : ℝ) :
    (4*(a+b*(t/2)^2)-(a+b*t^2))/3 = a := by ring

end ReaderSigns
#print axioms ReaderSigns.tree
#print axioms ReaderSigns.needsEachCut
#print axioms ReaderSigns.twoBitsInsufficient
#print axioms ReaderSigns.channel
#print axioms ReaderSigns.discSector
#print axioms ReaderSigns.twoFactors
#print axioms ReaderSigns.fourFactors
#print axioms ReaderSigns.cancelCubic
