import Work

open scoped RealInnerProductSpace Topology
open Filter Set Real Orbit Work
noncomputable section
namespace Ray
set_option maxHeartbeats 1400000
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (P : Trial E)

theorem euler (x : E) : P.A x x = P.G x := by
  have h : P.A x (P.G x) = x := impulse (law P) x
  exact (congrArg (P.A x) h.symm).trans (from_work P x _)

theorem scale (x : E) (r : ℝ) (h : 0 < r) : r⁻¹ • P.G (r • x) = P.G x := by
  let f := fun t : ℝ => exp (-t) • P.G (exp t • x)
  have flat (t : ℝ) : HasDerivAt f 0 t := by
    have l := ((hasDerivAt_id' t).neg.exp)
    have r1 : HasDerivAt (fun u : ℝ => exp u • x) (exp t • x) t := by
      simpa using ((hasDerivAt_id' t).exp.smul_const x)
    have r2 : HasDerivAt (fun u : ℝ => P.G (exp u • x)) (P.G (exp t • x)) t := by
      rw [← euler P (exp t • x)]
      exact (P.deriv _).comp_hasDerivAt t r1
    have d := l.smul r2
    simp only [mul_neg,mul_one,neg_smul,add_neg_cancel] at d
    exact d
  have hz := is_const_of_deriv_eq_zero (fun t => (flat t).differentiableAt)
    (fun t => (flat t).deriv) (log r) 0
  simpa [f,exp_neg,exp_log h] using hz

theorem linear (x : E) : P.G x = P.A 0 x := by
  have h0 : P.G 0 = 0 := by rw [← euler P 0,map_zero]
  have dr : HasDerivAt (fun t : ℝ => t • x) x 0 := by
    simpa using (hasDerivAt_id' (0:ℝ)).smul_const x
  have dz : HasDerivAt (fun t : ℝ => P.G (t • x)) (P.A 0 x) 0 := by
    have d : HasFDerivAt P.G (P.A 0) ((0:ℝ) • x) := by simpa using P.deriv 0
    exact d.comp_hasDerivAt 0 dr
  have ht : Tendsto (fun r : ℝ => r⁻¹ • P.G (r • x)) (𝓝[>] 0) (𝓝 (P.A 0 x)) := by
    simpa [h0] using dz.tendsto_slope_zero_right
  apply tendsto_nhds_unique _ ht
  apply tendsto_const_nhds.congr'
  filter_upwards [self_mem_nhdsWithin] with r hr
  exact (scale P x r hr).symm

theorem energy (x : E) : P.F x = P.F 0 + ⟪x,P.K (P.A 0 x)⟫ / 2 := by
  let q := ⟪x,P.K (P.A 0 x)⟫
  let f := fun t : ℝ => P.F (t • x) - t^2*q/2
  have flat (t : ℝ) : HasDerivAt f 0 t := by
    have w : HasDerivAt (fun s : ℝ => P.F (s • x)) (t*q) t := by
      simpa only [q,zero_add,linear P,map_smul,real_inner_smul_right] using P.work 0 x t
    have v : HasDerivAt (fun s : ℝ => s^2*q/2) (t*q) t := by
      convert (((hasDerivAt_id' t).pow 2).mul_const q).div_const 2 using 1
      norm_num
      ring
    have d := w.sub v
    rw [sub_self] at d
    exact d
  have h := is_const_of_deriv_eq_zero (fun t => (flat t).differentiableAt)
    (fun t => (flat t).deriv) 1 0
  simpa [f,q,sub_eq_iff_eq_add] using h

theorem closure (x v : E) : P.A x (P.A x v) = v ∧
    P.G x = P.A 0 x ∧ P.F x = P.F 0 + ⟪x,P.K (P.A 0 x)⟫ / 2 :=
  ⟨from_work P x v,linear P x,energy P x⟩

end Ray
#print axioms Ray.euler
#print axioms Ray.scale
#print axioms Ray.linear
#print axioms Ray.energy
#print axioms Ray.closure
