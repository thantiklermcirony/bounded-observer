import Mathlib

/-! An instability at one scale forces an exact recoil channel at some larger scale. -/
namespace SameBranch
open Set

theorem chain (d c : ℕ → ℝ) (n : ℕ) (he : ∀ j, j < n → d j ≤ d 0)
    (h : ∀ j, j < n → 0 ≤ d j + c j - c (j+1)) :
    c n ≤ c 0 + (n : ℝ)*d 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hh := ih (fun j hj => he j (by omega)) (fun j hj => h j (by omega))
    rw [Nat.cast_succ]
    linarith [he n (by omega), h n (by omega)]

theorem finite_band (d c : ℕ → ℝ) (n : ℕ) (W : ℝ)
    (he : ∀ j, j < n → d j ≤ d 0)
    (h : ∀ j, j < n → 0 ≤ d j + c j - c (j+1))
    (hc : c 0 - c n ≤ W) :
    -(n : ℝ)*d 0 ≤ W := by
  linarith [chain d c n he h]

theorem unstable (d c : ℕ → ℝ) (W : ℝ)
    (he : ∀ j, d j ≤ d 0) (hc : ∀ j, c 0 - c j ≤ W)
    (hn : d 0 < 0) : ∃ j, d j + c j - c (j+1) < 0 := by
  by_contra! h
  obtain ⟨n, hgt⟩ := exists_nat_gt (W / (-d 0))
  have hlt := (div_lt_iff₀ (by linarith : 0 < -d 0)).mp hgt
  linarith [finite_band d c n W (fun j _ => he j) (fun j _ => h j) (hc n)]

theorem on_shell {h : ℝ} (hh : 0 < h) (F : ℝ → ℝ)
    (hf : ContinuousOn F (Icc 0 h)) (h0 : 0 < F 0) (h1 : F h < 0) :
    ∃ s : ℝ, 0 < s ∧ s < h ∧ F s = 0 ∧ s < 4*h-2*s ∧ 4*h-2*s < 4*h := by
  obtain ⟨s,⟨ha,hb⟩,hs⟩ := intermediate_value_Icc' hh.le hf
    (show 0 ∈ Icc (F h) (F 0) from ⟨h1.le,h0.le⟩)
  have hpos : 0 < s := lt_of_le_of_ne ha (by intro he; rw [← he] at hs; linarith)
  have hlt : s < h := lt_of_le_of_ne hb (by intro he; rw [he] at hs; linarith)
  exact ⟨s,hpos,hlt,hs,by linarith,by linarith⟩

end SameBranch
#print axioms SameBranch.chain
#print axioms SameBranch.finite_band
#print axioms SameBranch.unstable
#print axioms SameBranch.on_shell
