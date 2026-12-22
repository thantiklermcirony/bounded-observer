import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Origin

/- Normalized variables x=v/H, z=s/H, q=H/m, a=A/H². -/
theorem force_reduce (x z q a S W : ℝ)
    (h : x^2+z^2=3-3*a) (hs : S=q*z) :
    -2*q*z^2+6*q*x^2-2*q*x^4+4*W*x*z =
    2*z*((x^2-1)*S+2*x*W)+6*x^2*a*q := by
  rw [hs]
  linear_combination -2*q*x^2*h

theorem circle (x S W : ℝ) (hu : S^2+W^2=1) :
    ((x^2-1)*S+2*x*W)^2 ≤ (1+x^2)^2 := by
  have h : ((x^2-1)*S+2*x*W)^2 + ((x^2-1)*W-2*x*S)^2 = (1+x^2)^2 := by
    linear_combination (1+x^2)^2*hu
  nlinarith only [h, sq_nonneg ((x^2-1)*W-2*x*S)]

theorem peak (t : ℝ) (ht : 0 ≤ t) :
    4*(3-t)*(1+t)^2 ≤ 1024/27 := by
  have hp : 0 ≤ 4*(t-5/3)^2*(t+7/3) :=
    mul_nonneg (mul_nonneg (by norm_num) (sq_nonneg _)) (by linarith)
  linarith

theorem force_bound (x z S W e : ℝ) (hc : S^2+W^2=1)
    (hs : x^2+z^2 ≤ 3) (he : 0 ≤ e) (hu : e ≤ 1/25) :
    |2*z*((x^2-1)*S+2*x*W)+e| ≤ 31/5 := by
  have h : (2*z*((x^2-1)*S+2*x*W))^2 ≤ 1024/27 := by
    calc
      _ = 4*z^2*((x^2-1)*S+2*x*W)^2 := by ring
      _ ≤ 4*z^2*(1+x^2)^2 :=
        mul_le_mul_of_nonneg_left (circle x S W hc) (mul_nonneg (by norm_num) (sq_nonneg _))
      _ ≤ 4*(3-x^2)*(1+x^2)^2 :=
        mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg _)
      _ ≤ _ := peak _ (sq_nonneg x)
  generalize 2*z*((x^2-1)*S+2*x*W) = a at *
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (a-154/25), sq_nonneg (a+154/25)]

theorem energy_rate (p q u v d h w : ℝ) (hp : u= -3*h*p-(w^2+d)*q)
    (hv : v= -2*h*(w^2-1)) :
    2*p*u+v*q^2+2*w^2*q*p= -6*h*p^2-2*h*(w^2-1)*q^2-2*d*p*q := by
  rw [hp,hv]
  ring

theorem envelope (p q d r a b : ℝ) (ha : 0<a) (hd : d^2 ≤ 4*a*b) :
    -3*p^2-(1-r)*q^2-d*p*q ≤ (a-3)*p^2+(b-1+r)*q^2 := by
  have h0 := mul_le_mul_of_nonneg_right hd (sq_nonneg q)
  apply le_of_mul_le_mul_left _ (show 0 < 4*a by linarith)
  nlinarith only [h0, sq_nonneg (2*a*p+d*q)]

theorem gain (p q d r : ℝ) (hr : r ≤ 1) (hd : d^2 ≤ (31/5)^2*r) :
    -3*p^2-(1-r)*q^2-d*p*q ≤ 2*(p^2+q^2) := by
  have h := envelope p q d r 5 (3-r) (by norm_num) (by linarith)
  linarith

theorem damping (p q d r : ℝ) (hr : 0 ≤ r) (hd : d^2 ≤ (31/5)^2*r) :
    -3*p^2-(1-r)*q^2-d*p*q ≤ (-1+6*r)*(p^2+q^2) := by
  have h := envelope p q d r (2+6*r) (5*r) (by linarith) (by nlinarith)
  linarith

/- Background phase, kinetic barrier and conformal variables. -/
theorem phase_skip (f h g c : ℝ) :
    -2*f+(c+3*h*g)+(2*f-1)*(c+3*h*g)= -2*f*(1-c)+6*h*f*g := by ring

theorem skip_integrand (f : ℝ) (hf : 0≤f) (hu : f≤1) :
    |(1-f)*(1/2-9/2*f)|≤8/9 := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (f-5/9)]

theorem barrier (r s p : ℝ) (hp : p=6*(r-s)) (hs : s≤1) :
    6*(r-1)≤p := by linarith

theorem motion_past (w h s a : ℝ) (hw : 3*h^2=w^2+s^2+3*a)
    (hs : s^2≤1) (hu : 1+3*a<2*w^2) : h^2<w^2 := by linarith

theorem conformal_mass (x z m d : ℝ) (hx : 0≤x) (hz : z≤3*x) (hl : 0≤z) :
    |m+d-2*x+z| ≤ |m|+|d|+2*x := by
  have h := abs_le.mp (le_refl |m|)
  have g := abs_le.mp (le_refl |d|)
  rw [abs_le]
  constructor <;> linarith

theorem volume_clock (u h b d q : ℝ)
    (hu : d= -3*h*u-b*q) :
    d+3*h*u= -b*q := by linarith

/- Endpoint uncertainty and the full-interval optimum. -/
theorem two_ends (l r w v : ℝ) (hv : 0<v) (hr : 0≤r)
    (hc : v^2≤l*r-w^2) (hl : l≤v) (hu : r≤v) :
    l=v ∧ r=v ∧ w=0 := by
  have t : r=v := by
    have h := mul_le_mul_of_nonneg_right hl hr
    nlinarith [sq_nonneg w]
  subst r
  have h : l=v := by nlinarith [sq_nonneg w]
  subst l
  exact ⟨rfl,rfl,by nlinarith [sq_nonneg w]⟩

theorem end_interpolation (d j a b q s p : ℝ)
    (h : s=j*q+d*p) :
    d*(a*q+b*p)=(d*a-b*j)*q+b*s := by rw [h]; ring

theorem endpoint_momentum (r h d j : ℝ) (hd : d ≠ 0) :
    (h*j/d)^2*r+(-h/d)^2*r=h^2*(j^2+1)*r/d^2 := by field_simp

theorem quiet_interior (f g p q v : ℝ)
    (h : f^2+g^2≤6) (hv : v≤11/1000000) (hq : 999/37000≤q) :
    0<2*(p^2+q^2+f*(-v*f)+g*(-v*g)) := by
  have ht := mul_le_mul_of_nonneg_right hv (add_nonneg (sq_nonneg f) (sq_nonneg g))
  nlinarith only [ht,h,hq,sq_nonneg p,sq_nonneg (q-999/37000)]

theorem no_quiet_past (l r m k : ℝ) (hl : 0≤l) (hm : r≤m)
    (hk : l*m<k^2) (hu : k^2≤l*r) : False := by
  linarith only [mul_le_mul_of_nonneg_left hm hl, hk, hu]

/- A covariance witness that can be summed across independent nodes. -/
theorem cone_witness (a b c x y z : ℝ)
    (ha : 0<a) (hc : 0≤c) (hx : 0≤x) (hz : 0≤z)
    (hb : b^2≤4*a*c) (hy : y^2≤x*z) : 0≤a*x+b*y+c*z := by
  have h := mul_le_mul hb hy (sq_nonneg _) (by have := mul_nonneg ha.le hc; nlinarith)
  have g : 0≤a*x+c*z := add_nonneg (mul_nonneg ha.le hx) (mul_nonneg hc hz)
  have w : (b*y)^2≤(a*x+c*z)^2 := by nlinarith only [h, sq_nonneg (a*x-c*z)]
  by_contra! hn
  have hn' : a*x+c*z < -(b*y) := by linarith
  nlinarith

theorem fit_witness (v data radius predicted : ℝ)
    (hf : data-predicted≤radius) (hc : predicted≤v) :
    data-radius≤v := by linarith

theorem infall_speed (b y Y H u W : ℝ)
    (hu : H^2*u= -(b*y)^2*W) :
    -(Y*H^2*u)=(b*y^2)*(b*Y*W) := by linear_combination -Y*hu

theorem impulse_floor (coast force observed budget : ℝ)
    (h : observed≤coast+force) (hb : coast≤budget) :
    observed-budget≤force := by linarith

theorem occupancy_floor (s e n t : ℝ)
    (he : 0<e) (hs : 0≤s) (ht : s≤t)
    (h : t^2≤e^2*(2*n+1)) :
    (s^2/e^2-1)/2≤n := by
  have h1 : s^2 ≤ e^2*(2*n+1) := by nlinarith
  have h2 : s^2/e^2 ≤ 2*n+1 := by
    rw [div_le_iff₀ (by nlinarith : 0<e^2)]
    linarith
  linarith

end Origin

#print axioms Origin.force_reduce
#print axioms Origin.circle
#print axioms Origin.peak
#print axioms Origin.force_bound
#print axioms Origin.energy_rate
#print axioms Origin.envelope
#print axioms Origin.gain
#print axioms Origin.damping
#print axioms Origin.phase_skip
#print axioms Origin.skip_integrand
#print axioms Origin.barrier
#print axioms Origin.motion_past
#print axioms Origin.conformal_mass
#print axioms Origin.volume_clock
#print axioms Origin.two_ends
#print axioms Origin.end_interpolation
#print axioms Origin.endpoint_momentum
#print axioms Origin.quiet_interior
#print axioms Origin.no_quiet_past
#print axioms Origin.cone_witness
#print axioms Origin.fit_witness
#print axioms Origin.infall_speed
#print axioms Origin.impulse_floor
#print axioms Origin.occupancy_floor
