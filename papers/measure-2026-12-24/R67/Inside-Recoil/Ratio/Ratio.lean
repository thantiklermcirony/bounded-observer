import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace PhaseGrid

noncomputable def ratio (x y z : ℝ) := (x+y)*(y+z)/(x*z)

theorem gain (x y z g : ℝ) (hg : 0 < g) : ratio (g*x) (g*y) (g*z)=ratio x y z := by
  unfold ratio
  rw [← mul_add, ← mul_add]
  rw [show g*(x+y)*(g*(y+z))=g^2*((x+y)*(y+z)) by ring,
      show g*x*(g*z)=g^2*(x*z) by ring]
  exact mul_div_mul_left _ _ (pow_ne_zero 2 hg.ne')

theorem projective {a b c d k : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) (hk : 0 < k) :
    ratio (k/(a*b)) (k/(b*c)) (k/(c*d)) = ((a+c)/b)*((b+d)/c) := by
  unfold ratio
  field_simp
  ring

theorem constant {a b c d k C : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) (hk : 0 < k)
    (h1 : a+c=2*C*b) (h2 : b+d=2*C*c) :
    ratio (k/(a*b)) (k/(b*c)) (k/(c*d)) = 4*C^2 := by
  rw [projective ha hb hc hd hk,h1,h2]
  field_simp
  ring

theorem next {a b c d k C : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 0 < c) (hd : 0 < d) (hk : 0 < k) (hp : 0 < C)
    (h1 : a+c=2*C*b)
    (h2 : ratio (k/(a*b)) (k/(b*c)) (k/(c*d)) = 4*C^2) :
    b+d=2*C*c := by
  rw [projective ha hb hc hd hk,h1,mul_div_cancel_right₀ _ hb.ne'] at h2
  have h : (b+d)/c=2*C := by
    apply mul_left_cancel₀ (show 2*C ≠ 0 by positivity)
    linear_combination h2
  exact (div_eq_iff hc.ne').mp h

theorem seed {x y C : ℝ} (hx : 0 < x) (hy : 0 < y) (hp : 0 < C) :
    ∃ a b c k : ℝ, 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < k ∧
    x=k/(a*b) ∧ y=k/(b*c) ∧ a+c=2*C*b := by
  refine ⟨y,(x+y)/(2*C),x,x*y*((x+y)/(2*C)),by positivity,by positivity,
      by positivity,by positivity,?_,?_,?_⟩ <;> field_simp
  ring

theorem forecast {x y z r : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hz : 0 < z) (hr : ratio x y z=r) :
    0 < (r-1)*x-y ∧ z=y*(x+y)/((r-1)*x-y) := by
  unfold ratio at hr
  rw [div_eq_iff (show x*z ≠ 0 by positivity)] at hr
  have e : z*((r-1)*x-y)=y*(x+y) := by linear_combination -hr
  have h : 0 < (r-1)*x-y := pos_of_mul_pos_right (e.symm ▸ (show 0 < y*(x+y) by positivity)) hz.le
  exact ⟨h,(eq_div_iff h.ne').mpr e⟩

theorem forecast_unique {x y z r w : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hz : 0 < z) (hw : 0 < w) (hr : ratio x y z=r) (hr' : ratio x y w=r) :
    z=w := (forecast hx hy hz hr).2.trans (forecast hx hy hw hr').2.symm


open Polynomial

theorem wedge (a b c d : ℝ[X]) (ha : a.natDegree ≤ 1) (hb : b.natDegree ≤ 1)
    (hc : c.natDegree ≤ 1) (hd : d.natDegree ≤ 1) :
    (a*d-b*c).natDegree ≤ 2 :=
  natDegree_sub_le_of_le (natDegree_mul_le_of_le ha hd) (natDegree_mul_le_of_le hb hc)

theorem five (a b c d : ℝ[X]) (r : ℝ) (x : Fin 5 → ℝ)
    (ha : a.natDegree ≤ 2) (hb : b.natDegree ≤ 2)
    (hc : c.natDegree ≤ 2) (hd : d.natDegree ≤ 2)
    (hi : Function.Injective x)
    (hz : ∀ i, a.eval (x i)*b.eval (x i)=r*(c.eval (x i)*d.eval (x i))) :
    ∀ u, a.eval u*b.eval u=r*(c.eval u*d.eval u) := by
  have o : (C r).natDegree ≤ 0 := by simp
  have dc : (a*b-C r*(c*d)).natDegree ≤ 4 :=
    natDegree_sub_le_of_le (natDegree_mul_le_of_le ha hb)
      (natDegree_mul_le_of_le o (natDegree_mul_le_of_le hc hd))
  have e : a*b-C r*(c*d) = 0 := by
    apply eq_zero_of_natDegree_lt_card_of_eval_eq_zero _ hi
    · intro i
      simp [hz i]
    · simpa using Nat.lt_succ_of_le dc
  intro u
  have ev := congrArg (fun p : ℝ[X] => p.eval u) e
  simpa [sub_eq_zero] using ev

end PhaseGrid
#print axioms PhaseGrid.gain
#print axioms PhaseGrid.projective
#print axioms PhaseGrid.constant
#print axioms PhaseGrid.next
#print axioms PhaseGrid.seed
#print axioms PhaseGrid.forecast
#print axioms PhaseGrid.forecast_unique
#print axioms PhaseGrid.wedge
#print axioms PhaseGrid.five
