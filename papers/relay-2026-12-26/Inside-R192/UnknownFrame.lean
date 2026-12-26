import Mathlib.Analysis.InnerProductSpace.Spectrum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp



namespace UnknownFrame
noncomputable section
open scoped InnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

variable {a b c d : ℝ}
def ratio (a b c d x : ℝ) := (c+d*x)/(a+b*x)

theorem ordered (D : Set ℝ) (det : 0 < a*d-b*c)
    (pos : ∀ x ∈ D, 0 < a+b*x) : StrictMonoOn (ratio a b c d) D := by
  intro x hx y hy lt
  unfold ratio
  apply (div_lt_div_iff₀ (pos x hx) (pos y hy)).mpr
  linarith only [mul_pos det (sub_pos.mpr lt)]

theorem finiteFixed (D : Set ℝ) (fin : D.Finite) (f : ℝ → ℝ)
    (mono : StrictMonoOn f D) (step : ∀ x ∈ D, f x ∈ D) (x : ℝ) (hx : x ∈ D) :
    f x = x := by
  rcases lt_trichotomy x (f x) with h|h|h
  · let U := {y ∈ D | y < f y}
    have sub : U ⊆ D := fun _ hy => hy.1
    obtain ⟨z,hz,top⟩ := Set.exists_max_image U id (fin.subset sub) ⟨x,hx,h⟩
    have mem := step z hz.1
    exact False.elim (hz.2.not_ge (top (f z) ⟨mem,mono hz.1 mem hz.2⟩))
  · exact h.symm
  · let U := {y ∈ D | f y < y}
    have sub : U ⊆ D := fun _ hy => hy.1
    obtain ⟨z,hz,bot⟩ := Set.exists_min_image U id (fin.subset sub) ⟨x,hx,h⟩
    have mem := step z hz.1
    exact False.elim (hz.2.not_ge (bot (f z) ⟨mem,mono mem hz.1 hz.2⟩))

theorem quadratic (D : Set ℝ) (fin : D.Finite) (det : 0 < a*d-b*c)
    (pos : ∀ x ∈ D, 0 < a+b*x) (step : ∀ x ∈ D, ratio a b c d x ∈ D)
    (x : ℝ) (hx : x ∈ D) : b*x^2 + (a-d)*x - c = 0 := by
  have fix := finiteFixed D fin _ (ordered D det pos) step x hx
  unfold ratio at fix
  linarith only [(div_eq_iff (pos x hx).ne').mp fix]

/- All pairings are on the underlying real space with density inner product.
   For a complex Hermitian problem take the real part of each pairing. -/
def Compare (A S : V →ₗ[ℝ] V) (a b c d : ℝ) : Prop :=
  (∀ y x, ⟪S y,S x⟫_ℝ = a*⟪y,x⟫_ℝ + b*⟪y,A x⟫_ℝ) ∧
  (∀ y x, ⟪S y,A (S x)⟫_ℝ = c*⟪y,x⟫_ℝ + d*⟪y,A x⟫_ℝ)

variable {A S : V →ₗ[ℝ] V}

theorem injective (det : 0 < a*d-b*c) (change : Compare A S a b c d) :
    Function.Injective S := by
  apply LinearMap.ker_eq_bot.mp
  apply LinearMap.ker_eq_bot'.mpr
  intro x hx
  have h := change.1 x x
  have g := change.2 x x
  rw [hx, inner_zero_left] at h g
  apply (inner_self_eq_zero (𝕜 := ℝ)).mp
  apply mul_left_cancel₀ det.ne'
  linarith only [congrArg (fun r => d*r) h, congrArg (fun r => b*r) g]

theorem denominator (det : 0 < a*d-b*c) (change : Compare A S a b c d)
    (r : ℝ) (eig : Module.End.HasEigenvalue A r) : 0 < a+b*r := by
  obtain ⟨x,hx⟩ := eig.exists_hasEigenvector
  have ne := (Module.End.hasEigenvector_iff.mp hx).2
  have sne : S x ≠ 0 := fun h => ne (injective det change (h.trans (map_zero S).symm))
  have h := change.1 x x
  rw [hx.apply_eq_smul, real_inner_smul_right, real_inner_self_eq_norm_sq,
    real_inner_self_eq_norm_sq] at h
  apply pos_of_mul_pos_left _ (sq_nonneg ‖x‖)
  linarith only [h,sq_pos_of_pos (norm_pos_iff.mpr sne)]

variable [FiniteDimensional ℝ V]

theorem eigenTransport (det : 0 < a*d-b*c) (change : Compare A S a b c d)
    {r : ℝ} {x : V} (hx : Module.End.HasEigenvector A r x) :
    Module.End.HasEigenvector A (ratio a b c d r) (S x) := by
  have inj := injective det change
  have pos := denominator det change r (Module.End.hasEigenvalue_of_hasEigenvector hx)
  have ne := (Module.End.hasEigenvector_iff.mp hx).2
  refine Module.End.hasEigenvector_iff.mpr ⟨Module.End.mem_eigenspace_iff.mpr ?_,
    fun h => ne (inj (h.trans (map_zero S).symm))⟩
  apply ext_inner_left ℝ
  intro z
  obtain ⟨y,rfl⟩ := LinearMap.surjective_of_injective inj z
  rw [real_inner_smul_right, change.2, change.1, hx.apply_eq_smul, real_inner_smul_right]
  unfold ratio
  rw [show a*⟪y,x⟫_ℝ + b*(r*⟪y,x⟫_ℝ) = (a+b*r)*⟪y,x⟫_ℝ by ring,
    ← mul_assoc _ (a+b*r), div_mul_cancel₀ _ pos.ne']
  ring

theorem spectralStep (det : 0 < a*d-b*c) (change : Compare A S a b c d)
    (r : ℝ) (eig : Module.End.HasEigenvalue A r) :
    Module.End.HasEigenvalue A (ratio a b c d r) := by
  obtain ⟨x,hx⟩ := eig.exists_hasEigenvector
  exact Module.End.hasEigenvalue_of_hasEigenvector (eigenTransport det change hx)

theorem spectralQuadratic (det : 0 < a*d-b*c) (change : Compare A S a b c d)
    (r : ℝ) (eig : Module.End.HasEigenvalue A r) :
    b*r^2 + (a-d)*r - c = 0 :=
  quadratic _ (Module.End.finite_hasEigenvalue A) det
    (denominator det change) (spectralStep det change) r eig

theorem commute (det : 0 < a*d-b*c) (change : Compare A S a b c d)
    (sym : A.IsSymmetric) : A.comp S = S.comp A := by
  apply (sym.eigenvectorBasis rfl).toBasis.ext
  intro i
  let r : ℝ := sym.eigenvalues rfl i
  let x := (sym.eigenvectorBasis rfl) i
  have eig : Module.End.HasEigenvector A r x := sym.hasEigenvector_eigenvectorBasis rfl i
  have fix := finiteFixed _ (Module.End.finite_hasEigenvalue A) _
    (ordered _ det (denominator det change)) (spectralStep det change) r
    (Module.End.hasEigenvalue_of_hasEigenvector eig)
  change A (S x) = S (A x)
  rw [(eigenTransport det change eig).apply_eq_smul, fix, eig.apply_eq_smul, map_smul]

theorem twoValues (det : 0 < a*d-b*c) (mix : b ≠ 0)
    (change : Compare A S a b c d) (sym : A.IsSymmetric)
    (T : V →ₗ[ℝ] V) (noncomm : A.comp T ≠ T.comp A) :
    ∃ x y : ℝ, x < y ∧ ∀ r, Module.End.HasEigenvalue A r ↔ r = x ∨ r = y := by
  obtain ⟨v,hv⟩ := DFunLike.ne_iff.mp noncomm
  have : Nontrivial V := ⟨_,_,hv⟩
  let j : Fin (Module.finrank ℝ V) := ⟨0,Module.finrank_pos⟩
  let x : ℝ := sym.eigenvalues rfl j
  have ex : Module.End.HasEigenvalue A x := sym.hasEigenvalue_eigenvalues rfl j
  have diff : ∃ y, Module.End.HasEigenvalue A y ∧ y ≠ x := by
    by_contra bad
    have scalar : A = x • LinearMap.id := by
      apply (sym.eigenvectorBasis rfl).toBasis.ext
      intro i
      let z := (sym.eigenvectorBasis rfl) i
      let y : ℝ := sym.eigenvalues rfl i
      have ey : Module.End.HasEigenvalue A y := sym.hasEigenvalue_eigenvalues rfl i
      have eq : y = x := by
        by_contra h
        exact bad ⟨y,ey,h⟩
      change A z = x • z
      rw [← eq]
      exact sym.apply_eigenvectorBasis rfl i
    apply noncomm
    rw [scalar]
    ext z
    simp
  obtain ⟨y,ey,ne⟩ := diff
  have quad := spectralQuadratic det change
  have sum : b*(x+y) + (a-d) = 0 := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr ne)
    linarith only [quad x ex,quad y ey]
  have exactPair (r : ℝ) : Module.End.HasEigenvalue A r ↔ r = x ∨ r = y := by
    constructor
    · intro er
      have e : b * ((r-x)*(r-y)) = 0 := by
        linarith only [quad r er,quad x ex,congrArg (fun z => (r-x)*z) sum]
      simpa only [mul_eq_zero, sub_eq_zero] using (mul_eq_zero.mp e).resolve_left mix
    · rintro (rfl|rfl)
      · exact ex
      · exact ey
  rcases ne.lt_or_gt with h|h
  · exact ⟨y,x,h,fun r => (exactPair r).trans or_comm⟩
  · exact ⟨x,y,h,exactPair⟩

omit [FiniteDimensional ℝ V] in
theorem gain {r : ℝ} (change : Compare A S a b c d)
    (x y : V) (eig : A x = r • x) :
    ⟪S y,S x⟫_ℝ = (a+b*r)*⟪y,x⟫_ℝ := by
  rw [change.1, eig, real_inner_smul_right]
  ring

theorem centered {t q : ℝ} (qp : 0 < q) (sym : A.IsSymmetric)
    (signs : ∀ r, Module.End.HasEigenvalue A r → r = t-q ∨ r = t+q)
    (G : V →ₗ[ℝ] V) (definition : ∀ x, A x = t • x + q • G x) :
    G.comp G = LinearMap.id := by
  apply (sym.eigenvectorBasis rfl).toBasis.ext
  intro i
  let r : ℝ := sym.eigenvalues rfl i
  let x := (sym.eigenvectorBasis rfl) i
  have eig : Module.End.HasEigenvalue A r := sym.hasEigenvalue_eigenvalues rfl i
  have act : A x = r • x := sym.apply_eigenvectorBasis rfl i
  have h := definition x
  rw [act] at h
  change G (G x) = x
  rcases signs r eig with eq|eq
  · have e : G x = -x := by
      apply (smul_right_inj qp.ne').mp
      rw [smul_neg]
      rw [eq,sub_smul,sub_eq_add_neg] at h
      exact (add_left_cancel h).symm
    rw [e,map_neg,e,neg_neg]
  · have e : G x = x := by
      rw [eq,add_smul] at h
      exact (smul_right_inj qp.ne').mp (add_left_cancel h).symm
    rw [e,e]

/- Both eigenvalues are centered here as a consequence of the separate
   cross-direction argument. The reciprocal gain is an additional input. -/
theorem boost (det : 0 < a*d-b*c) (change : Compare A S a b c d)
    {q : ℝ} (qp : 0 < q)
    (plus : Module.End.HasEigenvalue A q) (minus : Module.End.HasEigenvalue A (-q))
    (recip : (a+b*q)*(a-b*q) = 1) :
    d = a ∧ c = b*q^2 ∧ 0 < a ∧ a^2 - (b*q)^2 = 1 := by
  have p := spectralQuadratic det change q plus
  have n := spectralQuadratic det change (-q) minus
  have eq : d = a := by
    apply mul_left_cancel₀ qp.ne'
    linarith only [p,n]
  refine ⟨eq,?_,?_,?_⟩
  · linarith only [p,n]
  · linarith only [denominator det change q plus, denominator det change (-q) minus]
  · linarith only [recip]

theorem preserves (a u x y : ℝ) (unit : a^2 - u^2 = 1) :
    (a*x + u*y)^2 - (u*x + a*y)^2 = x^2 - y^2 := by
  linarith only [congrArg (fun t => t*(x^2-y^2)) unit]


/- If a mixed anticommutator is scalar plus an offset along the first
   involution, commuting with the second forces that offset to vanish. -/
omit [FiniteDimensional ℝ V] in
theorem noOffset (G H : V →ₗ[ℝ] V) (noncomm : G.comp H ≠ H.comp G)
    (hh : ∀ x, H (H x) = x) {u v : ℝ}
    (mix : ∀ x, G (H x) + H (G x) = u • x + v • G x) : v = 0 := by
  by_contra bad
  apply noncomm
  apply LinearMap.ext
  intro x
  have p := mix (H x)
  have q := congrArg H (mix x)
  rw [hh] at p
  rw [map_add,map_add,hh,map_smul,map_smul,add_comm (H (G (H x)))] at q
  exact smul_right_injective V bad (add_left_cancel (p.symm.trans q))

omit [FiniteDimensional ℝ V] in
theorem notParallel (G H : V →ₗ[ℝ] V) (noncomm : G.comp H ≠ H.comp G)
    (gg : ∀ x, G (G x) = x) (hh : ∀ x, H (H x) = x)
    (g : G.IsSymmetric) (h : H.IsSymmetric) {u : ℝ}
    (mix : ∀ x, G (H x) + H (G x) = (2*u) • x) : u^2 ≠ 1 := by
  intro sq
  apply noncomm
  have prop (x : V) : G x = u • H x := by
    have eq : ⟪x,G (H x) + H (G x)⟫_ℝ = ⟪x,(2*u) • x⟫_ℝ := by rw [mix]
    rw [inner_add_right, ← g x (H x), ← h x (G x), real_inner_smul_right] at eq
    apply sub_eq_zero.mp
    apply (inner_self_eq_zero (𝕜 := ℝ)).mp
    rw [inner_sub_left, inner_sub_right, inner_sub_right, real_inner_smul_right,
      real_inner_smul_left, real_inner_smul_left, real_inner_smul_right,
      g x (G x), gg, h x (H x), hh]
    linarith only [congrArg (fun z => u*z) eq, congrArg (fun z => z*⟪x,x⟫_ℝ) sq]
  apply LinearMap.ext
  intro x
  change G (H x) = H (G x)
  rw [prop,prop,map_smul]

theorem vanishShifts {qi qj ti tj p r u : ℝ} (qiPos : 0 < qi) (qjPos : 0 < qj)
    (offij : p*ti - tj = 0) (offji : r*tj - ti = 0)
    (agreeij : p*qi = u*qj) (agreeji : r*qj = u*qi)
    (nonpar : u^2 ≠ 1) : ti = 0 ∧ tj = 0 := by
  have e : p*r = u^2 := by
    apply mul_right_cancel₀ (mul_pos qiPos qjPos).ne'
    calc
      p*r*(qi*qj) = (p*qi)*(r*qj) := by ring
      _ = u^2*(qi*qj) := by rw [agreeij,agreeji]; ring
  have z : (u^2 - 1)*ti = 0 := by
    rw [← e]
    linarith only [offji,congrArg (fun x => r*x) offij]
  have t := (mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr nonpar)
  rw [t,mul_zero] at offij
  exact ⟨t,by linarith only [offij]⟩

end
end UnknownFrame

#print axioms UnknownFrame.ordered
#print axioms UnknownFrame.finiteFixed
#print axioms UnknownFrame.quadratic
#print axioms UnknownFrame.injective
#print axioms UnknownFrame.denominator
#print axioms UnknownFrame.eigenTransport
#print axioms UnknownFrame.spectralStep
#print axioms UnknownFrame.spectralQuadratic
#print axioms UnknownFrame.commute
#print axioms UnknownFrame.twoValues
#print axioms UnknownFrame.gain
#print axioms UnknownFrame.centered
#print axioms UnknownFrame.boost
#print axioms UnknownFrame.preserves
#print axioms UnknownFrame.noOffset
#print axioms UnknownFrame.notParallel
#print axioms UnknownFrame.vanishShifts
