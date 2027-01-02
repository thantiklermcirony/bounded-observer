import Mathlib

/- No norm or scalar product is supplied on the real space V of directions. -/
noncomputable section
open Module Complex
open scoped InnerProductSpace
namespace Direction
variable {V E F : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]

def flight (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) : V →ₗ[ℝ] E where
  toFun u := K u p
  map_add' u v := by simp
  map_smul' t u := by simp

def chart (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) : (V × ℝ) →ₗ[ℝ] E :=
  (flight K p).coprod ((LinearMap.id : ℝ →ₗ[ℝ] ℝ).smulRight (I • p))

def Regular (K : V →ₗ[ℝ] E →ₗ[ℂ] E) : Prop :=
  ∀ u : V, u ≠ 0 → Function.Injective (K u)

def Straight (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) : Prop :=
  ∀ u : V, ∃ c : ℂ, K u (K u p) = c • p

omit [FiniteDimensional ℝ V] [FiniteDimensional ℂ E] in
theorem chart_inj (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0)
    (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) :
    Function.Injective (chart K p) := by
  apply (injective_iff_map_eq_zero _).mpr
  rintro ⟨u,t⟩ h
  change K u p + t • (I • p) = 0 at h
  rw [← Complex.coe_smul, smul_smul] at h
  have he : K u p = -((t : ℂ) * I) • p := by
    rw [neg_smul]
    exact eq_neg_of_add_eq_zero_left h
  have e := hs u p p
  rw [he, inner_smul_left, inner_smul_right] at e
  have hne : ⟪p,p⟫_ℂ ≠ 0 := inner_self_ne_zero.mpr hp
  have hk := mul_right_cancel₀ hne e
  have ht : t = 0 := by
    have hd := congrArg Complex.im hk
    simp at hd
    linarith
  subst t
  simp at h
  have hu : u = 0 := by
    by_contra hh
    exact hp (hr u hh (h.trans (map_zero _).symm))
  simp [hu]

theorem count (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0)
    (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) :
    finrank ℝ V + 1 ≤ 2 * finrank ℂ E := by
  have h := LinearMap.finrank_le_finrank_of_injective (chart_inj K p hp hs hr)
  rw [finrank_prod,finrank_self,← finrank_mul_finrank ℝ ℂ E,Complex.finrank_real_complex] at h
  exact h

omit [FiniteDimensional ℝ V] [FiniteDimensional ℂ E] in
theorem polar (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (ha : Straight K p) (u v : V) :
    ∃ c : ℂ, K u (K v p) + K v (K u p) = c • p := by
  obtain ⟨x,hx⟩ := ha u
  obtain ⟨y,hy⟩ := ha v
  obtain ⟨z,hz⟩ := ha (u+v)
  refine ⟨z-x-y,?_⟩
  simp only [map_add,LinearMap.add_apply,hx,hy] at hz
  rw [sub_smul,sub_smul,← hz]
  abel

theorem onto (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0)
    (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K)
    (hc : 2 * finrank ℂ E = finrank ℝ V + 1) :
    Function.Surjective (chart K p) := by
  have eq : finrank ℝ (V × ℝ) = finrank ℝ E := by
    rw [finrank_prod,finrank_self,← finrank_mul_finrank ℝ ℂ E,Complex.finrank_real_complex,hc]
  exact (LinearMap.injective_iff_surjective_of_finrank_eq_finrank eq).mp
    (chart_inj K p hp hs hr)

theorem collision (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0)
    (hr : Regular K) (hd : 2 ≤ finrank ℝ V)
    (hc : 2 * finrank ℂ E = finrank ℝ V + 1) :
    ∃ u w : V, u ≠ 0 ∧ K u p + I • K w p = 0 := by
  let T : V × V →ₗ[ℝ] E := (flight K p).coprod (I • flight K p)
  have hlt : finrank ℝ E < finrank ℝ (V × V) := by
    rw [finrank_prod,← finrank_mul_finrank ℝ ℂ E,Complex.finrank_real_complex,hc]
    omega
  obtain ⟨⟨u,w⟩,ht,hw⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (LinearMap.ker_ne_bot_of_finrank_lt (f := T) hlt)
  change K u p + I • K w p = 0 at ht
  refine ⟨u,w,?_,ht⟩
  rintro rfl
  simp at ht
  apply hw
  have hz : w = 0 := by
    by_contra hh
    exact hp (hr w hh (ht.trans (map_zero _).symm))
  simp [hz]

omit [FiniteDimensional ℝ V] [FiniteDimensional ℂ E] in
theorem chart_full (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E)
    (ho : Function.Surjective (chart K p)) (D : E →ₗ[ℂ] E)
    (hf : ∀ v, ∃ a : ℂ, D (K v p) = a • p) (x : E) :
    ∃ c : ℂ, D x = c • p := by
  obtain ⟨⟨v,t⟩,hv⟩ := ho p
  change K v p + t • (I • p) = p at hv
  rw [← Complex.coe_smul,smul_smul] at hv
  have hz : K v p = (1 - (t : ℂ) * I) • p := by
    rw [sub_smul,one_smul]
    exact eq_sub_of_add_eq hv
  have hn : 1 - (t : ℂ) * I ≠ 0 := by
    intro h
    have hi := congrArg Complex.re h
    simp at hi
  obtain ⟨a,ha⟩ := hf v
  rw [hz,map_smul] at ha
  have hdp : D p = ((1 - (t : ℂ) * I)⁻¹ * a) • p := by
    rw [← smul_smul,← ha,inv_smul_smul₀ hn]
  obtain ⟨⟨z,r⟩,hxr⟩ := ho x
  change K z p + r • (I • p) = x at hxr
  obtain ⟨b,hb⟩ := hf z
  rw [← hxr,← Complex.coe_smul,map_add,map_smul,map_smul,hb,hdp,
    smul_smul,smul_smul,← add_smul]
  exact ⟨_,rfl⟩

omit [FiniteDimensional ℝ V] [FiniteDimensional ℂ E] in
theorem one_line (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (ha : Straight K p)
    (ho : Function.Surjective (chart K p)) (u w : V) (ht : K u p + I • K w p = 0)
    (x : E) : ∃ c : ℂ, (K u + I • K w) x = c • p := by
  apply chart_full K p ho
  intro v
  obtain ⟨a,h⟩ := polar K p ha u v
  obtain ⟨b,l⟩ := polar K p ha w v
  refine ⟨a+I*b,?_⟩
  rw [LinearMap.add_apply,LinearMap.smul_apply,add_smul,← smul_smul,← h,← l,smul_add]
  have hh := congrArg (K v) ht
  rw [map_add,map_smul,map_zero] at hh
  rw [add_add_add_comm,hh,add_zero]

theorem small (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (p : E) (hp : p ≠ 0)
    (hs : ∀ u, (K u).IsSymmetric) (hr : Regular K) (ha : Straight K p)
    (hd : 2 ≤ finrank ℝ V) (hc : 2 * finrank ℂ E = finrank ℝ V + 1) :
    finrank ℂ E ≤ 2 := by
  obtain ⟨u,w,hu,hw⟩ := collision K p hp hr hd hc
  have ho := onto K p hp hs hr hc
  let D : E →ₗ[ℂ] E := K u + I • K w
  let P : E →ₗ[ℂ] ℂ := innerₛₗ ℂ p
  let T := P.prod (P.comp D)
  have hi : Function.Injective T := by
    apply (injective_iff_map_eq_zero _).mpr
    intro x hx
    have hx1 : ⟪p,x⟫_ℂ = 0 := congrArg Prod.fst hx
    have hx2 : ⟪p,D x⟫_ℂ = 0 := congrArg Prod.snd hx
    have he : D x = 0 := by
      obtain ⟨c,hh⟩ := one_line K p ha ho u w hw x
      change D x = c • p at hh
      rw [hh,inner_smul_right] at hx2
      rw [hh,(mul_eq_zero.mp hx2).resolve_right (inner_self_ne_zero.mpr hp),zero_smul]
    have hf : K u x - I • K w x = 0 := by
      have ho' : ∀ y, ⟪K u x - I • K w x,y⟫_ℂ = 0 := by
        intro y
        have h : ⟪x,D y⟫_ℂ = 0 := by
          obtain ⟨c,hh⟩ := one_line K p ha ho u w hw y
          change D y = c • p at hh
          rw [hh,inner_smul_right,inner_eq_zero_symm.mp hx1,mul_zero]
        change ⟪x,K u y + I • K w y⟫_ℂ = 0 at h
        rw [inner_add_right,inner_smul_right] at h
        rw [inner_sub_left,inner_smul_left,Complex.conj_I,neg_mul,sub_neg_eq_add,
          hs u x y,hs w x y]
        exact h
      exact inner_self_eq_zero.mp (ho' _)
    change K u x + I • K w x = 0 at he
    rw [sub_eq_zero.mp hf] at he
    rw [← two_smul ℂ] at he
    have hh := (smul_eq_zero.mp he).resolve_left (by norm_num)
    apply hr u hu
    rw [sub_eq_zero.mp hf,hh,map_zero]
  have hi' := LinearMap.finrank_le_finrank_of_injective hi
  rw [finrank_prod,finrank_self] at hi'
  exact hi'

theorem two_records (K : V →ₗ[ℝ] E →ₗ[ℂ] E) (J : V →ₗ[ℝ] F →ₗ[ℂ] F)
    (p : E) (q : F) (hp : p ≠ 0) (hq : q ≠ 0)
    (hs : ∀ u, (K u).IsSymmetric) (hj : ∀ u, (J u).IsSymmetric)
    (hr : Regular K) (hj' : Regular J) (ha : Straight K p)
    (hd : 2 ≤ finrank ℝ V)
    (budget : finrank ℂ E + finrank ℂ F ≤ finrank ℝ V + 1) :
    finrank ℝ V = 3 ∧ finrank ℂ E = 2 ∧ finrank ℂ F = 2 := by
  have h₁ := count K p hp hs hr
  have h₂ := count J q hq hj hj'
  have he := small K p hp hs hr ha hd (by omega)
  omega

end Direction
end

#print axioms Direction.chart_inj
#print axioms Direction.count
#print axioms Direction.polar
#print axioms Direction.onto
#print axioms Direction.collision
#print axioms Direction.chart_full
#print axioms Direction.one_line
#print axioms Direction.small
#print axioms Direction.two_records
