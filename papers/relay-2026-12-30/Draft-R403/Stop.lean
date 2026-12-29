import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! R403. A stopped process. The two telescoping bounds and the additive
projection argument. The operator and probability models are in Stop.md. -/
namespace Stop403

theorem stopMass (m : ℕ) (s b : ℕ → ℝ) (h0 : s 0=1) (hm : 0≤s m)
    (row : ∀ i, i<m → b i ≤ s i-s (i+1)) :
    ∑ i ∈ Finset.range m, b i ≤ 1 := by
  have h := Finset.sum_le_sum (s := Finset.range m)
    (fun i hi => row i (Finset.mem_range.mp hi))
  rw [Finset.sum_range_sub', h0] at h
  linarith

theorem ends {G : Type*} [AddCommGroup G] (n : ℕ) (u : ℕ → G) :
    (∑ j ∈ Finset.range n, u j) - (∑ j ∈ Finset.range n, u (j+1)) = u 0-u n := by
  rw [← Finset.sum_sub_distrib, Finset.sum_range_sub']

theorem project (k : ℕ) (h : ℕ → ℝ) (who : ℕ → Fin k) (r e g : ℝ)
    (hr : 0 ≤ r) (he : 0≤e) (hg : g ≤ 1)
    (start : h 0=r)
    (step : ∀ i, i<k → h i ≤ e+max 0 (h (i+1)))
    (collision : ∀ i j, i≤k → j≤k → i≠j → who i=who j →
      h i+h j ≤ 2*r*(1-g)) :
    r*g ≤ k*e := by
  by_contra! bad
  have positive : 0 ≤ r*(1-g) := mul_nonneg hr (sub_nonneg.mpr hg)
  have short (j : ℕ) (hj : j≤k) : r*(1-g)<r-j*e := by
    have t := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hj : (j:ℝ) ≤ k) he
    linarith
  have est (j : ℕ) (hj : j≤k) : r-j*e ≤ h j := by
    induction j with
    | zero => simp [start]
    | succ j ih =>
      have hl : j<k := hj
      have prior := ih hl.le
      have t := step j hl
      have v : r-↑(j+1)*e ≤ max 0 (h (j+1)) := by push_cast; linarith
      have hpos : 0 ≤ h (j+1) := by
        by_contra! hn
        rw [max_eq_left hn.le] at v
        linarith [short (j+1) hj]
      rwa [max_eq_right hpos] at v
  have v : Fintype.card (Fin (k+1)) > Fintype.card (Fin k) := by simp
  obtain ⟨a,b,d,t⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (k+1) => who i.val) v
  have hne : a.val ≠ b.val := fun h' => d (Fin.ext h')
  have ha := Nat.le_of_lt_succ a.isLt
  have hb := Nat.le_of_lt_succ b.isLt
  have p := collision a.val b.val ha hb hne t
  linarith [short a.val ha, est a.val ha, short b.val hb, est b.val hb]

theorem sixteen (r : ℝ) (h : r*(2/243) ≤ 16*(2/20000)) :
    r ≤ 1944/10000 := by linarith

end Stop403

#print axioms Stop403.stopMass
#print axioms Stop403.ends
#print axioms Stop403.project
#print axioms Stop403.sixteen
