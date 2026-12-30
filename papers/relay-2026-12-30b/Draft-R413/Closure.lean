import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

/-! Finite stopping and propagation, with the analytic inputs explicit. -/
namespace Closure413

theorem plateau (d : ℕ → ℕ) (r : ℕ) (nonzero : 0 < d 0) (ceiling : d r ≤ r)
    (persist : ∀ i, i < r → d i = d (i+1) → d (r-1) = d r)
    (inc : ∀ i, i < r → d i ≤ d (i+1)) : d (r-1) = d r := by
  by_contra hn
  have grow : ∀ i, i ≤ r → i < d i := by
    intro i
    induction i with
    | zero => exact fun _ => nonzero
    | succ i ih =>
      intro hi
      have lt : i < r := hi
      have ne : d i ≠ d (i+1) := fun h => hn (persist i lt h)
      have a := ih (Nat.le_of_lt lt)
      have b := lt_of_le_of_ne (inc i lt) ne
      omega
  exact Nat.not_lt_of_ge ceiling (grow r le_rfl)

variable {σ : Type*}

theorem finiteAgreement (f g : List σ → ℂ) (r D : ℕ)
    (base : ∀ w : List σ, w.length < r → f w = g w)
    (reduce : ∀ v : List σ, v.length = r → ∃ (n : ℕ) (b : Fin n → List σ)
      (c : Fin n → ℂ), (∀ i, (b i).length < r) ∧
      ∀ u : List σ, u.length + r ≤ D →
        f (u ++ v) = ∑ i, c i * f (u ++ b i) ∧
        g (u ++ v) = ∑ i, c i * g (u ++ b i)) :
    ∀ w : List σ, w.length ≤ D → f w = g w := by
  have aux : ∀ m : ℕ, ∀ w : List σ, w.length = m → m ≤ D → f w = g w := by
    intro m
    induction m using Nat.strong_induction_on with
    | ind m ih =>
      intro w hw hd
      by_cases h : w.length < r
      · exact base w h
      let u := w.take (m-r)
      let v := w.drop (m-r)
      have hu : u.length = m-r := by simp [u, hw]
      have hv : v.length = r := by rw [show v = w.drop (m-r) by rfl, List.length_drop]; omega
      have split : u ++ v = w := List.take_append_drop _ _
      obtain ⟨n,b,c,hb,rel⟩ := reduce v hv
      obtain ⟨hf,hg⟩ := rel u (by omega)
      rw [← split, hf, hg]
      apply Finset.sum_congr rfl
      intro i _
      have hi := hb i
      have lt : (u ++ b i).length < m := by rw [List.length_append]; omega
      rw [ih _ lt _ rfl (Nat.le_trans (Nat.le_of_lt lt) hd)]
  exact fun w => aux _ w rfl

theorem forceUnit {N s R : ℕ} (weights : Fin s → ℝ)
    (mass : ∑ j, weights j = (N : ℝ)) (floor : ∀ j, 1 ≤ weights j)
    (cap : R ≤ s*s) (visible : (N-1)*(N-1) < R) :
    s = N ∧ ∀ j, weights j = 1 := by
  have sum := Finset.sum_le_sum (s := Finset.univ) (fun i _ => floor i)
  rw [mass] at sum
  have sN : s ≤ N := by
    have re : (s : ℝ) ≤ N := by simpa using sum
    exact_mod_cast re
  have eq : s = N := by
    by_contra hn
    have sm : s ≤ N-1 := by omega
    exact Nat.not_lt_of_ge (cap.trans (Nat.mul_le_mul sm sm)) visible
  refine ⟨eq, fun i => le_antisymm ?_ (floor i)⟩
  by_contra! lt
  have he := Finset.sum_lt_sum (s := Finset.univ) (fun j _ => floor j)
    ⟨i, Finset.mem_univ i, lt⟩
  rw [mass] at he
  have re : (s : ℝ) < N := by simpa using he
  exact (lt_irrefl (N:ℝ)) (by simpa only [eq] using re)

end Closure413

#print axioms Closure413.plateau
#print axioms Closure413.finiteAgreement
#print axioms Closure413.forceUnit
