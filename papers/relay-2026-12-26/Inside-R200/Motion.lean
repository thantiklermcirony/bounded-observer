import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
open Set Filter Topology
noncomputable section
namespace Motion

abbrev V := Fin 3 → ℝ
abbrev Op := V →L[ℝ] V
abbrev I₃ : Op := ContinuousLinearMap.id ℝ V

variable {U : Set V} {Y : V → V} {l : V → ℝ}

theorem scalar_flat (ho : IsOpen U)
    (dy : ∀ p ∈ U, HasFDerivAt Y (l p • I₃) p)
    (dl : ∀ p ∈ U, DifferentiableAt ℝ l p) (p : V) (hp : p ∈ U) :
    fderiv ℝ l p = 0 := by
  let a := fderiv ℝ l p
  have h : ∀ᶠ x in 𝓝 p, HasFDerivAt Y (l x • I₃) x :=
    eventually_of_mem (ho.mem_nhds hp) fun x hx => dy x hx
  have dh : HasFDerivAt (fun x => l x • I₃) (a.smulRight I₃) p :=
    (dl p hp).hasFDerivAt.smul_const I₃
  have commute (x y : V) : a x • y = a y • x :=
    second_derivative_symmetric_of_eventually h dh x y
  let u : V := ![1,0,0]
  let v : V := ![0,1,0]
  have hu : a u = 0 := by
    have hh := congrFun (commute u v) 1
    simpa [u,v] using hh
  apply ContinuousLinearMap.ext
  intro x
  have hx := congrFun (commute x u) 0
  simpa [hu,u] using hx

theorem rigid (ho : IsOpen U) (hc : IsPreconnected U)
    (dy : ∀ p ∈ U, HasFDerivAt Y (l p • I₃) p)
    (dl : ∀ p ∈ U, DifferentiableAt ℝ l p) (r : V) (hr : r ∈ U) :
    ∀ p ∈ U, l p = l r ∧ Y p - l r • p = Y r - l r • r := by
  have con : ∀ p ∈ U, l p = l r := fun p hp =>
    ho.is_const_of_fderiv_eq_zero hc
      (fun x hx => (dl x hx).differentiableWithinAt)
      (scalar_flat ho dy dl) hp hr
  have z (x : V) (hx : x ∈ U) :
      HasFDerivAt (fun p => Y p - l r • p) (0 : Op) x := by
    have h := dy x hx
    rw [con x hx] at h
    simpa using h.sub ((hasFDerivAt_id (𝕜 := ℝ) x).const_smul (l r))
  exact fun p hp => ⟨con p hp, ho.is_const_of_fderiv_eq_zero hc
    (fun x hx => (z x hx).differentiableAt.differentiableWithinAt)
    (fun x hx => (z x hx).fderiv) hp hr⟩

def eu (x y : V) := x 0*y 0+x 1*y 1+x 2*y 2

theorem gamma_slope {g : V → ℝ} (ho : IsOpen U)
    (unit : ∀ x ∈ U, (g x)^2 = 1+eu (Y x) (Y x)) (p : V) (hp : p ∈ U)
    (dg : DifferentiableAt ℝ g p) (dy : DifferentiableAt ℝ Y p) (z : V) :
    g p * fderiv ℝ g p z = eu (Y p) (fderiv ℝ Y p z) := by
  have co (i : Fin 3) := (hasFDerivAt_apply (𝕜:=ℝ) i (Y p)).comp p dy.hasFDerivAt
  have right := (hasFDerivAt_const (𝕜:=ℝ) (1 : ℝ) p).add
    ((((co 0).mul (co 0)).add ((co 1).mul (co 1))).add ((co 2).mul (co 2)))
  have h := dg.hasFDerivAt.pow 2
  have hh := h.unique (right.congr_of_eventuallyEq
    (eventually_of_mem (ho.mem_nhds hp) (fun x hx => unit x hx)))
  have ev := DFunLike.congr_fun hh z
  simp [eu] at ev ⊢
  linarith

abbrev Form := V →ₗ[ℝ] V →ₗ[ℝ] ℝ

theorem scalar {A : Op} {H : Form} {c : ℝ}
    (pos : ∀ x, x ≠ 0 → 0 < H x x)
    (sym : ∀ x y, H x y = H y x)
    (mix : ∀ x y, H x (A y) = H y (A x))
    (record : ∀ x, H x (A x) = c * H x x) : A = c • I₃ := by
  have cross (x y : V) : H x (A y) = c * H x y := by
    have h := record (x+y)
    simp only [map_add, LinearMap.add_apply] at h
    linarith [record x, record y, mix x y, congrArg (c * ·) (sym x y)]
  apply ContinuousLinearMap.ext
  intro x
  change A x = c • x
  apply sub_eq_zero.mp
  by_contra hn
  let y := A x - c • x
  have hy := pos y hn
  change 0 < H y (A x-c • x) at hy
  rw [map_sub, map_smul, smul_eq_mul, cross] at hy
  linarith

-- A common mass and a single choice of momentum and energy origins.
theorem recover {g E : V → ℝ} {H : V → Form}
    (ho : IsOpen U) (hc : IsPreconnected U)
    (dy : ∀ p ∈ U, DifferentiableAt ℝ Y p)
    (dg : ∀ p ∈ U, DifferentiableAt ℝ g p)
    (de : ∀ p ∈ U, DifferentiableAt ℝ E p)
    (dl : ∀ p ∈ U, DifferentiableAt ℝ l p)
    (scale : ∀ p ∈ U, 0 < l p)
    (time : ∀ p ∈ U, 0 < g p)
    (unit : ∀ p ∈ U, (g p)^2 = 1+eu (Y p) (Y p))
    (group : ∀ p ∈ U, ∀ z : V, g p * fderiv ℝ E p z = eu (Y p) z)
    (pos : ∀ p ∈ U, ∀ x, x ≠ 0 → 0 < H p x x)
    (sym : ∀ p ∈ U, ∀ x y, H p x y = H p y x)
    (mix : ∀ p ∈ U, ∀ x y, H p x (fderiv ℝ Y p y) = H p y (fderiv ℝ Y p x))
    (records : ∀ p ∈ U, ∀ x, H p x (fderiv ℝ Y p x) = l p * H p x x)
    (r : V) (hr : r ∈ U) :
    ∃ (m b : ℝ) (a : V), 0 < m ∧ ∀ p ∈ U, p-a=m • Y p ∧ E p-b=m*g p ∧
      0 < E p-b ∧ (E p-b)^2 = m^2+eu (p-a) (p-a) := by
  have d (p : V) (hp : p ∈ U) : HasFDerivAt Y (l p • I₃) p := by
    have iden := scalar (pos p hp) (sym p hp) (mix p hp) (records p hp)
    rw [← iden]
    exact (dy p hp).hasFDerivAt
  have single := rigid ho hc d dl r hr
  let m := (l r)⁻¹
  have lm : 0 < m := inv_pos.mpr (scale r hr)
  have prod : m*l r = 1 := inv_mul_cancel₀ (scale r hr).ne'
  have grad (p : V) (hp : p ∈ U) (z : V) :
      fderiv ℝ E p z = m * fderiv ℝ g p z := by
    have hh := gamma_slope ho unit p hp (dg p hp) (dy p hp) z
    rw [(d p hp).fderiv,(single p hp).1] at hh
    have eq : g p*fderiv ℝ g p z = l r * eu (Y p) z := by
      rw [hh]
      change eu (Y p) (l r • z) = _
      simp [eu]
      ring
    apply mul_left_cancel₀ (time p hp).ne'
    rw [group p hp, ← mul_assoc, mul_comm (g p) m, mul_assoc,eq, ← mul_assoc,prod,one_mul]
  have z (p : V) (hp : p ∈ U) :
      HasFDerivAt (fun x => E x - m*g x) (0 : V →L[ℝ] ℝ) p := by
    have df := (de p hp).hasFDerivAt.sub ((dg p hp).hasFDerivAt.const_smul m)
    have dz : fderiv ℝ E p - m • fderiv ℝ g p = 0 := by
      ext x
      exact sub_eq_zero.mpr (grad p hp x)
    rw [dz] at df
    exact df
  refine ⟨m,E r-m*g r,r-m • Y r,lm,?_⟩
  intro p hp
  have same := ho.is_const_of_fderiv_eq_zero hc
    (fun x hx => (z x hx).differentiableAt.differentiableWithinAt)
    (fun x hx => (z x hx).fderiv) hp hr
  have h1 : p-(r-m • Y r)=m • Y p := by
    have hh := congrArg (fun x : V => m • x) (single p hp).2
    simp only [smul_sub,smul_smul,prod,one_smul] at hh
    ext i
    have eq := congrFun hh i
    simp only [Pi.sub_apply] at eq ⊢
    linarith
  have h2 : E p-(E r-m*g r)=m*g p := by
    change E p-m*g p=E r-m*g r at same
    linarith
  refine ⟨h1,h2,by rw [h2]; exact mul_pos lm (time p hp),?_⟩
  rw [h1,h2,mul_pow,unit p hp]
  simp [eu]
  ring

#print axioms scalar_flat
#print axioms rigid
#print axioms gamma_slope
#print axioms scalar
#print axioms recover
end Motion
