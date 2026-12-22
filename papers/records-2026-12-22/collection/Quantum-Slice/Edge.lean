import Mathlib

open Set Filter Topology
namespace Edge

theorem current (n m N M p P : ℝ) :
    (n+N)/2*(M*P-m*p)-(m+M)/2*(N*P-n*p) =
      (n*M-m*N)*((P+p)/2) := by ring

theorem energy (p P w : ℝ) :
    |w*((p+P)/2)| ≤ w^2/2+(p^2+P^2)/4 := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (w+p),sq_nonneg (w+P),
    sq_nonneg (w-p),sq_nonneg (w-P)]

theorem split (a b u v : ℝ) (ha : 0 < a) (hb : 0 < b) :
    Real.sqrt (a/b)*u - Real.sqrt (b/a)*v =
      ((a-b)*u+b*(u-v))/(Real.sqrt a*Real.sqrt b) := by
  rw [Real.sqrt_div ha.le,Real.sqrt_div hb.le]
  have za := Real.sqrt_pos.2 ha
  have zb := Real.sqrt_pos.2 hb
  field_simp
  rw [Real.sq_sqrt ha.le, Real.sq_sqrt hb.le]
  ring

theorem shifted (x u : ℝ) :
    Real.sin (x+u)-Real.sin (x-u) = 2 * Real.cos x * Real.sin u := by
  rw [Real.sin_add, Real.sin_sub]
  ring

theorem necessary (d r ω : ℝ) (ho : 0 < ω) (hd : d ≠ 0)
    (test : d*r/(2*ω) = d/(2*ω)) : r = 1 := by
  field_simp at test
  exact test

theorem impossible (d : ℝ → ℝ) (diff : Differentiable ℝ d)
    (nz : ∃ x ∈ Set.Icc 0 (2*Real.pi), d x ≠ 0)
    (z : d 0 = 0) (z' : d (2*Real.pi) = 0)
    (test : ∀ x ∈ Set.Ioo 0 (2*Real.pi), d x ≠ 0 → deriv d x = 1) : False := by
  obtain ⟨x, hx, ne⟩ := nz
  let f : ℝ → ℝ := fun y => d y ^ 2
  obtain ⟨y, hy, hm⟩ := isCompact_Icc.exists_isMaxOn
    (show (Set.Icc 0 (2*Real.pi)).Nonempty from ⟨x,hx⟩)
    (show ContinuousOn f _ from (diff.continuous.pow 2).continuousOn)
  have hl : d x ^ 2 ≤ d y ^ 2 := hm hx
  have h : d y ≠ 0 := by
    intro eq
    rw [eq] at hl
    nlinarith [sq_pos_of_ne_zero ne]
  have he : y ∈ Set.Ioo 0 (2*Real.pi) :=
    ⟨lt_of_le_of_ne hy.1 (by rintro rfl; exact h z),
      lt_of_le_of_ne hy.2 (by rintro rfl; exact h z')⟩
  have slope : HasDerivAt f (2*d y) y := by
    convert ((diff y).hasDerivAt.pow 2) using 1
    simp [test y he h]
  have localMax : IsLocalMax f y := by
    filter_upwards [Ioo_mem_nhds he.1 he.2] with t ht
    exact hm (Ioo_subset_Icc_self ht)
  exact h (by linarith [localMax.hasDerivAt_eq_zero slope])

#print axioms current
#print axioms energy
#print axioms split
#print axioms shifted
#print axioms necessary
#print axioms impossible
end Edge
