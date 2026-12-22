import Motion

/-!
The scalar implications of the colour factors in Jets.md and the two-sector
mixtures and common electric scale in Electric.md. Those are inputs here.
-/
noncomputable section
namespace Observables

def conjugate (p : ℝ) : Prop :=
  ∀ z : ℝ, z < 1 →
    let m₁ := p + (1-p)*z
    let m₂ := p + (1-p)*z^2
    0 < 1-2*m₁+m₂ ∧ (m₂-m₁^2)/(1-2*m₁+m₂) = p

def equalCharge (w t p : ℝ) : Prop :=
  ∀ u v : ℝ,
    let m₁ := w*u+t*v
    let m₂ := w*u^2+t*v^2
    let m₃ := w*u^3+t*v^3
    let V := m₂-m₁^2
    let K := m₃-3*m₁*m₂+2*m₁^3
    0 < V → K^2/(K^2+4*V^3) = p

theorem singlet {p : ℝ} (hp : p < 1) : conjugate p := by
  intro z hz m₁ m₂
  have h : 0 < 1-2*m₁+m₂ := by
    rw [show 1-2*m₁+m₂ = (1-p)*(1-z)^2 by unfold m₁ m₂; ring]
    exact mul_pos (sub_pos.mpr hp) (pow_pos (sub_pos.mpr hz) 2)
  refine ⟨h,(div_eq_iff h.ne').mpr ?_⟩
  unfold m₁ m₂
  ring

theorem mixture {w t : ℝ} (hs : w+t = 1) : equalCharge w t ((w-t)^2) := by
  rw [show t = 1-w by linarith]
  intro u v m₁ m₂ m₃ V K h
  have d : 0 < K^2+4*V^3 := by positivity
  apply (div_eq_iff d.ne').mpr
  have var : V = w*(1-w)*(u-v)^2 := by unfold V m₁ m₂; ring
  have skew : K = w*(1-w)*(1-2*w)*(u-v)^3 := by unfold K m₁ m₂ m₃; ring
  rw [var,skew]
  ring

def gaps (n x y : ℝ) : Prop :=
  ∀ α J d : ℝ, 0 < α → 0 < J →
    let gP := α*(n+1-2/n)+d
    let gM := α*(n-1-2/n)+d
    let gₐ := n*α
    let bP := gP/(2*J)
    let bM := gM/(2*J)
    let bₐ := gₐ/(2*J)
    bP-bM = α/J ∧ 2*bₐ/(bP-bM) = n ∧
    (gP-gM)/gₐ = 2/n ∧ (gP-gM)/gₐ = 4*y/x

theorem splitting {n x y : ℝ} (hn : 0 < n) (hr : 2/n = 4*y/x) : gaps n x y := by
  intro α J d ha hj gP gM gₐ bP bM bₐ
  have e : gP-gM = 2*α := by unfold gP gM; ring
  have b : bP-bM = α/J := by
    unfold bP bM
    rw [← sub_div,e]
    ring
  have r : (gP-gM)/gₐ = 2/n := by
    rw [e]
    unfold gₐ
    field_simp
  refine ⟨b,?_,r,r.trans hr⟩
  rw [b]
  unfold bₐ gₐ
  field_simp

/-- Real n allows a continuous fit. The upper bound on x uses n ≥ 2. -/
def predict (n p : ℝ) : Prop :=
  let w := (n+1)/(2*n)
  let t := (n-1)/(2*n)
  let cF := (n^2-1)/(2*n)
  let x := n/cF
  let y := (1/2)/cF
  0 < p ∧ p < 1 ∧ (w-t)^2 = p ∧ conjugate p ∧ equalCharge w t p ∧
  2 < x ∧ (2 ≤ n → x ≤ 8/3) ∧ 0 < y ∧
  x = 2/(1-p) ∧ y = Real.sqrt p/(1-p) ∧
  p = 1-2/x ∧ p = (2*y/x)^2 ∧ x^2-2*x-4*y^2 = 0 ∧ gaps n x y

theorem shared {n p : ℝ} (hn : 1 < n) (hp : p = 1/n^2) : predict n p := by
  unfold predict
  intro w t cF x y
  have h : 0 < n := by linarith
  have h2 : 1 < n^2 := by nlinarith
  have hd : 0 < n^2-1 := sub_pos.mpr h2
  have lp : 0 < p := by rw [hp]; positivity
  have up : p < 1 := by rw [hp]; exact (div_lt_one (by positivity)).mpr h2
  have s : w+t = 1 := by unfold w t; field_simp; ring
  have e : (w-t)^2 = p := by unfold w t; rw [hp]; field_simp; ring
  have ry : Real.sqrt p = 1/n := by
    rw [hp, Real.sqrt_div (by norm_num), Real.sqrt_one, Real.sqrt_sq h.le]
  have xx : x = 2*n^2/(n^2-1) := by unfold x cF; field_simp
  have yy : y = n/(n^2-1) := by unfold y cF; field_simp
  refine ⟨lp,up,e,singlet up,e ▸ mixture s,?_,?_,?_,?_,?_,?_,?_,?_,splitting h ?_⟩
  · rw [xx,lt_div_iff₀ hd]
    linarith
  · intro g
    rw [xx,div_le_iff₀ hd]
    nlinarith
  · rw [yy]
    exact div_pos h hd
  · rw [xx,hp]
    field_simp
  · rw [yy,ry,hp]
    field_simp
  · rw [xx,hp]
    field_simp
    ring
  · rw [xx,yy,hp]
    field_simp
  · rw [xx,yy]
    field_simp
    ring
  · rw [xx,yy]
    field_simp
    norm_num

end Observables

#print axioms Observables.singlet
#print axioms Observables.mixture
#print axioms Observables.splitting
#print axioms Observables.shared
