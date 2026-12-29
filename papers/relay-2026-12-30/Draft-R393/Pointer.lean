import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! From energy, entropy and the final state's free energy to
the pointer certificate. Energies and entropies are in thermal units. -/
namespace Pointer393

theorem certificate (C Cf A Af S Sf Sr p gap k h l eta : ℝ)
    (nonneg : 0 ≤ Cf)
    (reference : C - Cf = A - Af - S + Sf)
    (conservation : A - Af = p*gap + k)
    (coupling : -eta ≤ k)
    (entropy : S ≤ Sf + Sr)
    (record : Sr ≤ h + p*l) :
    p*(gap-l) - h - eta ≤ C := by
  linarith

theorem many (n e e' s s' p gap l eta h : ℝ)
    (nnl : 0 ≤ p*l)
    (energy : p*gap ≤ n*(e-e') + eta)
    (entropy : n*(s-s') ≤ p*l + h) :
    p*(gap-l) ≤ n*(e-e'-max (s-s') 0) + eta + max h 0 := by
  rcases le_total (s-s') 0 with low|high
  · rw [max_eq_right low]
    linarith [le_max_right h 0]
  · rw [max_eq_left high]
    linarith [le_max_left h 0]

noncomputable def net (e e' s s' : ℝ) := e-e'-max (s-s') 0

theorem rearrange (C D e e' s s' : ℝ)
    (ref : C - D = e-e' -s+s') :
    net e e' s s' = C - D - max (s'-s) 0 := by
  unfold net
  rcases le_total s s' with h|h
  · rw [max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
    linarith
  · rw [max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
    linarith

theorem full (C D e e' s s' : ℝ) (pos : 0 ≤ D)
    (ref : C - D = e-e' -s+s') :
    (net e e' s s' = C) ↔ (D = 0 ∧ s' ≤ s) := by
  rw [rearrange C D e e' s s' ref]
  constructor
  · intro h
    constructor
    · linarith [le_max_right (s'-s) 0]
    · linarith [le_max_left (s'-s) 0]
  · rintro ⟨rfl,h⟩
    rw [max_eq_right (sub_nonpos.mpr h)]
    ring

theorem tracial (G q s I : ℝ) (hI : 0 ≤ I) :
    net 0 (-G*q) s (s-I) = G*q - I := by
  unfold net
  rw [max_eq_left (by linarith : 0 ≤ s - (s-I))]
  ring

/-- Stable all-yes branch with a single integrated error budget. -/
theorem hold (err clock : ℕ → ℝ) (k : ℝ) (n : ℕ)
    (initial : err 0 = 0)
    (integrated : ∀ j, j < n → err (j+1) ≤ err j + k*(clock (j+1)-clock j)) :
    err n ≤ k*(clock n-clock 0) := by
  induction n with
  | zero => simp [initial]
  | succ m ih =>
    have x := ih (fun j hj => integrated j (by omega))
    linarith [integrated m (Nat.lt_succ_self m)]

theorem ceiling (p C gap l h : ℝ) (hp : 0 ≤ p)
    (test : p*(gap-l)-h-1/10 ≤ C) (cost : C ≤ 5)
    (hgap : gap = 12) (hD : l ≤ 3.466) (hh : h ≤ 0.6932) :
    p < 0.679 := by
  rw [hgap] at test
  linarith [mul_le_mul_of_nonneg_left hD hp]

end Pointer393
#print axioms Pointer393.certificate
#print axioms Pointer393.many
#print axioms Pointer393.rearrange
#print axioms Pointer393.full
#print axioms Pointer393.tracial
#print axioms Pointer393.hold
#print axioms Pointer393.ceiling
