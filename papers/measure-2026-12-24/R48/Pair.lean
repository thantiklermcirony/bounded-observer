import Mathlib

/- Conditional parts of the R48 argument. The differential equations,
   Hilbert space reduction and binomial moment inputs are in the paper. -/
namespace R48
open Real
noncomputable section

theorem sameClock (z h t e w : ℝ) (hz : 0 < z) :
    (w + e*z*t*h)/z - w/z = e*t*h := by
  field_simp
  ring

theorem localSound (m d : ℝ) (hm : 0 < m) (hd : 0 ≤ d) :
    0 ≤ 2*d/(m+2*d) ∧ 2*d/(m+2*d) < 1 :=
  ⟨by positivity, (div_lt_one (by positivity : 0 < m+2*d)).mpr (by linarith)⟩

theorem reciprocalGap (a b c : ℝ) (ha : 0 < a) (hb : 0 < b)
    (h : a^2 - b^2 = c) : a - b = c/(a+b) := by
  rw [eq_div_iff (by positivity : a+b ≠ 0)]
  linarith

theorem rateBounds (q z : ℝ) (hz : 0 ≤ z) (ho : z ≤ 1)
    (hl : 1+2*z ≤ q) (hu : q ≤ 81/16) :
    (1/3)*z^2 ≤ 4*z^2/(q*√q) ∧ 4*z^2/(q*√q) ≤ z := by
  have hq : 1 ≤ q := by linarith
  have hp : 0 < q := by linarith
  have hlo : 1 ≤ √q := by
    exact Real.one_le_sqrt.mpr hq
  have hhi : √q ≤ 9/4 := (Real.sqrt_le_iff).mpr ⟨by norm_num,by linarith⟩
  have hm : 0 < q*√q := by positivity
  have hu' : q*√q ≤ (81/16)*(9/4) := mul_le_mul hu hhi (by positivity) (by norm_num)
  have hsq := Real.sq_sqrt hp.le
  have haux := mul_nonneg (sq_nonneg (√q-1)) (show 0 ≤ 2*√q+1 by positivity)
  have hl' : 4*z ≤ q*√q := by nlinarith [congrArg (fun a : ℝ => a*√q) hsq]
  constructor
  · rw [le_div_iff₀ hm]
    nlinarith [mul_le_mul_of_nonneg_left hu' (sq_nonneg z)]
  · rw [div_le_iff₀ hm]
    nlinarith [mul_le_mul_of_nonneg_left hl' hz]

theorem sinSlope (a b r : ℝ) (lo : -(1/3) ≤ b) (hi : a ≤ 1/3)
    (hr : 0 < r) (h : (1/9)*r ≤ a-b) :
    (sin b - sin a)/2 ≤ -(17/324)*r := by
  have hab : b < a := by linarith
  obtain ⟨c,hc,hd⟩ := exists_hasDerivAt_eq_slope sin cos hab
    continuous_sin.continuousOn (fun x _ => hasDerivAt_sin x)
  have hsq : c^2 ≤ 1/9 := by
    nlinarith [hc.1,hc.2,mul_nonneg
      (show 0 ≤ c+1/3 by linarith [hc.1]) (show 0 ≤ 1/3-c by linarith [hc.2])]
  have hc' : 17/18 ≤ cos c := by linarith [one_sub_sq_div_two_le_cos (x:=c)]
  rw [eq_div_iff (by linarith : a-b ≠ 0)] at hd
  nlinarith [mul_le_mul_of_nonneg_right hc' (sub_nonneg.mpr hab.le)]

theorem midSquare (a b : ℝ) :
    sin ((a+b)/2)^2 ≤ (a^2+b^2)/2 := by
  have h := sq_le_sq.mpr (Real.abs_sin_le_abs (x:=(a+b)/2))
  nlinarith [sq_nonneg (a-b)]

def W (xx yy zz yz zy : ℝ) : ℝ :=
  xx + (3/5)*(yy-zz) - (4/5)*(yz+zy)

theorem product (a b c x y z : ℝ) (ha : a^2+b^2+c^2 ≤ 1)
    (hx : x^2+y^2+z^2 ≤ 1) :
    W (a*x) (b*y) (c*z) (b*z) (c*y) ≤ 1 := by
  unfold W
  linarith [sq_nonneg (a-x),sq_nonneg (b-(3*y-4*z)/5),
            sq_nonneg (c-(-4*y-3*z)/5)]

variable {ι : Type} [Fintype ι]
def avg (w f : ι → ℝ) := ∑ i, w i * f i

theorem comparison {w f g : ι → ℝ} (hw : ∀ i, 0 ≤ w i)
    (h : ∀ i, f i ≤ g i) : avg w f ≤ avg w g :=
  Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (h i) (hw i))

theorem avgConst {w : ι → ℝ} (hw : ∑ i, w i = 1) (r : ℝ) :
    avg w (fun _ => r) = r := by
  simp [avg, ← Finset.sum_mul,hw]

theorem separable (w a b c x y z : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (h1 : ∑ i, w i = 1) (ha : ∀ i, a i ^ 2+b i ^ 2+c i ^ 2 ≤ 1)
    (hx : ∀ i, x i ^ 2+y i ^ 2+z i ^ 2 ≤ 1) :
    avg w (fun i => W (a i*x i) (b i*y i) (c i*z i) (b i*z i) (c i*y i)) ≤ 1 :=
  le_trans (comparison (g:=fun _ => 1) hw (fun i => product _ _ _ _ _ _ (ha i) (hx i)))
    (avgConst h1 _).le

theorem witness (r yy yz : ℝ) (hr : 0 < r) (hy : yy ≤ r/16) (hc : yz ≤ -(17/324)*r) :
    1+r/18 ≤ W (1-yy) yy 0 yz yz := by
  unfold W
  linarith

theorem pairSeparation (w a b : ι → ℝ) (r : ℝ) (hr : 0 < r)
    (hw : ∀ i, 0 ≤ w i) (h1 : ∑ i, w i = 1)
    (hlo : ∀ i, -(1/3) ≤ b i) (hhi : ∀ i, a i ≤ 1/3)
    (hs : ∀ i, (1/9)*r ≤ a i-b i)
    (hm : avg w (fun i => (a i ^ 2+b i ^ 2)/2) ≤ r/16) :
    let yy := avg w (fun i => sin ((a i+b i)/2)^2)
    let yz := avg w (fun i => (sin (b i)-sin (a i))/2)
    1+r/18 ≤ W (1-yy) yy 0 yz yz := by
  apply witness _ _ _ hr
  · exact le_trans (comparison hw (fun i => midSquare (a i) (b i))) hm
  · exact le_trans (comparison (g:=fun _ => -(17/324)*r) hw
      (fun i => sinSlope _ _ _ (hlo i) (hhi i) hr (hs i))) (avgConst h1 _).le

theorem integratedVariance (r : ℝ) :
    (1/4)*(r/4 - r^2/2 + r^2/3) ≤ r/16 := by nlinarith [sq_nonneg r]

theorem squareCompletion (z d : ℝ) (hz : 0 < z) :
    1+2*z+2*(1/2+d)*z^2+z^4/(1+z)^2*d^2 =
      (1+z+z^2/(1+z)*d)^2 := by
  field_simp
  ring

theorem positiveBranch (z d : ℝ) (hz : 0 < z) (hd : -(1/2) ≤ d) :
    0 < 1+z+z^2/(1+z)*d := by
  rw [div_mul_eq_mul_div, ← neg_lt_iff_pos_add, ← neg_div, div_lt_iff₀ (by positivity : 0 < 1+z)]
  nlinarith [mul_le_mul_of_nonneg_left hd (sq_nonneg z)]

theorem affineStep (z d r : ℝ) :
    (1+z+z^2/(1+z)*(d+r)) - (1+z+z^2/(1+z)*d) =
      z^2/(1+z)*r := by ring

theorem acousticMargin (z d : ℝ) (hz : 0 < z) (hd : d^2 ≤ 1/4) :
    0 < 2 - d^2*(2*z^3*(z+4))/(1+z)^4 := by
  rw [sub_pos,div_lt_iff₀ (by positivity : 0 < (1+z)^4)]
  have h := mul_le_mul_of_nonneg_right hd (show 0 ≤ 2*z^3*(z+4) by positivity)
  linarith [show 0 < 2 + 8*z + 12*z^2 + 6*z^3 + (3/2)*z^4 by positivity]

theorem inversion (a b c r e : ℝ) (hr : 0 < r) (he : 0 < e) :
    ((a+2*b*r+c*r^2) - 2*a + (a-2*b*r+c*r^2))/(2*r^2*e) = c/e := by
  field_simp
  ring

theorem curvatureSign (b h l v : ℝ) (e : h^2 = b^2+2*b*v+l*v^2) :
    l*h^2 - (b+l*v)^2 = -(1-l)*b^2 := by rw [e]; ring

theorem causalLimit (D a b : ℝ) (h : D ≤ a-b) (g : D < 2*b) (ha : a ≤ 1) :
    D < 2/3 := by linarith

theorem choiceCost (x a b e : ℝ) (h₁ : |x-a| ≤ e) (h₂ : |x-b| ≤ e) :
    |a-b| / 2 ≤ e := by
  rw [abs_le] at h₁ h₂
  rw [div_le_iff₀ (by norm_num : (0:ℝ) < 2),abs_le]
  constructor <;> linarith

theorem fourth (n : ℝ) (hn : 2 ≤ n) :
    8*(3*(n-2)^2/16+1) ≤ 2*n^2 := by nlinarith

theorem coincide (l r a b q : ℝ) (hl : 0 ≤ l) (hu : l ≤ 1)
    (ha : a ≤ l^4*r^2/8) (hb : b ≤ l^2*r^2/4)
    (hq : q ≤ (a+b)/8) : q ≤ 3*l^2*r^2/64 := by
  have h : l^2 ≤ 1 := by nlinarith
  have i : l^4 ≤ l^2 := by nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg l)]
  linarith [mul_le_mul_of_nonneg_right i (sq_nonneg r)]

theorem detection (p v u t : ℝ) (ht : 0 < t)
    (hu : 0 ≤ u) (hp : t/3240 ≤ p) (hv : v ≤ t/16)
    (hc : p^2 ≤ v*u) : t/656100 ≤ u := by
  have h : (t/3240)^2 ≤ p^2 := by
    gcongr
  apply le_of_mul_le_mul_right _ ht
  nlinarith [mul_le_mul_of_nonneg_right hv hu]

theorem necessaryCopies (d r t : ℝ)
    (hd : 1/2 ≤ d) (hu : d^2 ≤ r*t/64) : 16 ≤ r*t := by
  nlinarith

theorem correlatedVariance (m yy yz : ℝ) :
    1+(m-1)*(yy+4*yz)/5 =
      1-(m-1)*(W (1-yy) yy 0 yz yz-1)/2 := by
  unfold W
  ring

#print axioms sameClock
#print axioms localSound
#print axioms reciprocalGap
#print axioms rateBounds
#print axioms sinSlope
#print axioms midSquare
#print axioms product
#print axioms comparison
#print axioms avgConst
#print axioms separable
#print axioms witness
#print axioms pairSeparation
#print axioms integratedVariance
#print axioms squareCompletion
#print axioms positiveBranch
#print axioms affineStep
#print axioms acousticMargin
#print axioms inversion
#print axioms curvatureSign
#print axioms causalLimit
#print axioms choiceCost
#print axioms fourth
#print axioms coincide
#print axioms detection
#print axioms necessaryCopies
#print axioms correlatedVariance
end
end R48
