import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Positivity

namespace Record239
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000
open Finset


/- The components of t² times the wave map residual.
   x and y are t times the two independent profile derivatives.
   c, u, v and m stand for components of the four connection terms.
   p, q are components of the two signal tangent vectors. -/
def jet (c u v m p q x y : ℝ) :=
  c + (p + 2*u)*x + (q + 2*v)*y + 4*m*x*y

theorem four_jets (c u v m p q : ℝ) :
    (jet c u v m p q 0 0 = 0 ∧ jet c u v m p q 1 0 = 0 ∧
     jet c u v m p q 0 1 = 0 ∧ jet c u v m p q 1 1 = 0) ↔
    c = 0 ∧ u = -p/2 ∧ v = -q/2 ∧ m = 0 := by
  unfold jet
  constructor
  · rintro ⟨h0,h1,h2,h3⟩
    refine ⟨?_,?_,?_,?_⟩ <;> linarith
  · rintro ⟨rfl,rfl,rfl,rfl⟩
    exact ⟨by ring,by ring,by ring,by ring⟩

theorem all_jets (c u v m p q : ℝ) :
    (∀ x y, jet c u v m p q x y = 0) ↔
    c = 0 ∧ u = -p/2 ∧ v = -q/2 ∧ m = 0 := by
  constructor
  · intro h
    exact (four_jets c u v m p q).mp ⟨h 0 0,h 1 0,h 0 1,h 1 1⟩
  · rintro ⟨rfl,rfl,rfl,rfl⟩ x y
    unfold jet
    ring

/- h_yi is zero: differentiating ∂i h_yy = -h_yi in y gives
   zero on the left, by equality of mixed partials. -/
theorem perpendicular (hyi dyhyi dyid dIyd : ℝ)
    (mix : dyid = dIyd) (comm : dIyd = 0)
    (metric : dyid = -dyhyi) (transport : dyhyi = -hyi/2) :
    hyi = 0 := by linarith

theorem no_cross_term (hij dihYj : ℝ) (h : dihYj = 0)
    (compat : dihYj = -hij/2) : hij = 0 := by linarith

theorem warp_product (hy h dyh : ℝ) (h1 : dyh = -h) :
    hy * h + hy * dyh = 0 := by rw [h1]; ring

theorem curvature_component (v d : ℝ) (trans : d = -v/2) :
    -(1/2 : ℝ)*d - 0 = v/4 := by linarith

theorem ambient_flat_impossible (v d : ℝ) (signal : v ≠ 0)
    (trans : d = -v/2) (flat : -(1/2 : ℝ)*d - 0 = 0) : False := by
  have hh := curvature_component v d trans
  exact signal (by linarith)

def scale (e b : ℝ) := e + b/2 - 1/4

/- The trace reversed Einstein equations, with the two profiles
   encoded by their local squared angular speeds f and g. -/
theorem ricci_tt (t e b f g : ℝ) (ht : 0 < t) :
    scale e b /t^2 + (scale e b / t + f + g) /t + 1/(2*t^2)
    = (2*e+b)/t^2 + (f+g)/t := by
  unfold scale
  field_simp
  ring

theorem ricci_zz (t e b f g : ℝ) (ht : 0 < t) :
    -(scale e b /t^2) + (scale e b / t + f + g) /t = (f+g)/t := by
  field_simp
  ring

theorem ricci_tz (t f g : ℝ) :
    (-f + g)/t = - (f/t) + g/t := by ring

theorem minimal_warp (power h slope : ℝ) (hpos : h ≠ 0)
    (law : slope = -power*h) (preserved : h + slope = 0) : power = 1 := by
  apply mul_right_cancel₀ hpos
  linarith

theorem crossed_energy (x y : ℝ) :
    (x+y)^2 - (y-x)^2 = 4*x*y := by ring

/- Given tdot=d, r=t^A, k=A/t, w is the sum of angular speeds
   squared in area time. The two equations are ordinary chain rules. -/
theorem expansion_cost (d r k w dr dd : ℝ)
    (hp : dr = k*r*d) (hd : dd = -(k+w)*d^2) :
    dr*d + r*dd = -(r*(w*d^2)) := by rw [hp,hd]; ring

theorem squared_speed_budget (x y X Y r : ℝ) (hr : 0 < r) :
    0 ≤ r*(x^2 + y^2) - 2*(x*X + y*Y) + (X^2 + Y^2)/r := by
  have h : 0 ≤ ((r*x-X)^2 + (r*y-Y)^2)/r := by positivity
  convert h using 1
  field_simp
  ring

theorem integrated_cost (x y k drop : ℝ) (hk : 0 < k)
    (h : ∀ X Y : ℝ, 0 ≤ drop - 2*(x*X+y*Y) + (X^2+Y^2)*k) :
    x^2+y^2 ≤ k*drop := by
  specialize h (x/k) (y/k)
  field_simp at h
  nlinarith

theorem two_turn_cost (f g k drop : ℝ) (hk : 0 < k)
    (h : ∀ X Y : ℝ, 0 ≤ drop - 2*(2*Real.pi*f*X + 2*Real.pi*g*Y)
      + (X^2+Y^2)*k) :
    4*Real.pi^2*(f^2+g^2) ≤ k*drop := by
  convert integrated_cost (2*Real.pi*f) (2*Real.pi*g) k drop hk h using 1
  ring_nf

theorem deadline (cost k initial final : ℝ) (hk : 0 < k)
    (hf : 0 < final) (hi : 0 < initial)
    (h : cost ≤ k*(initial-final)) : cost/initial < k := by
  apply (div_lt_iff₀ hi).mpr
  nlinarith [mul_pos hk hf]

theorem constant_velocity (p q k : ℝ) (hk : k ≠ 0) :
    k*((p/k)^2+(q/k)^2)*k = p^2+q^2 := by field_simp

def readPort (a b : ℝ) := Real.sin (a+b)^2

theorem orientation (a b : ℝ) : readPort (-a) (-b) = readPort a b := by
  unfold readPort
  rw [← neg_add,Real.sin_neg]
  ring

theorem opposite (a : ℝ) : readPort a (-a) = 0 := by simp [readPort]

theorem exact_gain (a : ℝ) : readPort a a = 1 ↔ Real.cos (2*a) = 0 := by
  unfold readPort
  rw [← two_mul]
  have h := Real.sin_sq_add_cos_sq (2*a)
  constructor
  · intro hh
    nlinarith
  · intro hh
    rw [hh] at h
    linarith

theorem quarter_turn : readPort (Real.pi/4) (Real.pi/4) = 1 := by
  rw [exact_gain,show (2:ℝ)*(Real.pi/4)=Real.pi/2 by ring]
  exact Real.cos_pi_div_two

theorem two_signs (a b : ℝ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) :
    readPort (a*(Real.pi/4)) (b*(Real.pi/4)) = (1+a*b)/2 := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    simp only [one_mul,neg_mul,mul_one,neg_neg]
  · rw [quarter_turn]; ring
  · rw [opposite]; ring
  · unfold readPort
    simp
  · rw [orientation,quarter_turn]; ring

theorem tilt_error (a b : ℝ) :
    (1-readPort a b + readPort a (-b))/2 =
    (1-Real.sin (2*a)*Real.sin (2*b))/2 := by
  unfold readPort
  rw [Real.sin_add,Real.sin_add,Real.cos_neg,Real.sin_neg,
    Real.sin_two_mul,Real.sin_two_mul]
  ring

theorem error_bound (x : ℝ) : Real.sin x ^2 ≤ x^2 := by
  have h : |Real.sin x| ≤ |x| := Real.abs_sin_le_abs
  nlinarith [sq_abs (Real.sin x),sq_abs x,abs_nonneg x,abs_nonneg (Real.sin x)]


/-- A continuous proper-time form. No integral inequality is assumed.
    X,Y are lifted signal distances, P is the corrected expansion,
    K is the elapsed weighted time. -/
theorem duration_drop (X Y K P u v r : ℝ → ℝ)
    {a b : ℝ} (hab : a ≤ b) (hk : 0 < K b - K a)
    (hr : ∀ t ∈ Set.Icc a b, 0 < r t)
    (hx : ∀ t ∈ Set.Icc a b, HasDerivAt X (u t) t)
    (hy : ∀ t ∈ Set.Icc a b, HasDerivAt Y (v t) t)
    (hK : ∀ t ∈ Set.Icc a b, HasDerivAt K (1/r t) t)
    (hP : ∀ t ∈ Set.Icc a b, HasDerivAt P (-(r t*(u t^2+v t^2))) t) :
    (X b-X a)^2 + (Y b-Y a)^2 ≤ (K b-K a)*(P a-P b) := by
  apply integrated_cost _ _ _ _ hk
  intro c d
  let F := fun t => -P t - 2*(c*X t+d*Y t) + (c^2+d^2)*K t
  have diff : ∀ t ∈ Set.Icc a b, HasDerivAt F
      (- (-(r t*(u t^2+v t^2))) - 2*(c*u t+d*v t) + (c^2+d^2)*(1/r t)) t := by
    intro t ht
    exact ((hP t ht).neg.sub ((((hx t ht).const_mul c).add
      ((hy t ht).const_mul d)).const_mul 2)).add ((hK t ht).const_mul (c^2+d^2))
  have mono : MonotoneOn F (Set.Icc a b) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc a b)
    · exact fun t ht => (diff t ht).continuousAt.continuousWithinAt
    · exact fun t ht => (diff t (interior_subset ht)).differentiableAt.differentiableWithinAt
    · intro t ht
      rw [(diff t (interior_subset ht)).deriv]
      convert squared_speed_budget (u t) (v t) c d (r t) (hr t (interior_subset ht)) using 1
      ring
  have h := mono (Set.left_mem_Icc.mpr hab) (Set.right_mem_Icc.mpr hab) hab
  unfold F at h
  linarith


/-- Scalar projection of the chord argument along the initial chord.
    r is the contraction, d is the initial separation. -/
theorem chord_floor (h r d d1 d2 δ l : ℝ) (hh : 0 < h)
    (hr : r < 1) (hl : 0 ≤ l)
    (clock : d2 - 2*d1 + d ≤ 2*δ*h^2)
    (first : d1 - r*d ≤ δ*l*(1-r))
    (second : r*d1 - d2 ≤ δ*l*(1-r)) :
    (1-r)^2*d / (2*h^2 + (3-r)*l*(1-r)) ≤ δ := by
  have hp : 0 < 1-r := by linarith
  have hq : 0 < 3-r := by linarith
  apply (div_le_iff₀ (by positivity : 0 < 2*h^2+(3-r)*l*(1-r))).mpr
  have e := mul_le_mul_of_nonneg_left first (by linarith : 0 ≤ 2-r)
  linarith

theorem chord_invisible (h r d d1 d2 l : ℝ) (hh : 0 < h) (hr : r < 1)
    (hl : 0 ≤ l) (hd : 0 < d) (clock : d2 - 2*d1 + d ≤ 0)
    (first : d1 = r*d) (second : d2 = r*d1) : False := by
  have h0 := chord_floor h r d d1 d2 0 l hh hr hl (by linarith)
    (by rw [first]; ring_nf; exact le_rfl) (by rw [second]; ring_nf; exact le_rfl)
  have hp : 0 < 1-r := by linarith
  have hq : 0 < 3-r := by linarith
  exact (not_lt_of_ge h0) (by positivity)

theorem gauss_floor (mixed bend δ M : ℝ)
    (hu : 1/4 = mixed^2 - bend)
    (ht : 0 ≤ mixed) (hi : mixed ≤ δ/2) (hb : -bend ≤ δ*M) :
    1 ≤ δ^2 + 4*M*δ := by
  nlinarith

/-- The odd parts of two normalized equation residuals are bounded.
    The two rate coefficients use the same kinetic law. -/
theorem rate_floor (κ b l m ε : ℝ) (hl : |κ+l*b| ≤ ε)
    (hm : |κ+m*b| ≤ ε) (hp : 0 < |l| + |m|) :
    |κ| * |l-m| / (|l| + |m|) ≤ ε := by
  apply (div_le_iff₀ hp).mpr
  calc
    _ = |l*(κ+m*b) + (-m)*(κ+l*b)| := by
      rw [← abs_mul]
      congr 1
      ring
    _ ≤ |l*(κ+m*b)| + |(-m)*(κ+l*b)| := abs_add_le _ _
    _ ≤ |l| * ε + |m| * ε := by
      rw [abs_mul,abs_mul,abs_neg]
      exact add_le_add (mul_le_mul_of_nonneg_left hm (abs_nonneg _))
        (mul_le_mul_of_nonneg_left hl (abs_nonneg _))
    _ = _ := by ring

theorem exact_two_rates (d p H Hy l m : ℝ)
    (hd : d ≠ 0) (hh : H ≠ 0) (hne : l ≠ m)
    (h1 : (d-2*p)*H + d*l*Hy = 0)
    (h2 : (d-2*p)*H + d*m*Hy = 0) :
    d = 2*p ∧ Hy = 0 := by
  have h : (l-m)*(d*Hy) = 0 := by linarith
  have H0 : Hy = 0 :=
    (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hne))).resolve_left hd
  rw [H0,mul_zero,add_zero] at h1
  exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_right hh),H0⟩

theorem odd_residual (r s ε : ℝ) (hr : |r| ≤ ε) (hs : |s| ≤ ε) :
    |(r-s)/2| ≤ ε := by
  rw [abs_le] at hr hs ⊢
  constructor <;> linarith

theorem balanced_residual (k l m : ℝ) (h : l+m ≠ 0) :
    k + l*(-2*k/(l+m)) = -(k + m*(-2*k/(l+m))) := by field_simp; ring

theorem clock_split (p q l : ℝ) :
    2*p*(q+(l-1)*p)-2*p*q = 2*(l-1)*p^2 := by ring

theorem curvature_split (rate W s : ℝ) (hs : 0 < s) (hw : 0 < W) :
    2*s^3*(rate-1)*W = 0 ↔ rate = 1 := by
  rw [mul_eq_zero,mul_eq_zero]
  have pos : 0 < 2*s^3 := by positivity
  simp [pos.ne',hw.ne',sub_eq_zero]

theorem transverse_norm (a b c d : ℝ) :
    (a*c-b*d)^2 + 2*(a*d+b*c)^2 + (b*d-a*c)^2 =
    2*(a^2+b^2)*(c^2+d^2) := by ring

theorem overlap_cannot_cancel (a b c d : ℝ) (ha : 0 < a^2+b^2)
    (hb : 0 < c^2+d^2) (h1 : a*c-b*d = 0) (h2 : a*d+b*c = 0) : False := by
  have he := transverse_norm a b c d
  rw [h1,h2,show b*d-a*c = 0 by linarith] at he
  have h : 0 < 2*(a^2+b^2)*(c^2+d^2) := by positivity
  linarith

theorem projection_at_light (a g : ℝ) :
    ((1+a*g^2)-1)*(1-1+a) - (1-a)^2*g^2 = (2*a-1)*g^2 := by ring

theorem fast_root (g : ℝ) (hg : 0 < g) :
    let c := (Real.sqrt (g^2+4)+g)/2
    1 < c ∧ (c^2-1)^2 - g^2*c^2 = 0 := by
  have hs := Real.sq_sqrt (by positivity : 0 ≤ g^2+4)
  have hh := Real.sqrt_nonneg (g^2+4)
  have hl : 2 ≤ Real.sqrt (g^2+4) := by nlinarith
  dsimp
  refine ⟨by linarith, ?_⟩
  have h : ((Real.sqrt (g^2+4)+g)/2)^2-1 = g*((Real.sqrt (g^2+4)+g)/2) := by
    nlinarith
  rw [h]
  ring

theorem no_real_frequency (a u v k w : ℝ) (ha : 0 < a)
    (hu : 0 < u) (hv : 0 ≤ v) (hk : k ≠ 0) :
    0 < w^2+a*(u*(w-k)^2+v*(w+k)^2) := by
  by_cases h : w = 0
  · subst w
    simp only [zero_sub,neg_sq,zero_add]
    positivity
  · positivity

theorem no_projection_fix (a g u v k w : ℝ) (hg : g ≠ 0)
    (hu : 0 < u) (hv : 0 ≤ v) (hk : k ≠ 0)
    (cone : 0 ≤ (2*a-1)*g^2) (mode : w^2+a*(u*(w-k)^2+v*(w+k)^2) = 0) :
    False := by
  have hp : 0 ≤ 2*a-1 := nonneg_of_mul_nonneg_left cone (sq_pos_of_ne_zero hg)
  exact (no_real_frequency a u v k w (by linarith) hu hv hk).ne' mode

end

#print axioms four_jets
#print axioms all_jets
#print axioms perpendicular
#print axioms no_cross_term
#print axioms warp_product
#print axioms curvature_component
#print axioms ambient_flat_impossible
#print axioms ricci_tt
#print axioms ricci_zz
#print axioms ricci_tz
#print axioms minimal_warp
#print axioms crossed_energy
#print axioms expansion_cost
#print axioms squared_speed_budget
#print axioms integrated_cost
#print axioms two_turn_cost
#print axioms deadline
#print axioms constant_velocity
#print axioms orientation
#print axioms opposite
#print axioms exact_gain
#print axioms quarter_turn
#print axioms two_signs
#print axioms tilt_error
#print axioms error_bound
#print axioms duration_drop
#print axioms chord_floor
#print axioms chord_invisible
#print axioms gauss_floor
#print axioms rate_floor
#print axioms exact_two_rates
#print axioms odd_residual
#print axioms balanced_residual
#print axioms clock_split
#print axioms curvature_split
#print axioms transverse_norm
#print axioms overlap_cannot_cancel
#print axioms projection_at_light
#print axioms fast_root
#print axioms no_real_frequency
#print axioms no_projection_fix
end Record239
