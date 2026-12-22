import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace ClockWords
open Finset

theorem phase {c : ℕ → ℂ} {a b : ℂ} (ha : a ≠ 0)
    (h0 : c 0 = 1) {n : ℕ}
    (h : ∀ k < n, c (k+1) * a = b * c k) (i : ℕ) (hi : i ≤ n) :
    c i = (b/a)^i := by
  induction i with
  | zero => simp [h0]
  | succ i ih =>
    rw [pow_succ', ← ih (by omega), div_mul_eq_mul_div, eq_div_iff ha]
    exact h i hi

theorem isolate (s : Finset ℂ) (f : ℂ → ℂ)
    (zero : ∀ k < s.card, ∑ z ∈ s, z^k * f z = 0) (a : ℂ) (ha : a ∈ s) :
    f a = 0 := by
  classical
  induction s using Finset.strongInductionOn generalizing f with
  | _ s ih =>
    by_cases h : ∃ b ∈ s, b ≠ a
    · obtain ⟨b,hb,ne⟩ := h
      have step : ∀ k < (s.erase b).card, ∑ z ∈ s.erase b, z^k * ((z-b)*f z) = 0 := by
        intro k hk
        rw [card_erase_of_mem hb] at hk
        have l := zero (k+1) (by omega)
        have r := zero k (by omega)
        have add := sum_erase_add _ (fun z => z^k * ((z-b)*f z)) hb
        simp only [sub_self,zero_mul,mul_zero,add_zero] at add
        rw [add]
        calc
          _ = ∑ z ∈ s, (z^(k+1)*f z - b*(z^k*f z)) := by
            exact sum_congr rfl fun z _ => by ring
          _ = 0 := by rw [sum_sub_distrib,← mul_sum,l,r]; ring
      have v := ih (s.erase b) (erase_ssubset hb) (fun z => (z-b)*f z)
        step (mem_erase.mpr ⟨Ne.symm ne,ha⟩)
      exact (mul_eq_zero.mp v).resolve_left (sub_ne_zero.mpr (Ne.symm ne))
    · have sub : s = {a} := by
        ext z
        rw [mem_singleton]
        exact ⟨fun hz => by_contra fun n => h ⟨z,hz,n⟩, fun e => by rw [e]; exact ha⟩
      have r := zero 0 (card_pos.mpr ⟨a,ha⟩)
      simpa [sub] using r

theorem packets {I : Type*} (s : Finset ℂ) (f g : ℂ → I → ℂ)
    (eq : ∀ k < s.card, ∀ i, ∑ z ∈ s, z^k * f z i = ∑ z ∈ s, z^k * g z i)
    (a : ℂ) (ha : a ∈ s) : f a = g a := by
  funext i
  apply sub_eq_zero.mp
  apply isolate s (fun z => f z i - g z i) _ a ha
  intro k hk
  simp_rw [mul_sub,sum_sub_distrib,eq k hk i, sub_self]

theorem commonWeight {r m p q : ℝ} (hr : 0 < r) (e : m = r*p) (d : m = r*q) :
    p = q := by
  exact mul_left_cancel₀ hr.ne' (e.symm.trans d)

end ClockWords

#print axioms ClockWords.phase
#print axioms ClockWords.isolate
#print axioms ClockWords.packets
#print axioms ClockWords.commonWeight
