import InsideKernel.Skeleton

namespace BO101.Port
open InsideKernel.Reconstruction
open scoped ComplexOrder
noncomputable section

def One (t : ℕ → ℝ) : Prop :=
  ∀ i j : ℕ, t 0 * t (i+j) = t i * t j

theorem geometric (t : ℕ → ℝ) (h : One t) (a : t 0 ≠ 0) (n : ℕ) :
    t n = t 0 * (t 1 / t 0)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e := h n 1
    rw [ih] at e
    rw [pow_succ]
    apply mul_left_cancel₀ a
    calc
      _ = _ := e
      _ = _ := by field_simp

theorem single (t : ℕ → ℝ) (h : One t) (a : t 0 ≠ 0) (b : t 1 = 0) (n : ℕ) :
    t (n+1) = 0 := by
  have e := h n 1
  rw [b,mul_zero] at e
  exact (mul_eq_zero.mp e).resolve_left a

theorem persistent (A q : ℝ) : One (fun n => A*q^n) := by
  intro i j
  dsimp only
  rw [pow_add]
  ring

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

theorem cut (law : Law W) {l r : M} (hl : star l*l=l) (hr : star r*r=r)
    (small : W l = 1) (t : ℕ → ℝ) (h : One t) (a : t 0 ≠ 0)
    (link : (W (l*r)).re = (t 1/t 0)^2) :
    0 ≤ (W (l*r)).re ∧ (W (l*r)).re ≤ 1 ∧
    ((W (l*r)).re = 0 ↔ ∀ n, t (n+1)=0) := by
  obtain ⟨lo,hi⟩ := chance_is_a_share law hl hr
  rw [small] at hi
  refine ⟨(Complex.nonneg_iff.mp lo).1,(Complex.le_def.mp hi).1,?_⟩
  rw [link]
  constructor
  · intro b
    have c : t 1 / t 0 = 0 := by nlinarith
    exact single t h a ((div_eq_zero_iff.mp c).resolve_right a)
  · intro z
    have : t 1 = 0 := z 0
    simp [this]

theorem agreement (b c x d y : ℝ) (hd : d ≠ 0)
    (hdx : d = 1 + (b-1)*x) (hc : c*b=b-1) (hy : y*d=b*x) :
    (b/d^2)^2*x*(1-x) = b*y*(1-y)*(1-c*y)^2 := by
  have uy : y=b*x/d := (eq_div_iff hd).mpr hy
  have rest : 1-y = (1-x)/d := by apply (eq_div_iff hd).mpr; linarith
  have shrink : 1-c*y = 1/d := by
    apply (eq_div_iff hd).mpr
    rw [sub_mul, mul_assoc c, hy, ← mul_assoc c, hc, hdx]
    ring
  rw [rest,shrink,uy]
  field_simp

theorem scale (A B C D r s : ℝ) (hrs : r ≠ s)
    (h1 : A-B*r=C-D*r) (h2 : A-B*s=C-D*s) : A=C ∧ B=D := by
  have e : (B-D)*(r-s)=0 := by linarith
  have b := sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr hrs))
  rw [b] at h1
  exact ⟨by linarith,b⟩

theorem tested (law : Law W) {l r : M} (hl : star l*l=l) (hr : star r*r=r)
    (small : W l = 1) (t : ℕ → ℝ) (h : One t) (a : t 0 ≠ 0)
    (link : (W (l*r)).re = (t 1/t 0)^2)
    (empty : (W (l*r)).re = 0)
    (q c y : ℝ) (cal : q=t 1/t 0) (curve : c=4*q/(1+q)^2) :
    (∀ n, t (n+1)=0) ∧ y*(1-y)*(1-c*y)^2=y*(1-y) := by
  have z := (cut law hl hr small t h a link).2.2.mp empty
  have z1 : t 1 = 0 := z 0
  exact ⟨z, by simp [curve,cal,z1]⟩

#print axioms scale
#print axioms tested
#print axioms geometric
#print axioms single
#print axioms persistent
#print axioms cut
#print axioms agreement
end
end BO101.Port
