import Orbit
open scoped RealInnerProductSpace
open Real Orbit
noncomputable section
namespace Edge
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (L : Law E)

def quad (x : E) : ℝ := ⟪x,L.K x⟫

open Filter Topology Set
theorem lower (p q d c : ℝ) (hc : c < 1)
    (h : ∀ a : ℝ, -c * |(exp a)^2*p + 2*d + (exp (-a))^2*q| ≤
      (exp a)^2*p - (exp (-a))^2*q) : 0 ≤ p := by
  have b (r : ℝ) (hr : 0 < r) :
      -c * |p + 2*d*r + r^2*q| ≤ p-r^2*q := by
    let a := -(log r / 2)
    have hp : r * exp a ^ 2 = 1 := by
      rw [sq,← exp_add,show a+a= -log r by unfold a;ring,exp_neg,exp_log hr,mul_inv_cancel₀ hr.ne']
    have hq : exp (-a) ^ 2 = r := by
      rw [sq,← exp_add,show -a + -a = log r by unfold a;ring,exp_log hr]
    have step := mul_le_mul_of_nonneg_left (h a) hr.le
    have t (z : ℝ) : r * |z| = |r*z| := by rw [abs_mul,abs_of_pos hr]
    rw [hq, mul_left_comm r (-c), t, mul_add,mul_add,mul_sub,
      ← mul_assoc r (exp a ^ 2), hp,one_mul] at step
    convert step using 2 <;> ring_nf
  have cm : Continuous (fun r : ℝ => -c * |p + 2*d*r + r^2*q|) := by fun_prop
  have cp : Continuous (fun r : ℝ => p-r^2*q) := by fun_prop
  have hu : -c * |p| ≤ p := by
    simpa using le_of_tendsto_of_tendsto
      (cm.continuousAt (x:=0) |>.continuousWithinAt (s:=Ioi 0))
      (cp.continuousAt (x:=0) |>.continuousWithinAt (s:=Ioi 0))
      (eventually_mem_nhdsWithin.mono (fun r hr => b r hr))
  by_contra! hp
  rw [abs_of_neg hp] at hu
  nlinarith

theorem expand (u v : E) (a : ℝ) :
    4*⟪path a 1 u v,L.K (path a 1 v u)⟫ =
      (exp a)^2 * quad L (u+v) - (exp (-a))^2 * quad L (u-v) := by
  rw [show path a 1 v u = (exp a/2) • (u+v) - (exp (-a)/2) • (u-v) by
    simp only [path,mul_one]
    module]
  unfold path
  rw [mul_one]
  generalize u + v = p
  generalize u - v = q
  simp only [quad,map_sub,map_smul,inner_add_left,inner_sub_right,
    real_inner_smul_left,real_inner_smul_right]
  rw [L.sym q p]
  ring

theorem cost (u v : E) (a : ℝ) :
    4 * quad L (path a 1 u v) =
      (exp a)^2 * quad L (u+v) + 2*⟪u+v,L.K (u-v)⟫ + (exp (-a))^2 * quad L (u-v) := by
  unfold path
  rw [mul_one]
  generalize u + v = p
  generalize u - v = q
  simp only [quad,map_add,map_smul,inner_add_left,inner_add_right,
    real_inner_smul_left,real_inner_smul_right]
  rw [L.sym q p,exp_neg]
  have hz := exp_pos a
  field_simp
  ring

theorem ratio (p q d c : ℝ) (hc : c < 1)
    (h : ∀ a : ℝ, -c * |(exp a)^2*p + 2*d + (exp (-a))^2*q| ≤
      (exp a)^2*p - (exp (-a))^2*q) : 0 ≤ p ∧ q ≤ 0 := by
  refine ⟨lower _ _ _ _ hc h,?_⟩
  have b : 0 ≤ -q := by
    apply lower (-q) (-p) (-d) c hc
    intro a
    have u := h (-a)
    rw [neg_neg] at u
    rw [show exp a ^ 2 * -q + 2 * -d + exp (-a) ^ 2 * -p =
      -(exp (-a) ^ 2 * p + 2*d + exp a ^ 2 * q) by ring,abs_neg]
    linarith
  linarith

theorem cones (x z : E) :
    0 ≤ quad L (z+L.A x z) ∧ quad L (z-L.A x z) ≤ 0 := by
  apply ratio _ _ ⟪z+L.A x z,L.K (z-L.A x z)⟫ L.price L.cheap
  intro a
  rw [← expand,← cost,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<4),← mul_assoc,mul_comm (-L.price),mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  have h := L.stable (path a 1 x (L.G x)) (path a 1 z (L.A x z))
  rw [tangent] at h
  exact h

theorem zero_slope (c d : ℝ) (pos : ∀ t : ℝ, 0 ≤ 2*t*c + t^2*d) : c=0 := by
  have hd : 0 ≤ d := by linarith [pos 1, pos (-1)]
  have hp : 0 < d+1 := by linarith
  have h := pos (-c/(d+1))
  field_simp at h
  nlinarith [mul_nonneg (sq_nonneg c) hd]

theorem shift (u v : E) (t : ℝ) :
    quad L (u + t • v) = quad L u + 2*t*⟪v,L.K u⟫ + t^2*quad L v := by
  simp only [quad,map_add,map_smul,inner_add_left,inner_add_right,
    real_inner_smul_left,real_inner_smul_right]
  rw [L.sym u v]
  ring

theorem rigid (x z : E) : L.A x (L.A x z) = z := by
  let w := z - L.A x (L.A x z)
  have plus (v : E) (t : ℝ) : 0 ≤ quad L (w+t • (v+L.A x v)) := by
    have h : w+t • (v+L.A x v) =
        (z-L.A x z+t • v) + L.A x (z-L.A x z+t • v) := by
      simp only [w,map_add,map_sub,map_smul]
      module
    rw [h]
    exact (cones L x _).1
  have minus (v : E) (t : ℝ) : quad L (w+t • (v-L.A x v)) ≤ 0 := by
    have h : w+t • (v-L.A x v) =
        (z+L.A x z+t • v) - L.A x (z+L.A x z+t • v) := by
      simp only [w,map_add,map_smul]
      module
    rw [h]
    exact (cones L x _).2
  have hw : quad L w = 0 := le_antisymm (by simpa using minus 0 0) (by simpa using plus 0 0)
  apply Eq.symm
  apply sub_eq_zero.mp
  apply separate L
  intro v
  change ⟪v,L.K w⟫ = 0
  have p := zero_slope ⟪v+L.A x v,L.K w⟫ (quad L (v+L.A x v)) (by
    intro t
    simpa only [shift,hw,zero_add] using plus v t)
  have q := zero_slope (-⟪v-L.A x v,L.K w⟫) (-quad L (v-L.A x v)) (by
    intro t
    have m := minus v t
    rw [shift,hw] at m
    linarith)
  rw [inner_add_left] at p
  rw [inner_sub_left] at q
  linarith

end Edge
#print axioms Edge.lower
#print axioms Edge.expand
#print axioms Edge.cost
#print axioms Edge.ratio
#print axioms Edge.cones
#print axioms Edge.zero_slope
#print axioms Edge.shift
#print axioms Edge.rigid
