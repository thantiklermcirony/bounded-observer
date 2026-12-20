import Mathlib

/-! Pointwise vacuum test and two first integrals. The small-ball geometry,
metric ansatz and mixed entropy premise are stated in the paper.
All radius derivatives below are with respect to the areal radius. -/
noncomputable section
namespace TwoTilts

theorem tilt {e p v : ℝ} (h : v^2 < 1) :
    (e+v^2*p)/(1-v^2)-e = v^2/(1-v^2)*(e+p) := by
  have hn : 1-v^2 ≠ 0 := by linarith
  field_simp
  ring

theorem detect {e p v : ℝ} (hn : v ≠ 0) (h : v^2 < 1)
    (equal : (e+v^2*p)/(1-v^2) = e) : e+p=0 := by
  have eq := tilt (p:=p) (e:=e) h
  rw [equal,sub_self] at eq
  exact (mul_eq_zero.mp eq.symm).resolve_left
    (div_ne_zero (pow_ne_zero 2 hn) (by linarith))

theorem radial {r a c x y : ℝ} (hr : 0 < r) (ha : 0 < a) (hc : 0 < c) :
    (1-c-r*y)/r^2 + ((c-1)/r^2+c*x/(r*a)) = c/r*(x/a-y/c) := by
  field_simp
  ring

theorem ratio {r : ℝ} {A C : ℝ → ℝ} {x y : ℝ}
    (hr : 0 < r) (ha : 0 < A r) (hc : 0 < C r)
    (da : HasDerivAt A x r) (dc : HasDerivAt C y r)
    (equal : (1-C r-r*y)/r^2 + ((C r-1)/r^2+C r*x/(r*A r))=0) :
    HasDerivAt (fun t => A t / C t) 0 r := by
  apply (da.div dc hc.ne').congr_deriv
  rw [radial hr ha hc] at equal
  have e := (mul_eq_zero.mp equal).resolve_left (by positivity)
  have he := (div_eq_div_iff ha.ne' hc.ne').mp (sub_eq_zero.mp e)
  rw [show x*C r - A r*y=0 by linarith,zero_div]

theorem angular {r c y z : ℝ} (hr : 0 < r) :
    (1-c-r*y)/r^2 + (z/2+y/r) = z/2+(1-c)/r^2 := by
  field_simp
  ring

/-- Write F=(C-1)/r^2. Then r^4 F'=r^2 C' - 2r(C-1). -/
theorem first_integral {r : ℝ} {C Y : ℝ → ℝ} {z : ℝ} (hr : 0 < r)
    (dc : HasDerivAt C (Y r) r) (dy : HasDerivAt Y z r)
    (equal : z/2+(1-C r)/r^2=0) :
    HasDerivAt (fun t : ℝ => t^2*Y t - 2*t*(C t-1)) 0 r := by
  apply ((((hasDerivAt_id' r).pow 2).mul dy).sub
    (((hasDerivAt_id' r).const_mul 2).mul (dc.sub_const 1))).congr_deriv
  field_simp at equal
  norm_num
  linarith

theorem second_integral {r m y : ℝ} {C : ℝ → ℝ} (hr : 0 < r)
    (dc : HasDerivAt C y r) (first : r^2*y-2*r*(C r-1)=6*m) :
    HasDerivAt (fun t : ℝ => (C t-1+2*m/t)/t^2) 0 r := by
  have h := hasDerivAt_id' r
  have dh := (hasDerivAt_const r (2*m)).div h hr.ne'
  apply (((dc.sub_const 1).add dh).div
    (h.pow 2) (pow_ne_zero 2 hr.ne')).congr_deriv
  norm_num
  field_simp
  left
  linarith

theorem family {r m k c : ℝ} (hr : 0 < r)
    (second : (c-1+2*m/r)/r^2=k) :
    c = 1-2*m/r+k*r^2 := by
  have eq := (div_eq_iff (by positivity : r^2 ≠ 0)).mp second
  linarith

theorem invisible_radial {r m w : ℝ} (hr : 0 < r) :
    (-4*m/r^3+6*w/r^4)/2+(1-(1-2*m/r+w/r^2))/r^2=2*w/r^4 := by
  field_simp
  ring

theorem hill :
    let k : ℚ := 20445/1000
    let a : ℚ := 959788/1000
    1.7420 < 4*k^2/a ∧ 4*k^2/a < 1.7421 ∧
    0.8709 < 2*k^2/a ∧ 2*k^2/a < 0.8711 := by
  norm_num

#print axioms tilt
#print axioms detect
#print axioms radial
#print axioms ratio
#print axioms angular
#print axioms first_integral
#print axioms second_integral
#print axioms family
#print axioms invisible_radial
#print axioms hill
end TwoTilts
