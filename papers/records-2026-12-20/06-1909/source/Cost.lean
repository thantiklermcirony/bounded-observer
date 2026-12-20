import Mathlib

/-!
Static preparation cost. The pressure potential and Gibbs score,
the isentropic tangent, and the choice of physical observables are
premises. The charge projection is for finite classical labels or a
common eigenbasis. The derivative calculation concerns a local smooth
potential, without assuming an exact boost action on a finite room.
-/
noncomputable section
namespace StaticGibbs
open scoped Topology
open Real

/-- A homogeneous pressure current gives this potential on a fixed slice.
The second intensive coordinate (particle potential) is held fixed. -/
def radius (b j : ℝ) := Real.sqrt (b^2-j^2)
def potential (b : ℝ) (p : ℝ → ℝ) (j : ℝ) := b*p (radius b j)

theorem rest_radius {b : ℝ} (hb : 0 < b) : radius b 0 = b := by
  simp [radius,Real.sqrt_sq hb.le]

theorem radius_slope {b j : ℝ} (h : 0 < b^2-j^2) :
    HasDerivAt (radius b) (-j / radius b j) j := by
  have h₁ : HasDerivAt (fun x : ℝ => b^2-x^2) (-(2*j)) j := by
    simpa using ((hasDerivAt_id' j).pow 2).const_sub (b^2)
  apply (h₁.sqrt h.ne').congr_deriv
  unfold radius
  have hz := Real.sqrt_pos_of_pos h
  field_simp

theorem first_slope {b j : ℝ} {p dp : ℝ → ℝ}
    (h : 0 < b^2-j^2) (hp : HasDerivAt p (dp (radius b j)) (radius b j)) :
    HasDerivAt (potential b p) (b*(dp (radius b j)*(-j/radius b j))) j :=
  (hp.comp j (radius_slope h)).const_mul b

/-- The second derivative in the tilt coordinate, at rest. -/
theorem tilt_curvature {b : ℝ} (hb : 0 < b) {p dp : ℝ → ℝ} {ddp : ℝ}
    (hp : ∀ x, 0 < x → HasDerivAt p (dp x) x) (h₂ : HasDerivAt dp ddp b) :
    HasDerivAt (deriv (potential b p)) (-dp b) 0 := by
  have hr := radius_slope (b:=b) (j:=0) (by simpa using pow_pos hb 2)
  have hc := (h₂.comp_of_eq 0 hr (rest_radius hb).symm)
  have hd := (hc.mul ((hasDerivAt_id' (0:ℝ)).neg.div hr (by rw [rest_radius hb]; exact hb.ne'))).const_mul b
  have ha : HasDerivAt (fun j => b*(dp (radius b j)*(-j/radius b j))) (-dp b) 0 := by
    apply hd.congr_deriv
    simp [rest_radius hb]
    field_simp
  apply ha.congr_of_eventuallyEq
  have hpos : ∀ᶠ j : ℝ in 𝓝 0, 0 < b^2-j^2 := by
    have hd₀ : ContinuousAt (fun j : ℝ => b^2-j^2) 0 := by fun_prop
    exact (tendsto_order.1 hd₀).1 0 (by simpa using pow_pos hb 2)
  filter_upwards [hpos] with j hj
  exact (first_slope hj (hp _ (Real.sqrt_pos_of_pos hj))).deriv

theorem boost_susceptibility {b ρ : ℝ} (hb : 0 < b) {p dp : ℝ → ℝ} {ddp : ℝ}
    (hp : ∀ x, 0 < x → HasDerivAt p (dp x) x) (h₂ : HasDerivAt dp ddp b)
    (energy : ρ = -deriv (fun x => x*p x) b) :
    b * deriv (deriv (potential b p)) 0 = ρ+p b := by
  have h : HasDerivAt (fun x => x*p x) (1*p b+b*dp b) b :=
    (hasDerivAt_id' b).mul (hp b hb)
  rw [(tilt_curvature hb hp h₂).deriv, energy, h.deriv]
  ring

/-- For temperature T, chemical potential m, entropy per particle s
and density n, the enthalpy density is H=n(m+sT). Here h is dp/dρ
at fixed s. dq is the log density perturbation and du the areal
velocity perturbation. g denotes Gamma = dU/d(rapidity). -/
theorem isentropic {n H m T s h b dq du g dm dT db : ℝ}
    (enthalpy : H=n*(m+s*T))
    (iso : dm+s*dT = h*(m+s*T)*dq) (inverse : db*T+b*dT=0) :
    (-db)*(H*dq)+(b*dm+m*db)*(n*dq)+(b*(du/g))*(H*(du/g))
      = b*H*(h*dq^2+(du/g)^2) := by
  rw [enthalpy]
  linear_combination b*n*dq*iso - n*s*dq*inverse

section Projection
variable {ι : Type} [Fintype ι]
def read (x u : ι → ℝ) := ∑ i, x i * u i
def cost (p u : ι → ℝ) := ∑ i, u i ^ 2 / p i
def pairing (p u v : ι → ℝ) := ∑ i, (u i * v i) / p i

theorem score_pair {p u E N P : ι → ℝ} {e a j c : ℝ}
    (hp : ∀ i, 0 < p i)
    (score : ∀ i, u i = p i * (e*E i + a*N i + j*P i - c))
    (v : ι → ℝ) (hv : ∑ i, v i = 0) :
    pairing p u v = e*read E v + a*read N v + j*read P v := by
  unfold pairing read
  calc
    _ = ∑ i, (e*(E i*v i) + a*(N i*v i) + j*(P i*v i) - c*v i) := by
      apply Finset.sum_congr rfl
      intro i _
      have hi := hp i
      rw [score i]
      field_simp
    _ = _ := by simp only [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,hv,mul_zero,sub_zero]

theorem score_cost {p u E N P : ι → ℝ} {e a j c : ℝ}
    (hp : ∀ i, 0 < p i)
    (score : ∀ i, u i = p i * (e*E i + a*N i + j*P i - c))
    (hu : ∑ i, u i = 0) :
    cost p u = e*read E u + a*read N u + j*read P u := by
  simpa only [cost,pairing,pow_two] using score_pair hp score u hu

/-- Perturbations with equal charge readings split orthogonally at
the Gibbs tangent. The second term is the exact excess cost. -/
theorem projection {p u v E N P : ι → ℝ} {e a j c : ℝ}
    (hp : ∀ i, 0 < p i)
    (score : ∀ i, u i = p i * (e*E i + a*N i + j*P i - c))
    (hu : ∑ i, u i = 0) (hv : ∑ i, v i = 0)
    (hE : read E u = read E v) (hN : read N u = read N v) (hP : read P u = read P v) :
    cost p v = cost p u + cost p (v-u) := by
  have eq : cost p u = pairing p u v := by
    rw [score_cost hp score hu, score_pair hp score v hv, hE,hN,hP]
  have aux : cost p (v-u) = cost p v - 2*pairing p u v + cost p u := by
    unfold cost pairing
    rw [Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Pi.sub_apply]
    ring
  linarith

theorem minimum {p u v E N P : ι → ℝ} {e a j c : ℝ}
    (hp : ∀ i, 0 < p i)
    (score : ∀ i, u i = p i * (e*E i + a*N i + j*P i - c))
    (hu : ∑ i, u i = 0) (hv : ∑ i, v i = 0)
    (hE : read E u = read E v) (hN : read N u = read N v) (hP : read P u = read P v) :
    cost p u ≤ cost p v := by
  rw [projection hp score hu hv hE hN hP]
  exact le_add_of_nonneg_right (Finset.sum_nonneg fun i _ => div_nonneg (sq_nonneg _) (hp i).le)

/-- At unit volume, the normalized Gibbs tangent attains the specified
minimum against every normalized competitor with the same charges. -/
theorem calibrated_minimum {p u v E N P : ι → ℝ} {n H m T s h b dq du g dm dT db c : ℝ}
    (hp : ∀ i, 0 < p i)
    (score : ∀ i, u i = p i * ((-db)*E i + (b*dm+m*db)*N i + (b*(du/g))*P i - c))
    (hu : ∑ i, u i = 0) (hv : ∑ i, v i = 0)
    (hE : read E u = read E v) (hN : read N u = read N v) (hP : read P u = read P v)
    (energy : read E u = H*dq) (density : read N u = n*dq)
    (momentum : read P u = H*(du/g)) (enthalpy : H=n*(m+s*T))
    (iso : dm+s*dT = h*(m+s*T)*dq) (inverse : db*T+b*dT=0) :
    cost p u = b*H*(h*dq^2+(du/g)^2) ∧ cost p u ≤ cost p v := by
  refine ⟨?_,minimum hp score hu hv hE hN hP⟩
  rw [score_cost hp score hu,energy,density,momentum]
  exact isentropic enthalpy iso inverse
end Projection

/-- A free energy channel lowers the density cost by a computable square.
A,B,C are the entries of the covariance of energy and particle count. -/
theorem heat_gap {A B C : ℝ} (hC : 0 < C) (hD : 0 < A*C-B^2) (E N : ℝ) :
    (C*E^2-2*B*E*N+A*N^2)/(A*C-B^2) =
      N^2/C+(C*E-B*N)^2/(C*(A*C-B^2)) := by
  generalize he : A*C-B^2 = d at hD ⊢
  field_simp
  rw [← he]
  ring

theorem heat_optimum {A B C : ℝ} (hC : 0 < C) (hD : 0 < A*C-B^2) (E N : ℝ) :
    (C*E^2-2*B*E*N+A*N^2)/(A*C-B^2) = N^2/C ↔ E=B*N/C := by
  rw [heat_gap hC hD,add_eq_left,div_eq_zero_iff]
  have hn := (mul_pos hC hD).ne'
  rw [or_iff_left hn,sq_eq_zero_iff,sub_eq_zero,eq_div_iff hC.ne',mul_comm E C]

#print axioms rest_radius
#print axioms radius_slope
#print axioms first_slope
#print axioms tilt_curvature
#print axioms boost_susceptibility
#print axioms isentropic
#print axioms score_pair
#print axioms score_cost
#print axioms projection
#print axioms minimum
#print axioms calibrated_minimum
#print axioms heat_gap
#print axioms heat_optimum
end StaticGibbs
