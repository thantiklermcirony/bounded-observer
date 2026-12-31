import Mathlib.Data.Finset.Max
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Cancel491

theorem first {K : Type} [Field K] (b z : ℝ → K) (s : Finset ℝ) (a c : ℝ)
    (ha : a ∈ s) (hmin : ∀ i ∈ s, a ≤ i)
    (hz : ∀ j : ℝ, j < c → z j = 0) :
    (∑ i ∈ s, b i * z (a+c-i)) = b a * z c := by
  rw [Finset.sum_eq_single_of_mem a ha]
  · rw [add_sub_cancel_left]
  · intro i hi hia
    have gt : a < i := lt_of_le_of_ne (hmin i hi) (Ne.symm hia)
    rw [hz _ (by linarith), mul_zero]

theorem cancel {K : Type} [Field K] (b x y : ℝ → K) (s t : Finset ℝ)
    (hs : s.Nonempty) (hb : ∀ i ∈ s, b i ≠ 0)
    (ht : ∀ j : ℝ, x j ≠ y j → j ∈ t)
    (eq : ∀ r : ℝ, (∑ i ∈ s, b i * x (r-i)) = ∑ i ∈ s, b i * y (r-i)) :
    x = y := by
  classical
  funext j
  by_contra hj
  let u := t.filter (fun e => x e ≠ y e)
  have hu : u.Nonempty := ⟨j, Finset.mem_filter.mpr ⟨ht j hj, hj⟩⟩
  let c := u.min' hu
  let a := s.min' hs
  have ha : a ∈ s := s.min'_mem hs
  have low : ∀ e : ℝ, e < c → x e - y e = 0 := by
    intro e h
    apply sub_eq_zero.mpr
    by_contra he
    have hm : e ∈ u := Finset.mem_filter.mpr ⟨ht e he, he⟩
    exact (not_le.mpr h) (u.min'_le _ hm)
  have h := first b (fun j => x j - y j) s a c ha (fun i hi => s.min'_le i hi) low
  simp only [mul_sub, Finset.sum_sub_distrib, eq (a+c), sub_self] at h
  have hc : x c ≠ y c := (Finset.mem_filter.mp (show c ∈ u from u.min'_mem hu)).2
  exact hc (mul_left_cancel₀ (hb a ha) (sub_eq_zero.mp h.symm))

end Cancel491

#print axioms Cancel491.first
#print axioms Cancel491.cancel
