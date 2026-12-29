import Mathlib

/-! R376. Extremality from the third signed correlation in a contraction model. -/
namespace Force376
open scoped InnerProductSpace
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E]

def Short (U : Module.End ℝ E) : Prop := ∀ w, ‖U w‖^2 ≤ ‖w‖^2

def H (U : Module.End ℝ E) (w : E) : E := (1/2 : ℝ) • (w + U w)

def X (U V : Module.End ℝ E) (u : E) : E := V (H U u)

def Y (U V : Module.End ℝ E) (u : E) : E :=
  LinearMap.adjoint V (H (LinearMap.adjoint U) u)

def a (U : Module.End ℝ E) (u : E) : ℝ := ⟪u,H U u⟫_ℝ

def c (U V : Module.End ℝ E) (u : E) : ℝ :=
  ⟪u,H U (V (H U (V (H U u))))⟫_ℝ

variable {U V : Module.End ℝ E} {u : E}

theorem short_adjoint (h : Short U) : Short (LinearMap.adjoint U) := by
  intro w
  have hn := sq_nonneg ‖w - U (LinearMap.adjoint U w)‖
  rw [norm_sub_sq_real, ← LinearMap.adjoint_inner_left, real_inner_self_eq_norm_sq] at hn
  linarith only [hn, h (LinearMap.adjoint U w)]

theorem adjoint_fix (hv : Short V) (hf : V u = u) :
    LinearMap.adjoint V u = u := by
  rw [← sub_eq_zero, ← norm_eq_zero, ← sq_eq_zero_iff, norm_sub_sq_real,
      LinearMap.adjoint_inner_left, hf, real_inner_self_eq_norm_sq]
  have hh := sq_nonneg ‖LinearMap.adjoint V u - u‖
  rw [norm_sub_sq_real, LinearMap.adjoint_inner_left, hf, real_inner_self_eq_norm_sq] at hh
  linarith only [short_adjoint hv u, hh]

omit [FiniteDimensional ℝ E] in
theorem h_norm (hU : Short U) (w : E) : ‖H U w‖^2 ≤ a U w := by
  unfold a H
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0:ℝ) < 1/2),
      mul_pow, norm_add_sq_real, real_inner_smul_right, inner_add_right,
      real_inner_self_eq_norm_sq]
  linarith only [hU w]

omit [FiniteDimensional ℝ E] in
theorem x_norm (hU : Short U) (hv : Short V) (w : E) :
    ‖X U V w‖^2 ≤ a U w :=
  (hv _).trans (h_norm hU w)

theorem y_norm (hU : Short U) (hv : Short V) (w : E) :
    ‖Y U V w‖^2 ≤ a U w := by
  have hh : a (LinearMap.adjoint U) w = a U w := by
    simp only [a,H,real_inner_smul_right,inner_add_right,LinearMap.adjoint_inner_right]
    rw [real_inner_comm w (U w)]
  exact (x_norm (short_adjoint hU) (short_adjoint hv) w).trans_eq hh

theorem y_inner (U V : Module.End ℝ E) (u w : E) :
    ⟪Y U V u,w⟫_ℝ = ⟪u,H U (V w)⟫_ℝ := by
  simp only [Y,H,LinearMap.adjoint_inner_left,real_inner_smul_left,
    real_inner_smul_right,inner_add_left,inner_add_right]

theorem x_first (U : Module.End ℝ E) (hv : Short V) (hf : V u = u) :
    ⟪X U V u,u⟫_ℝ = a U u := by
  rw [real_inner_comm, X, ← LinearMap.adjoint_inner_left, adjoint_fix hv hf]
  rfl

theorem y_first (U : Module.End ℝ E) (hf : V u = u) :
    ⟪Y U V u,u⟫_ℝ = a U u := by
  rw [y_inner, hf]
  rfl

theorem third (U V : Module.End ℝ E) (u : E) :
    2 * c U V u = ⟪Y U V u,X U V u⟫_ℝ + ⟪Y U V u,U (X U V u)⟫_ℝ := by
  have hh : c U V u = ⟪Y U V u,H U (X U V u)⟫_ℝ := by rw [y_inner]; rfl
  rw [hh, H, real_inner_smul_right, inner_add_right]
  ring

theorem squares (U : Module.End ℝ E) (hv : Short V) (hf : V u = u) (hu : ‖u‖^2 = 1) :
    1 + 4 * c U V u =
      ‖X U V u + Y U V u - u‖^2 + ‖Y U V u + U (X U V u)‖^2 +
      2 * (a U u - ‖X U V u‖^2) + 2 * (a U u - ‖Y U V u‖^2) +
      (‖X U V u‖^2 - ‖U (X U V u)‖^2) := by
  rw [norm_sub_sq_real, norm_add_sq_real, norm_add_sq_real, inner_add_left, hu,
    x_first U hv hf, y_first U hf, real_inner_comm (Y U V u) (X U V u)]
  linarith only [third U V u]

theorem deficit (hU : Short U) (hv : Short V) (hf : V u = u) (hu : ‖u‖^2 = 1) :
    ‖X U V u + Y U V u - u‖^2 + ‖Y U V u + U (X U V u)‖^2 ≤ 1 + 4 * c U V u := by
  rw [squares U hv hf hu]
  linarith only [x_norm hU hv u, y_norm hU hv u, hU (X U V u)]

theorem bound (hU : Short U) (hv : Short V) (hf : V u = u) (hu : ‖u‖^2 = 1) :
    -(1/4) ≤ c U V u := by
  linarith only [deficit hU hv hf hu, sq_nonneg ‖X U V u + Y U V u - u‖,
    sq_nonneg ‖Y U V u + U (X U V u)‖]

theorem endpoint (hU : Short U) (hv : Short V) (hf : V u = u)
    (hu : ‖u‖^2 = 1) (hc : c U V u = -(1/4)) :
    X U V u + Y U V u = u ∧ U (X U V u) = -Y U V u := by
  have hd := deficit hU hv hf hu
  have h1 : ‖X U V u + Y U V u - u‖^2 = 0 := by
    linarith only [hd,hc,sq_nonneg ‖X U V u + Y U V u - u‖,sq_nonneg ‖Y U V u + U (X U V u)‖]
  have h2 : ‖Y U V u + U (X U V u)‖^2 = 0 := by
    linarith only [hd,hc,sq_nonneg ‖X U V u + Y U V u - u‖,sq_nonneg ‖Y U V u + U (X U V u)‖]
  refine ⟨sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h1)),?_⟩
  rw [eq_neg_iff_add_eq_zero,add_comm]
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp h2)

theorem orbit (hf : V u = u) (h1 : X U V u + Y U V u = u)
    (h2 : U (X U V u) = -Y U V u) :
    U (V (U u)) = V (U u) - U u - u := by
  have h3 : U (X U V u) = X U V u - u := by
    rw [h2, eq_sub_iff_add_eq]
    exact (neg_add_eq_iff_eq_add.mpr (by rw [add_comm]; exact h1.symm))
  simp only [X, H, map_smul, map_add, hf] at h3
  linear_combination (norm := module) 2 • h3

theorem fixed_partner (hU : Short U) (hv : Short V) (hf : V u = u)
    (hr : U (V (U u)) = V (U u) - U u - u) : V (U u) = U u := by
  have h := (hU (V (U u))).trans ((hv (U u)).trans (hU u))
  rw [hr,norm_sub_sq_real,inner_sub_left,← LinearMap.adjoint_inner_right,
    adjoint_fix hv hf,sub_self] at h
  rw [← sub_eq_zero, ← norm_eq_zero, ← sq_eq_zero_iff]
  linarith only [h,sq_nonneg ‖V (U u)-U u‖]

theorem lock (hU : Short U) (hv : Short V) (hf : V u = u)
    (hu : ‖u‖^2 = 1) (hc : c U V u = -(1/4)) :
    U (U u) = -u ∧ V (U u) = U u := by
  obtain ⟨h1,h2⟩ := endpoint hU hv hf hu hc
  have hr := orbit hf h1 h2
  have hp := fixed_partner hU hv hf hr
  rw [hp,sub_self,zero_sub] at hr
  exact ⟨hr,hp⟩

omit [FiniteDimensional ℝ E] in
theorem perpendicular (hU : Short U) (hr : U (U u) = -u) :
    ⟪u,U u⟫_ℝ = 0 := by
  have h1 := hU (u + U u)
  have h2 := hU (u - U u)
  rw [map_add, hr, ← sub_eq_add_neg, norm_sub_sq_real, norm_add_sq_real,
    real_inner_comm u (U u)] at h1
  rw [map_sub, hr, sub_neg_eq_add, norm_add_sq_real, norm_sub_sq_real,
    real_inner_comm u (U u)] at h2
  linarith only [h1,h2]

omit [FiniteDimensional ℝ E] in
theorem converse (hU : Short U) (hf : V u = u) (hu : ‖u‖^2 = 1)
    (hr : U (U u) = -u) (hp : V (U u) = U u) : c U V u = -(1/4) := by
  have he : H U (V (H U (V (H U u)))) = (1/4 : ℝ) • (U u - u) := by
    simp only [H,map_smul,map_add,map_neg,hf,hp,hr]
    module
  rw [c, he, real_inner_smul_right, inner_sub_right, perpendicular hU hr,
    real_inner_self_eq_norm_sq, hu]
  norm_num

theorem characterization (hU : Short U) (hv : Short V) (hf : V u = u)
    (hu : ‖u‖^2 = 1) : c U V u = -(1/4) ↔ U (U u) = -u ∧ V (U u) = U u :=
  ⟨lock hU hv hf hu, fun h => converse hU hf hu h.1 h.2⟩

/-- The residual in the equation for the partner is controlled by the score. -/
theorem near_orbit (hU : Short U) (hv : Short V) (hf : V u = u)
    (hu : ‖u‖^2 = 1) :
    ‖U (V (U u)) - (V (U u) - U u - u)‖^2 ≤ 8 * (1 + 4*c U V u) := by
  let r := X U V u + Y U V u - u
  let t := Y U V u + U (X U V u)
  have hd : ‖r‖^2 + ‖t‖^2 ≤ 1 + 4*c U V u := deficit hU hv hf hu
  have he : U (V (U u)) - (V (U u) - U u - u) = (2:ℝ) • (t-r) := by
    simp only [r,t,X,H,map_smul,map_add,hf]
    module
  have hn := sq_nonneg ‖t+r‖
  rw [norm_add_sq_real] at hn
  rw [he, norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0:ℝ) < 2),
    mul_pow,norm_sub_sq_real]
  linarith only [hn,hd]

theorem near_partner (hU : Short U) (hv : Short V) (hf : V u = u)
    (hu : ‖u‖^2 = 1) :
    ‖V (U u) - U u‖^2 ≤ 8*(1 + 4*c U V u) + 2*Real.sqrt (8*(1 + 4*c U V u)) := by
  let z := V (U u) - U u
  let b := U (V (U u))
  let e := 8*(1 + 4*c U V u)
  have hd : ‖b - (z - u)‖^2 ≤ e := near_orbit hU hv hf hu
  have hbe := Real.le_sqrt_of_sq_le hd
  have hb : ‖b‖^2 ≤ 1 := (hU (V (U u))).trans ((hv _).trans ((hU u).trans_eq hu))
  have hb1 : ‖b‖ ≤ 1 := by nlinarith only [hb]
  have he : 0 ≤ e := le_trans (sq_nonneg _) hd
  have h3 : ‖z-u‖ ≤ Real.sqrt e + 1 := by
    have h4 := norm_sub_le b (b - (z - u))
    rw [sub_sub_cancel] at h4
    linarith only [h4,hbe,hb1]
  have h5 := pow_le_pow_left₀ (norm_nonneg _) h3 2
  have h6 : ⟪z,u⟫_ℝ = 0 := by
    rw [show z = V (U u) - U u from rfl, inner_sub_left, ← LinearMap.adjoint_inner_right,
        adjoint_fix hv hf,sub_self]
  rw [norm_sub_sq_real, h6, hu, add_sq, Real.sq_sqrt he] at h5
  change ‖z‖^2 ≤ e + 2*Real.sqrt e
  linarith only [h5]

#print axioms short_adjoint
#print axioms adjoint_fix
#print axioms h_norm
#print axioms x_norm
#print axioms y_norm
#print axioms y_inner
#print axioms x_first
#print axioms y_first
#print axioms third
#print axioms squares
#print axioms deficit
#print axioms bound
#print axioms endpoint
#print axioms orbit
#print axioms fixed_partner
#print axioms lock
#print axioms perpendicular
#print axioms converse
#print axioms characterization
#print axioms near_orbit
#print axioms near_partner

end
end Force376
