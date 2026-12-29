import Mathlib

/-!
R368. Algebraic tests for a hidden sign. All scalar hypotheses below
mean real multiples of the identity, including zero. The bracket is the
raw commutator xy - yx, with no imaginary or numerical normalization.
-/

namespace Locks368

variable {R : Type*} [Ring R] [Algebra ℝ R]

def Scalar (x : R) : Prop := ∃ a : ℝ, x = a • (1 : R)

theorem cancel_scale {x : R} {a : ℝ} (ha : a ≠ 0) (h : Scalar (a • x)) :
    Scalar x := by
  obtain ⟨b,hb⟩ := h
  refine ⟨a⁻¹*b,?_⟩
  rw [← smul_smul,← hb,inv_smul_smul₀ ha]

theorem scalar_involution {K : R} (hk : K^2 = 1) (hs : Scalar K) :
    K = 1 ∨ K = -1 := by
  rcases subsingleton_or_nontrivial R with ht | ht
  · exact Or.inl (Subsingleton.elim _ _)
  obtain ⟨a,ha⟩ := hs
  rw [ha,pow_two,smul_mul_assoc,one_mul,smul_smul] at hk
  have hz : (a^2 - 1) • (1 : R) = 0 := by
    rw [sub_smul,one_smul,pow_two,hk,sub_self]
  have hsq : a^2 = 1 := sub_eq_zero.mp ((smul_eq_zero.mp hz).resolve_right one_ne_zero)
  rcases sq_eq_one_iff.mp hsq with h | h <;> simp [ha,h]

/-- Once the overlap identity holds, no extra commutation hypothesis
is needed in this implication. -/
theorem overlap {x y K : R} {t : ℝ} (hk : K^2 = 1) (ht : t ≠ 0)
    (link : x*y + y*x = (2*t) • K) (hs : Scalar (x*y + y*x)) :
    K = 1 ∨ K = -1 := by
  rw [link] at hs
  exact scalar_involution hk (cancel_scale (mul_ne_zero two_ne_zero ht) hs)

theorem signed_overlap {u D : R} {s : ℝ} (hc : Commute D u) (hu : u^2 = s • (1 : R)) :
    u*(D*u) + (D*u)*u = (2*s) • D := by
  rw [pow_two] at hu
  rw [← mul_assoc u D u, hc.eq.symm, mul_assoc D u u, hu,
    mul_smul_comm,mul_one,two_mul,add_smul]

theorem row_scalar {u D : R} {s : ℝ} (hc : Commute D u)
    (hu : u^2 = s • (1 : R)) (hs : s ≠ 0)
    (h : Scalar (u*(D*u) + (D*u)*u)) : Scalar D := by
  rw [signed_overlap hc hu] at h
  exact cancel_scale (mul_ne_zero two_ne_zero hs) h

theorem row_sign {u D : R} {s : ℝ} (hd : D^2 = 1) (hc : Commute D u)
    (hu : u^2 = s • (1 : R)) (hs : s ≠ 0)
    (h : Scalar (u*(D*u) + (D*u)*u)) : D = 1 ∨ D = -1 :=
  scalar_involution hd (row_scalar hc hu hs h)

omit [Algebra ℝ R] in
/-- Two signs, when moved through a bracket, contribute only their product. -/
theorem bracket_signs {A B x y : R} (hab : Commute A B)
    (hay : Commute A y) (hbx : Commute B x) :
    (A*x)*(B*y) - (B*y)*(A*x) = (A*B)*(x*y - y*x) := by
  rw [mul_sub,← mul_assoc (A*x) B y,mul_assoc A x B,hbx.eq.symm,
    ← mul_assoc A B x,mul_assoc (A*B) x y,← mul_assoc (B*y) A x,
    mul_assoc B y A,hay.eq.symm,← mul_assoc B A y,hab.eq.symm,mul_assoc (A*B) y x]

/-- The square of the raw commutator. Even the overlap sign K need
only square to one. It need not yet be known to be scalar. -/
theorem bracket_square {x y K : R} {a b t : ℝ}
    (hx : x^2 = a • (1 : R)) (hy : y^2 = b • (1 : R))
    (hk : K^2 = 1) (link : x*y + y*x = (2*t) • K) :
    (x*y - y*x)^2 = (4*(t^2 - a*b)) • (1 : R) := by
  rw [pow_two] at hx hy hk
  have he : x*y*(y*x) = (a*b) • (1 : R) := by
    rw [mul_assoc x y (y*x),← mul_assoc y y x,hy,smul_mul_assoc,one_mul,
      mul_smul_comm,hx,smul_smul,mul_comm b a]
  have hf : y*x*(x*y) = (a*b) • (1 : R) := by
    rw [mul_assoc y x (x*y),← mul_assoc x x y,hx,smul_mul_assoc,one_mul,
      mul_smul_comm,hy,smul_smul]
  have hg : (x*y+y*x)^2 = ((2*t)*(2*t)) • (1 : R) := by
    rw [link,pow_two,smul_mul_assoc,mul_smul_comm,hk,smul_smul]
  calc
    _ = (x*y+y*x)^2 - ((x*y*(y*x)+y*x*(x*y)) + (x*y*(y*x)+y*x*(x*y))) := by
      noncomm_ring
    _ = _ := by
      rw [hg,he,hf,← add_smul,← add_smul,← sub_smul]
      congr 1
      ring

/-- If n = xy-yx and Cn occupy a common one-site Pauli space, their
anticommutator is scalar. Under the nondegeneracy condition this fixes C
to an overall sign. The common-site implication enters as a hypothesis. -/
theorem third_row {x y K C : R} {a b t : ℝ}
    (hx : x^2 = a • (1 : R)) (hy : y^2 = b • (1 : R))
    (hk : K^2 = 1) (link : x*y + y*x = (2*t) • K) (hne : t^2 ≠ a*b)
    (hc : C^2 = 1) (hcx : Commute C x) (hcy : Commute C y)
    (hpair : let n := x*y - y*x; Scalar (n*(C*n) + (C*n)*n)) :
    C = 1 ∨ C = -1 := by
  have hcn := (hcx.mul_right hcy).sub_right (hcy.mul_right hcx)
  exact row_sign hc hcn (bracket_square hx hy hk link)
    (mul_ne_zero (by norm_num) (sub_ne_zero.mpr hne)) hpair

/-- Polarization suffices to discharge the common-site scalar premise. -/
theorem same_site_pair {S : Submodule ℝ R} (sq : ∀ z ∈ S, Scalar (z^2))
    {x y : R} (hx : x ∈ S) (hy : y ∈ S) : Scalar (x*y + y*x) := by
  obtain ⟨a,ha⟩ := sq x hx
  obtain ⟨b,hb⟩ := sq y hy
  obtain ⟨c,hc⟩ := sq (x+y) (S.add_mem hx hy)
  refine ⟨c-a-b,?_⟩
  rw [sub_smul,sub_smul,← ha,← hb,← hc]
  noncomm_ring

theorem third_row_at_site {x y K C : R} {a b t : ℝ}
    (hx : x^2 = a • (1 : R)) (hy : y^2 = b • (1 : R))
    (hk : K^2 = 1) (link : x*y + y*x = (2*t) • K) (hne : t^2 ≠ a*b)
    (hc : C^2 = 1) (hcx : Commute C x) (hcy : Commute C y)
    {S : Submodule ℝ R} (sq : ∀ z ∈ S, Scalar (z^2))
    (hn : x*y - y*x ∈ S) (hcn : C*(x*y - y*x) ∈ S) :
    C = 1 ∨ C = -1 :=
  third_row hx hy hk link hne hc hcx hcy (same_site_pair sq hn hcn)

#print axioms cancel_scale
#print axioms scalar_involution
#print axioms overlap
#print axioms signed_overlap
#print axioms row_scalar
#print axioms row_sign
#print axioms bracket_signs
#print axioms bracket_square
#print axioms third_row
#print axioms same_site_pair
#print axioms third_row_at_site

end Locks368
