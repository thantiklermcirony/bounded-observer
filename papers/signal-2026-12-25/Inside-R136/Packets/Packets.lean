import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Packets
noncomputable section

theorem pile (readout : ℕ → ℝ) (n : ℕ) (hz : readout 0=0)
    (add : ∀ k, k<n → readout (k+1)=readout k+readout 1) :
    readout n = n*readout 1 := by
  induction n with
  | zero => simpa
  | succ n ih =>
    rw [add n (Nat.lt_succ_self _), ih (fun k h => add k (Nat.lt_succ_of_lt h))]
    push_cast
    ring

-- A packet is compared through radiation plus the records of every support.
abbrev Pt := ℝ × ℝ
def F (t x y d : ℝ) (z : Pt) : Pt := (t*z.1+x*z.2,y*z.1+d*z.2)
variable {S : Type} {a b i j : S} {t x y d : ℝ}

def Balanced (pre post : S → Pt) (t x y d : ℝ) (i j : S) : Prop :=
  ∃ w : Pt, pre i = pre j + w ∧ post i = post j + F t x y d w

theorem edge {pre post : S → Pt} (h : Balanced pre post t x y d i j) :
    post i - F t x y d (pre i) = post j - F t x y d (pre j) := by
  obtain ⟨w,hp,hr⟩ := h
  rw [hp,hr]
  apply Prod.ext <;> simp [F] <;> ring

theorem tree {pre post : S → Pt}
    (route : Relation.ReflTransGen (Balanced pre post t x y d) a b) :
    post a - F t x y d (pre a) = post b - F t x y d (pre b) := by
  induction route with
  | refl => rfl
  | tail _ h ih => exact ih.trans (edge h)

theorem affine {pre post : S → Pt} (hz : pre a = (0,0))
    (route : Relation.ReflTransGen (Balanced pre post t x y d) a b) :
    post b = F t x y d (pre b) + post a := by
  have h := tree route
  rw [hz] at h
  have z : F t x y d (0,0) = 0 := by simp [F]
  rw [z,sub_zero] at h
  exact (sub_eq_iff_eq_add.mp h.symm).trans (add_comm _ _)

-- Test the off-diagonals of a forward/backward composition on the two unit packets.
theorem leakage {a b c d e f g h err : ℝ}
    (ha : 0 ≤ a) (hd : 0 ≤ d) (he : 0 < e) (hh : 0 < h)
    (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hr : e*b+f*d ≤ err) (hl : g*a+h*c ≤ err) :
    b ≤ err/e ∧ c ≤ err/h := by
  constructor
  · apply (le_div_iff₀ he).mpr
    linarith [mul_nonneg hf hd]
  · apply (le_div_iff₀ hh).mpr
    linarith [mul_nonneg hg ha]

theorem repeated {u e : ℝ} {n : ℕ} (he : 0 ≤ e)
    (a : ℝ) (ha : 1 ≤ a) (c : ℕ → ℝ)
    (h0 : |c 0| ≤ u) (h : ∀ k, k<n → |c (k+1)| ≤ a*|c k|+e) :
    |c n| ≤ a^n*u + n*a^n*e := by
  induction n with
  | zero => simpa
  | succ n ih =>
    have ih' := ih (fun k hk => h k (Nat.lt_succ_of_lt hk))
    have b : 0 ≤ a := by linarith
    have r := mul_le_mul_of_nonneg_left ih' b
    have m := mul_le_mul_of_nonneg_right (one_le_pow₀ ha (n:=n+1)) he
    rw [pow_succ] at m ⊢
    push_cast
    linarith [h n (Nat.lt_succ_self _)]

end
end Packets

#print axioms Packets.pile
#print axioms Packets.edge
#print axioms Packets.tree
#print axioms Packets.affine
#print axioms Packets.leakage
#print axioms Packets.repeated
