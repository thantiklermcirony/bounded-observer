import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Contact
noncomputable section

def first (g x : ℝ) := 1/(g*(1+x))
def second (g x : ℝ) := (1+g*x/(1+g))/(1+x)

theorem recover (g x : ℝ) (hg : 0 < g) (hx : 0 < 1+x) :
    let a := first g x
    let b := second g x
    0 < 1+a-b ∧ b/(1+a-b) = g ∧ 1/(a*g)-1 = x := by
  have h : 0 < 1+g := by linarith
  have A : 0 < first g x := by unfold first; positivity
  have eq : second g x * (1+g) = g*(1+first g x) := by
    unfold first second
    field_simp
    ring
  have H : 0 < 1+first g x-second g x := by
    apply pos_of_mul_pos_left _ h.le
    linarith
  refine ⟨H,?_,?_⟩
  · exact (div_eq_iff H.ne').mpr (by linarith)
  · unfold first
    field_simp
    ring

theorem sameEntry {g h x y : ℝ} (gp : 0 < g) (hp : 0 < h)
    (xp : 0 < 1+x) (yp : 0 < 1+y)
    (a : first g x = first h y) (b : second g x = second h y) :
    g = h ∧ x = y := by
  have u := (recover g x gp xp).2.1
  rw [a,b,(recover h y hp yp).2.1] at u
  have v := (recover g x gp xp).2.2
  rw [a,← u,(recover h y hp yp).2.2] at v
  exact ⟨u.symm,v.symm⟩

theorem repeated (v a b : ℝ) (nz : v ≠ 0) (ha : 0 < 1+a) (hb : 0 < 1+b)
    (eq : 2*v/(1+a) = 2*v/(1+b)) : a = b := by
  have h := (div_eq_div_iff ha.ne' hb.ne').mp eq
  exact (add_left_cancel (mul_left_cancel₀ (mul_ne_zero (by norm_num : (2:ℝ) ≠ 0) nz) h)).symm

theorem finiteGap (d L delta xi : ℝ) (lp : 0 < L)
    (silent : d^2/(2*L) - delta ≤ xi) :
    d^2 ≤ 2*L*(delta+xi) := by
  rw [mul_comm]
  apply (div_le_iff₀ (by positivity : 0 < 2*L)).mp
  linarith

end
end Contact

#print axioms Contact.recover
#print axioms Contact.sameEntry
#print axioms Contact.repeated
#print axioms Contact.finiteGap
