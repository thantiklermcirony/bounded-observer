import Recover
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Tactic.LinearCombination

namespace Four

-- A = p1·b1, B = p3·b3, C = p1·b3.
-- u,w are rest-frame energies, m2 is the squared rest energy.
theorem ratio {u w A C : ℝ} (hu : 0 < u) (hw : 0 < w)
    (ha : 0 < A) (symm : w*C = 2*(u*A)) :
    0 < C ∧ 2*A/C = w/u := by
  have hc : 0 < C := pos_of_mul_pos_right (by rw [symm]; positivity : 0 < w*C) hw.le
  refine ⟨hc,?_⟩
  rw [div_eq_div_iff hc.ne' hu.ne']
  linarith

theorem grows {u w A B m2 : ℝ} (hu : 0 < u) (hw : 0 < w)
    (ha : 0 < A) (e1 : u^2 = m2+u*A) (e3 : w^2 = m2+w*B)
    (transverse : 0 ≤ w*B-4*(u*A)) : u < w := by
  have s : u^2 < w^2 := by linarith [mul_pos hu ha]
  nlinarith

theorem solve {u w A B m2 r : ℝ} (hu : 0 < u) (big : u < w)
    (e1 : u^2 = m2+u*A) (e3 : w^2 = m2+w*B) (rr : r = w/u) :
    1 < r ∧ (r*B-A)/(r^2-1) = u ∧ u^2-u*A = m2 := by
  have one : 1 < r := by rw [rr,lt_div_iff₀ hu]; simpa
  have diff : 0 < r^2-1 := by nlinarith
  have sub : w = r*u := by rw [rr,div_mul_cancel₀ _ hu.ne']
  rw [sub] at e3
  refine ⟨one,?_,by linarith⟩
  rw [div_eq_iff diff.ne']
  apply mul_left_cancel₀ hu.ne'
  linarith

theorem determined {u w A B C m2 : ℝ} (hu : 0 < u) (hw : 0 < w)
    (ha : 0 < A) (symm : w*C = 2*(u*A)) (e1 : u^2 = m2+u*A)
    (e3 : w^2 = m2+w*B) (transverse : 0 ≤ w*B-4*(u*A)) :
    let r := 2*A/C
    1 < r ∧ (r*B-A)/(r^2-1) = u ∧ u^2-u*A = m2 :=
  solve hu (grows hu hw ha e1 e3 transverse) e1 e3 (ratio hu hw ha symm).2

section
variable {V : Type*} [AddCommGroup V] [Module ℝ V]
theorem recover (T : V →ₗ[ℝ] V) (p q b c : V) (k u r : ℝ)
    (hk : k ≠ 0) (h : T (k • q + p) = (r*u) • c) (l : T p = u • b) :
    T q = k⁻¹ • ((r*u) • c-u • b) := by
  rw [map_add,map_smul,l] at h
  rw [← h,add_sub_cancel_right,smul_smul,inv_mul_cancel₀ hk,one_smul]
end

end Four

#print axioms Four.ratio
#print axioms Four.grows
#print axioms Four.solve
#print axioms Four.determined
#print axioms Four.recover
