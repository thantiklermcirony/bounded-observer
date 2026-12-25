import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Quiet

/-- Within the quiet returners, u have Y but not F, v have F but not Y.
    The mass of reports Y among quiet returners is x. -/
def Compatible (r l h e t : ℝ) : Prop :=
  ∃ x u v : ℝ, l ≤ x ∧ x ≤ h ∧ 0 ≤ u ∧ u ≤ x ∧ 0 ≤ v ∧
    v ≤ r - x ∧ u + v ≤ e ∧ t = x - u + v

theorem sharp {r l h e t : ℝ} (lo : 0 ≤ l) (ord : l ≤ h)
    (hi : h ≤ r) (nonneg : 0 ≤ e) :
    Compatible r l h e t ↔ max 0 (l - e) ≤ t ∧ t ≤ min r (h + e) := by
  rw [max_le_iff,le_min_iff]
  constructor
  · rintro ⟨x,u,v,ll,hh,u0,ux,v0,vx,c,eq⟩
    exact ⟨⟨by linarith,by linarith⟩,⟨by linarith,by linarith⟩⟩
  · rintro ⟨⟨t0,tl⟩,⟨tr,th⟩⟩
    rcases le_total t l with a|a
    · refine ⟨l,l-t,0,le_rfl,ord,?_,?_,le_rfl,?_,?_,?_⟩ <;> linarith
    rcases le_total t h with b|b
    · refine ⟨t,0,0,a,b,le_rfl,t0,le_rfl,?_,?_,?_⟩ <;> linarith
    · refine ⟨h,0,t-h,ord,le_rfl,le_rfl,?_,?_,?_,?_,?_⟩ <;> linarith

theorem unrestricted {r l h t : ℝ} (lo : 0 ≤ l) (ord : l ≤ h)
    (hi : h ≤ r) (total : r ≤ 1) :
    Compatible r l h 1 t ↔ 0 ≤ t ∧ t ≤ r := by
  rw [sharp lo ord hi (by linarith),max_eq_left (by linarith : l-1 ≤ 0),
    min_eq_left (by linarith : r ≤ h+1)]

theorem strictSeparation {r₁ r₂ l₁ h₁ l₂ h₂ e₁ e₂ t₁ t₂ : ℝ}
    (a : Compatible r₁ l₁ h₁ e₁ t₁) (b : Compatible r₂ l₂ h₂ e₂ t₂)
    (margin : h₁ + e₁ < l₂ - e₂) : t₁ < t₂ := by
  obtain ⟨x,u,v,ll,hh,u0,ux,v0,vx,c,eq⟩ := a
  obtain ⟨y,w,z,mm,nn,w0,wy,z0,zy,d,eq'⟩ := b
  linarith

theorem touch {e : ℝ} :
    (1:ℝ)/5 + e < 3/10 - e ↔ e < 1/20 := by constructor <;> intro p <;> linarith

end Quiet
#print axioms Quiet.sharp
#print axioms Quiet.unrestricted
#print axioms Quiet.strictSeparation
#print axioms Quiet.touch
