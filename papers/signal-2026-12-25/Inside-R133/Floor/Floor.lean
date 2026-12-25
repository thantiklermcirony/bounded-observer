import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Floor
noncomputable section

def ave (p f : ℤ → ℝ) (j : ℤ) : ℝ := ∑' k : ℤ, p k * f (j+k)

def visits (p : ℤ → ℝ) (x : ℤ) : ℕ → ℤ → ℝ
  | 0, _ => 0
  | n+1, j => (if j = x then 1 else 0) + ave p (visits p x n) j

def cap (g : ℤ → ℝ) (x j : ℤ) := min (g j) (g x)

structure Walk (p : ℤ → ℝ) : Prop where
  nonneg : ∀ k, 0 ≤ p k
  summable : Summable p
  unit : ∑' k, p k = 1
  connected : 0 < p 1 ∧ 0 < p (-1)
  recurrent : ∀ x : ℤ, ∀ b : ℝ, ∃ n : ℕ, b < visits p x n x

variable {p g : ℤ → ℝ}

theorem visitPos (w : Walk p) (x : ℤ) (n : ℕ) (j : ℤ) : 0 ≤ visits p x n j := by
  induction n generalizing j with
  | zero => simp [visits]
  | succ n ih =>
    rw [visits]
    exact add_nonneg (by split <;> simp)
      (tsum_nonneg fun k => mul_nonneg (w.nonneg k) (ih _))

theorem capSum (w : Walk p) (pos : ∀ k, 0 ≤ g k) (x j : ℤ) :
    Summable (fun k => p k * cap g x (j+k)) :=
  Summable.of_nonneg_of_le
    (fun k => mul_nonneg (w.nonneg k) (le_min (pos _) (pos _)))
    (fun k => mul_le_mul_of_nonneg_left (min_le_right _ _) (w.nonneg k))
    (w.summable.mul_right (g x))

theorem dropBound (w : Walk p) (pos : ∀ k, 0 ≤ g k) (x u : ℤ) :
    ave p (cap g x) x + p u * (g x - g (x+u)) ≤ g x := by
  have total := w.summable.mul_right (g x)
  have cut := capSum w pos x x
  have q := (total.sub cut).le_tsum u (by
    intro k _
    exact sub_nonneg.mpr (mul_le_mul_of_nonneg_left (min_le_right _ _) (w.nonneg _)))
  rw [total.tsum_sub cut, tsum_mul_right, w.unit, one_mul] at q
  have r : p u * cap g x (x+u) ≤ p u * g (x+u) :=
    mul_le_mul_of_nonneg_left (min_le_left _ _) (w.nonneg _)
  unfold ave
  linarith

theorem capStep (w : Walk p) (pos : ∀ k, 0 ≤ g k)
    (sum : ∀ j, Summable (fun k => p k * g (j+k)))
    {e : ℝ} (he : 0 ≤ e) (sup : ∀ j, ave p g j ≤ g j + e) (x u j : ℤ) :
    ave p (cap g x) j + (p u * (g x - g (x+u))) * (if j=x then 1 else 0)
      ≤ cap g x j + e := by
  split
  · subst j
    rw [mul_one, show cap g x x = g x from min_self _]
    exact le_trans (dropBound w pos x u) (le_add_of_nonneg_right he)
  · rw [mul_zero,add_zero]
    have a := capSum w pos x j
    have b : ave p (cap g x) j ≤ ave p g j :=
      a.tsum_le_tsum (fun k => mul_le_mul_of_nonneg_left (min_le_left _ _) (w.nonneg _))
        (sum j)
    have c := a.tsum_le_tsum
      (fun k => mul_le_mul_of_nonneg_left (min_le_right _ _) (w.nonneg _))
      (w.summable.mul_right (g x))
    rw [tsum_mul_right, w.unit, one_mul] at c
    apply sub_le_iff_le_add.mp
    exact le_min (sub_le_iff_le_add.mpr (le_trans b (sup j)))
      (le_trans (sub_le_self _ he) c)

theorem budget (w : Walk p) (pos : ∀ k, 0 ≤ g k)
    (sum : ∀ j, Summable (fun k => p k * g (j+k)))
    {e : ℝ} (he : 0 ≤ e) (sup : ∀ j, ave p g j ≤ g j + e) (x u : ℤ)
    (gap : g (x+u) ≤ g x) (n : ℕ) (j : ℤ) :
    (p u * (g x - g (x+u))) * visits p x n j ≤ cap g x j + n*e := by
  let d := p u * (g x - g (x+u))
  have hd : 0 ≤ d := mul_nonneg (w.nonneg u) (sub_nonneg.mpr gap)
  induction n generalizing j with
  | zero =>
    simp only [visits,mul_zero,Nat.cast_zero,zero_mul,add_zero]
    exact le_min (pos _) (pos _)
  | succ n ih =>
    have a := capSum w pos x j
    have b := w.summable.mul_right ((n:ℝ)*e)
    have h (k : ℤ) :
        d * (p k * visits p x n (j+k)) ≤
        p k * cap g x (j+k) + p k * (n*e) := by
      rw [←mul_add,mul_left_comm]
      exact mul_le_mul_of_nonneg_left (ih _) (w.nonneg _)
    have r := (Summable.of_nonneg_of_le
        (fun k => mul_nonneg hd (mul_nonneg (w.nonneg k) (visitPos w x n (j+k))))
        h (a.add b)).tsum_le_tsum h (a.add b)
    rw [tsum_mul_left, a.tsum_add b, tsum_mul_right, w.unit, one_mul] at r
    change d * visits p x (n+1) j ≤ _
    rw [visits,mul_add,Nat.cast_succ]
    have step := capStep w pos sum he sup x u j
    unfold ave at step ⊢
    unfold d at r ⊢
    linarith

theorem noDrop (w : Walk p) (pos : ∀ k, 0 ≤ g k)
    (sum : ∀ j, Summable (fun k => p k * g (j+k)))
    (sup : ∀ j, ave p g j ≤ g j) (x u : ℤ) (hu : 0 < p u) :
    g x ≤ g (x+u) := by
  by_contra! bad
  have hd := mul_pos hu (sub_pos.mpr bad)
  obtain ⟨n,hn⟩ := w.recurrent x (g x/(p u*(g x-g (x+u))))
  have t := budget w pos sum (le_refl 0) (by simpa using sup) x u bad.le n x
  simp only [cap,min_self,mul_zero,add_zero] at t
  exact (not_lt.mpr t) (by simpa only [mul_comm] using (div_lt_iff₀ hd).mp hn)

theorem flat (w : Walk p) (pos : ∀ k, 0 ≤ g k)
    (sum : ∀ j, Summable (fun k => p k * g (j+k)))
    (sup : ∀ j, ave p g j ≤ g j) (j : ℤ) : g j = g 0 := by
  have step (i : ℤ) : g i = g (i+1) := by
    refine le_antisymm (noDrop w pos sum sup i 1 w.connected.1) ?_
    simpa using noDrop w pos sum sup (i+1) (-1) w.connected.2
  induction j using Int.induction_on with
  | zero => rfl
  | succ i ih => exact (step i).symm.trans ih
  | pred i ih => exact (step _).trans (by simpa only [sub_add_cancel] using ih)

def fee (f : ℤ → ℝ) (i : ℤ) := (f (i+1)+f (i-1))/2-f i

theorem fixedSlope (f : ℤ → ℝ) (z : ∀ i, fee f i = 0) (j : ℤ) :
    f (j+1)-f j = f 1-f 0 := by
  induction j using Int.induction_on with
  | zero => simp
  | succ i ih =>
    have a := z (i+1)
    simp only [fee,add_sub_cancel_right] at a
    linarith
  | pred i ih =>
    have a := z (-(i:ℤ))
    unfold fee at a
    rw [sub_add_cancel]
    linarith

theorem quadratic (w : Walk p) (f : ℤ → ℝ) (pos : ∀ j, 0 ≤ fee f j)
    (sum : ∀ j, Summable (fun k => p k * fee f (j+k)))
    (sup : ∀ j, ave p (fee f) j ≤ fee f j) (j : ℤ) :
    f j = f 0 + (j:ℝ)*(f 1-f 0-fee f 0) + (j:ℝ)^2 * fee f 0 := by
  let r (i : ℤ) := f i - (f 0+(i:ℝ)*(f 1-f 0-fee f 0)+(i:ℝ)^2*fee f 0)
  have z (i : ℤ) : fee r i = 0 := by
    have a := flat w pos sum sup i
    simp only [r,fee] at a ⊢
    push_cast
    linarith
  have h0 : r 0=0 := by simp [r]
  have h1 : r 1=0 := by simp [r]; ring
  have step (i : ℤ) : r (i+1) = r i := by linarith [fixedSlope r z i]
  suffices r j = 0 from sub_eq_zero.mp this
  induction j using Int.induction_on with
  | zero => exact h0
  | succ i ih => exact (step i).trans ih
  | pred i ih => exact (step _).symm.trans (by simpa only [sub_add_cancel] using ih)

theorem returnBarrier (x s c : ℝ) (h : 0 < 1-c)
    (le : s ≤ x) (lo : 0 ≤ s - x*c) :
    0 ≤ (s - x*c)/(1-c) ∧ (s - x*c)/(1-c) ≤ x :=
  ⟨div_nonneg lo h.le, (div_le_iff₀ h).mpr (by linarith)⟩

theorem powerExcess (a b : ℝ) (ha : 1/8 < a) (hb : 16 ≤ b) :
    1/2 < 2*a^2*b := by
  have ap : 1/64 < a^2 := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (sq_nonneg a)]

end
end Floor

#print axioms Floor.visitPos
#print axioms Floor.capSum
#print axioms Floor.dropBound
#print axioms Floor.capStep
#print axioms Floor.budget
#print axioms Floor.noDrop
#print axioms Floor.flat
#print axioms Floor.fixedSlope
#print axioms Floor.quadratic
#print axioms Floor.returnBarrier
#print axioms Floor.powerExcess
