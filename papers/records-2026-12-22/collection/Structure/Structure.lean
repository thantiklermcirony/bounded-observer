import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace Structure

/- All time derivatives below are jets at one event. The continuum equations,
   Cauchy estimates and the integration of the bounds are supplied on paper. -/

theorem shear_removes_curvature (ell acc H r dr phi psi : ℝ)
    (hs : psi - phi = 4*r)
    (he : acc + 3*H*dr + (ell-4)*r = phi - psi) :
    acc + 3*H*dr + ell*r = 0 := by linarith

theorem wave_energy (H a vel l u : ℝ) :
    2*H*a^2*vel^2 + 2*vel*(-3*H*a^2*vel-l*u) + 2*l*u*vel =
    -4*H*a^2*vel^2 := by ring

theorem eliminate_shift (K psi r H mom e c : ℝ)
    (h : (3*c-K)*psi-3*H*mom = e+3*c*psi-K*r) :
    e+3*H*mom+K*(psi-r)=0 := by linarith

theorem density_gauge (de H v q T : ℝ) :
    (de+3*H*v^2*T)+3*H*v*(q-v*T) = de+3*H*v*q := by ring

theorem perturbed_energy (v s w H Pdot rdot phi p q k : ℝ) :
    (-3*H*v-s*w)*p + v*(-3*H*p-(k+w^2-s^2)*q+3*v*(Pdot+rdot)-s*w*phi)
    + v*(w^2-s^2)*q+s*w*(p+v*phi) =
    -6*H*v*p-k*v*q+3*v^2*(Pdot+rdot) := by ring

theorem constraint_propagation (v s w H P r dr p q k : ℝ) :
    let phi := P-3*r
    let dP := -H*phi+v*q
    let de := v*p+s*w*q
    let dde := -6*H*v*p-k*v*q+3*v^2*(dP+dr)
    dde-3*v^2*(v*q+dr)+3*H*((-3*H*v-s*w)*q+v*(p+v*phi)-3*H*dr-k*r)
      -2*H*k*P+k*dP = -3*H*(de+3*H*(v*q+dr)+k*P) := by
  dsimp
  ring

theorem phase_inverse (v s w p q : ℝ) :
    let D := v*p+s*w*q
    let U := w*v*q-s*p
    (v*U+s*D = (v^2+s^2)*w*q) ∧ (v*D-s*U = (v^2+s^2)*p) := by
  dsimp
  constructor <;> ring

theorem phase_jet (v s w p q H phi psiDot k : ℝ) :
    let J := v^2+s^2
    let dJ := -6*H*v^2
    let U := w*v*q-s*p
    let D := v*p+s*w*q
    let dU := (-s*v)*v*q+w*(-3*H*v-s*w)*q+w*v*(p+v*phi)
       - w*v*p-s*(-3*H*p-(k+w^2-s^2)*q+3*v*psiDot-s*w*phi)
    w*J*dU - (-s*v*J+w*dJ)*U =
      w^2*J^2*phi+3*H*(v^2-s^2)*w*U-3*v*s*w*J*psiDot
        +k*v*s*U+(k-J)*s^2*D := by
  dsimp
  ring

theorem solved_constraint (R f W g eta K P dr d : ℝ)
    (h : R*d+3*(R*f*W+R*g*eta*d+dr)+K*P=0) :
    R*(1+3*g*eta)*d = -K*P-3*dr-3*R*f*W := by linarith

theorem angle_h (v s : ℝ) :
    (v^2-s^2)^2+4*(v*s)^2=(v^2+s^2)^2 := by ring

theorem regular_denominator (g eta : ℝ) (hg : -1/2 ≤ g)
    (he : 0 ≤ eta) (hb : eta ≤ 44/100000000) :
    0 < 1+3*g*eta := by nlinarith

theorem retained_matrix (P W R B f g L : ℝ) :
    let h := 2*f-1
    (-P+R*f*W-g*L*P = -P+R/2*W+h*(R/2*W)-g*L*P) ∧
    (P+(3*h-R*f)*W+L*g*W-2*B*(1-f)*P =
      (1-B)*P-R/2*W+h*(B*P+(3-R/2)*W)+g*L*W) := by
  dsimp
  constructor <;> ring

theorem fast_primitive (z g h D G : ℝ) :
    z*((1+3*g*z)*h*D+(1+3*g*z)*g*G)
    = z*(h*D+g*G)+3*g*z^2*(h*D+g*G) := by ring

theorem transfer_coupling (c w y : ℝ) :
    2*c*w*y^2 = 4*((c/2-1)*w+w)*y^2 := by ring

theorem vector_reduction (d c vel shift : ℝ)
    (hd : d+2*c ≠ 0) (hs : (d+2*c)*shift=2*c*vel) :
    2*c*(vel-shift)^2+d*shift^2=2*c*d/(d+2*c)*vel^2 := by
  field_simp
  linear_combination ((d+2*c)*shift-2*c*vel)*hs

theorem ladder (n : ℝ) :
    ((n*(n+2)-3)+2*2 = (n+1)^2) ∧
    (n*(n+2)+2*2 = (n+1)^2+3) := by constructor <;> ring

theorem interpolation (a d e₁ e₂ : ℝ) :
    (a+4*d+e₂)-4*(a+d+e₁)+3*a=e₂-4*e₁ := by ring

theorem slow_sum (P W r b : ℝ) :
    (-P+r*W)+((1-b)*P-r*W) = -b*P := by ring

theorem slow_density (P W r b : ℝ) :
    let dP := -P+r*W
    let ddP := -dP+(-3*r+2*r^2)*W+r*((1-b)*P-r*W)
    (ddP+2*dP+P)+(2-r)*(dP+P)+r*(b-1)*P=0 := by dsimp; ring

theorem potential_transfer (P T r b P₀ : ℝ) :
    (-(1+r)*P+r*T)-((-P₀+r*(1-P₀))*T+P₀*(-b*P)) =
    -(1+r)*(P-P₀*T)+P₀*b*P := by ring

theorem drift_identity (p w r b U V : ℝ) :
    let T := p+w
    (-3/2*V)*T+U*(-b*p)+(b*U+5/2*V)*p+V*(-p+r*w) =
    (r-3/2)*V*w := by dsimp; ring

theorem adjoint_jet (b U Ub Ubb : ℝ)
    (h : b*Ubb+7/2*Ub+3/2*U=0) :
    -b*(2/3*Ub+2/3*b*Ubb)=b*U+5/2*(2/3*b*Ub) := by
  linear_combination (-2/3*b)*h

theorem weight_recursion (j : ℝ) :
    (1+2/5*j)*5 = 5+2*j := by ring

theorem kernel_monotone (b : ℝ) :
    -3/7+b/7-3*b^2/154<0 := by
  nlinarith [sq_nonneg (b-11/3)]

theorem kernel_positive (b : ℝ) (hb : b ≤ 13/4) :
    0 < 1-3*b/7+b^2/14-b^3/154 := by
  have h : 0 ≤ (13/4-b)*(b^2/154-(1/14-(13/4)/154)*b+
      (3/7-(13/4)/14+(13/4)^2/154)) := by
    apply mul_nonneg (by linarith)
    nlinarith [sq_nonneg (b-31/8)]
  linarith

theorem amplitude_bound (S e : ℝ)
    (h : S ≤ (27/10)*(1+(46/10)*(44/100000000))+
          (46/10+(27/10)*250*2/3)*(44/100000000)*S)
    (k : e ≤ (27/10)*(46/10)*(44/100000000)+
          (46/10+(27/10)*250*2/3)*(44/100000000)*S) :
    e < 56/100000 := by linarith

theorem large_scale (S e : ℝ)
    (h : S ≤ 1+(46/10)*(44/100000000)+
          (46/10+250*2/3)*(44/100000000)*S)
    (k : e ≤ (46/10)*(44/100000000)+
          (46/10+250*2/3)*(44/100000000)*S) :
    e < 8/100000 := by linarith

theorem final_budget :
    (56/100000+(6/10)*(27/10)*6*(123/100)/10600)/(3/10 : ℝ)
     +5*6*(27/10)/(7*10600)+2*6*(27/10)/(7*10600)*(3*80594)/(4*34124)
     < 8/1000 := by norm_num

theorem sign_pair (u v p q : ℝ) (hp : p>11/1000) (hq : q< -88/10000)
    (hu : |u-p|<8/1000) (hv : |v-q|<8/1000) : 0<u ∧ v<0 := by
  have a := abs_lt.mp hu
  have b := abs_lt.mp hv
  constructor <;> linarith

theorem complete_data (a b c root : ℝ) (ha : a ≠ 0)
    (h : root^2 = b^2+a*c) :
    let z := (b+root)/a
    a*z^2-2*b*z=c := by
  dsimp
  field_simp
  linarith

theorem clock_obstruction (z c f t : ℝ) (hc : 0 < c)
    (h : ∀ k : ℝ, |z+f*c*k| ≤ t) : f=0 := by
  by_contra hf
  have hn := mul_ne_zero hf hc.ne'
  have h1 := h ((t+1-z)/(f*c))
  rw [mul_div_cancel₀ _ hn] at h1
  have h2 := le_abs_self (z+(t+1-z))
  linarith

theorem tracer_cold (r p : ℝ) :
    -(-p+r*(1-p)) = p-r*(1-p) := by ring

theorem velocity_budget :
    (1+(102/1000000)/(4/10))*(1+36/10000000)/(1-27/100000 : ℝ)
      +1/1000000000 < 1+55/100000 ∧
    (1-(102/1000000)/(4/10))*(1-36/10000000)/(1+27/100000 : ℝ)
      -1/1000000000 > 1-55/100000 := by norm_num

theorem general_ladder (ell c w : ℝ) :
    let B := (c/2-1)*w
    ((ell-4+2*c)-ell)*w = 4*B ∧
    ((ell-3+2*c)-ell)*w = 4*B+w ∧
    ((ell+2*c)-ell)*w = 4*B+4*w := by
  dsimp
  constructor
  · ring
  constructor <;> ring

theorem marker_lapse (L c ell : ℝ) (h : L*(ell+3*(c-1))=c*ell) :
    -3*L*(ell+4*(c-1))=(L-4*c)*ell := by linarith

theorem marker_momentum (Hdot L c v tau dr ia ell : ℝ)
    (h : Hdot= -c*v^2-(c-1)*ia)
    (ht : ell*ia*tau=3*L*dr)
    (hd : L*(ell+3*(c-1))=c*ell) (he : ell ≠ 0) :
    L*dr-Hdot*tau=c*(v^2*tau+dr) := by
  rw [h]
  apply mul_left_cancel₀ he
  linear_combination (c-1)*ht + dr*hd

theorem marker_phase (v H A B T phi psiD k h : ℝ) :
    let dv := -3*H*v-A
    let ddv := -3*h*v-3*H*dv-B*v
    (-3*H*dv*T-(k+B)*v*T+3*v*psiD-A*phi)-(ddv*T+dv*phi) =
      v*(3*(psiD+H*phi+h*T)-k*T) := by dsimp; ring

theorem zero_contrast (v H A T : ℝ) :
    v*((-3*H*v-A)*T)+A*(v*T)+3*H*v*(v*T)=0 := by ring

theorem twice_gradient (n : ℝ) :
    n*(n+2)-(2*n)*(2*n+2)/2= -n^2 := by ring

theorem twice_shear (n : ℝ) :
    (-n^2-2)*(-n^2)-(n*(n+2))^2/3 = 2*n^2*(n-1)^2/3 := by ring

theorem twice_source (n c : ℝ) :
    9*c^2*(2*n^2*(n-1)^2/3)+2*c*(n*(n+2)-3)^2*(-n^2)
      = 2*c*n^2*(n-1)^2*(3*c-(n+3)^2) := by ring

theorem twice_negative (n : ℝ) (hn : 2 ≤ n) :
    2*n^2*(n-1)^2*(3-(n+3)^2) < 0 := by
  have h₁ : 0 < n^2 := by nlinarith
  have h₂ : 0 < (n-1)^2 := by nlinarith
  have h₃ : 3-(n+3)^2 < 0 := by nlinarith
  exact mul_neg_of_pos_of_neg (mul_pos (mul_pos (by norm_num) h₁) h₂) h₃

theorem forced_shift (v H p q A t src : ℝ) :
    let dv := -3*H*v-A
    (-2*H*t-2*(2*v*p-A*q)+src)+3*(dv*q+v*p)+2*H*(t+3*v*q)
      = -(v*p-dv*q)+src := by dsimp; ring

theorem forced_density (v H p q A B t k : ℝ) :
    let dv := -3*H*v-A
    let ddv := 3*v^3-3*H*dv-B*v
    let dp := -3*H*p-(k+B)*q-v*t
    v*dp-ddv*q = -3*H*(v*p-dv*q)-v*(k*q+v*(t+3*v*q)) := by
  dsimp; ring

theorem forced_phase (v H p q A B t k P T S : ℝ)
    (ht : k*T=t+3*v*q) :
    let dv := -3*H*v-A
    let ddv := 3*v^3-3*H*dv-B*v
    let dp := -3*H*p-(k+B)*q-v*t
    let dP := -H*P+v*(q+v*T)
    dp+ddv*T+dv*(P+S) =
      -3*H*(p+dv*T)-(k+B)*(q+v*T)+3*v*dP-A*P+dv*S := by
  dsimp
  linear_combination v*ht

theorem forced_readout (v dv p q T : ℝ) :
    v*(p+dv*T)-dv*(q+v*T)=v*p-dv*q := by ring

theorem normalized_energy (r z u : ℝ) :
    2*r*(u*z)+2*z*(-2*z-u*r)= -4*z^2 := by ring

theorem driven_error (I₀ X err : ℝ) (hi : 0 < I₀)
    (h : X ≤ I₀+err)
    (h₂ : err ≤ ((46/10+250*2/3)*(44/100000000)+5/10000000000)*X
        +7*(44/100000000)*I₀) :
    err < (9/100000)*I₀ := by linarith

theorem induced_sign (I₀ early pc P : ℝ) (hi : 0 < I₀)
    (h₁ : (4/1000)*I₀ < early) (h₂ : (4/10)*early ≤ pc)
    (h₃ : |P-pc| ≤ (9/100000)*I₀) :
    (15/10000)*I₀ < P := by
  have h := (abs_le.mp h₃).1
  linarith

theorem stronger_induced_sign (I₀ early pc P : ℝ) (hi : 0 < I₀)
    (h₁ : (8/100)*I₀ < early) (h₂ : (4/10)*early ≤ pc)
    (h₃ : |P-pc| ≤ (9/100000)*I₀) :
    (319/10000)*I₀ < P := by
  have h := (abs_le.mp h₃).1
  linarith

theorem fast_injection (b : ℝ) (hb : 3 ≤ b) :
    (54/100)*(165/100)*b*(3/100)+2*(174/1000)+1/2 <
      (52/100)*b*(1-5*(3/100)) := by linarith

theorem early_window (b : ℝ) (hb : 1 ≤ b) (ht : b ≤ 3) :
    877/1000 ≤ b*(1-(123/1000)*b) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr ht)]
end Structure

#print axioms Structure.shear_removes_curvature
#print axioms Structure.wave_energy
#print axioms Structure.eliminate_shift
#print axioms Structure.density_gauge
#print axioms Structure.perturbed_energy
#print axioms Structure.constraint_propagation
#print axioms Structure.phase_inverse
#print axioms Structure.phase_jet
#print axioms Structure.solved_constraint
#print axioms Structure.angle_h
#print axioms Structure.regular_denominator
#print axioms Structure.retained_matrix
#print axioms Structure.fast_primitive
#print axioms Structure.transfer_coupling
#print axioms Structure.vector_reduction
#print axioms Structure.ladder
#print axioms Structure.interpolation
#print axioms Structure.slow_sum
#print axioms Structure.slow_density
#print axioms Structure.potential_transfer
#print axioms Structure.drift_identity
#print axioms Structure.adjoint_jet
#print axioms Structure.weight_recursion
#print axioms Structure.kernel_monotone
#print axioms Structure.kernel_positive
#print axioms Structure.amplitude_bound
#print axioms Structure.large_scale
#print axioms Structure.final_budget
#print axioms Structure.sign_pair
#print axioms Structure.complete_data
#print axioms Structure.clock_obstruction
#print axioms Structure.tracer_cold
#print axioms Structure.velocity_budget
#print axioms Structure.general_ladder
#print axioms Structure.marker_lapse
#print axioms Structure.marker_momentum
#print axioms Structure.marker_phase
#print axioms Structure.zero_contrast
#print axioms Structure.twice_gradient
#print axioms Structure.twice_shear
#print axioms Structure.twice_source
#print axioms Structure.twice_negative
#print axioms Structure.forced_shift
#print axioms Structure.forced_density
#print axioms Structure.forced_phase
#print axioms Structure.forced_readout
#print axioms Structure.normalized_energy
#print axioms Structure.driven_error
#print axioms Structure.induced_sign
#print axioms Structure.stronger_induced_sign
#print axioms Structure.fast_injection
#print axioms Structure.early_window
