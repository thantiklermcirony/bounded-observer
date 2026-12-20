import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/- Hybrid lower branch. y=(9/100)r², l²=1+2ey+y² and
   g(y)=E_-(r)²=a+b y-2l. The spectral and derivative formulas
   are inputs. The inequalities here hold over the real numbers. -/
namespace HybridWave

local notation "aa" => (17/4 : ℝ)
local notation "bb" => (82/9 : ℝ)
local notation "ee" => (1/72 : ℝ)

theorem bounds (y l : ℝ) (hy : 0 ≤ y) (hl : 0 ≤ l)
    (eqn : l^2=1+2*ee*y+y^2) :
    y+ee < l ∧ l ≤ 1+y ∧ 7/10*(1+y) ≤ l := by
  have a : (y+ee)^2 < l^2 := by linarith
  have b : l^2 ≤ (1+y)^2 := by linarith
  have c : (7/10*(1+y))^2 ≤ l^2 := by
    linarith [sq_nonneg (y-1),sq_nonneg y]
  exact ⟨by nlinarith, by nlinarith, by nlinarith⟩

theorem mass_floor (r l E : ℝ) (hr : 0 ≤ r) (hl : 0 ≤ l)
    (hE : 0 ≤ E) (eqn : l^2=1+2*ee*(9/100*r^2)+(9/100*r^2)^2)
    (law : aa+bb*(9/100*r^2)-2*l ≤ E^2) :
    (3/2)^2+(4/5*r)^2 ≤ E^2 ∧ 4/5*r < E := by
  have h := (bounds _ l (by positivity) hl eqn).2.1
  have h1 : (3/2)^2+(4/5*r)^2 ≤ E^2 := by linarith
  exact ⟨h1, by nlinarith⟩

theorem moving_price (r E v : ℝ) (hr : 0 ≤ r) (hv : v ≤ 4/5)
    (hE : 4/5*r < E) : 0 < E-v*r := by
  linarith [mul_le_mul_of_nonneg_right hv hr]

/- t = g'(g-y g')+2y g g''. Since E³ E''(r)=(9/100)t,
   positive t gives positive radial curvature. This certificate
   replaces l by the lower bound 7(1+y)/10 after reducing powers. -/
set_option maxHeartbeats 1000000 in
theorem curvature (y l t : ℝ) (hy : 0 ≤ y) (hl : 0 ≤ l)
    (eqn : l^2=1+2*ee*y+y^2)
    (der : l^3*t =
      (bb*l-2*(y+ee))*(aa*l-2*(1+ee*y))*l -
      4*y*(1-ee^2)*(aa+bb*y-2*l)) : 0 < t := by
  have h := (bounds y l hy hl eqn).2.2
  have h1 := mul_le_mul_of_nonneg_right h hy
  have h2 := mul_le_mul_of_nonneg_right h (sq_nonneg y)
  have hs := mul_nonneg hy (sq_nonneg (y-1))
  have ht : 0 < l^3*t := by
    linarith only [der,eqn,congrArg (fun z : ℝ => z*l) eqn,
      congrArg (fun z : ℝ => z*y) eqn,h,h1,h2,hs,hy,sq_nonneg y,
      mul_nonneg hy (sq_nonneg y)]
  exact pos_of_mul_pos_right ht (by positivity)

theorem upper_speed (l E v : ℝ) (hl : 0 ≤ l) (hE : 0 < E)
    (eqn : l^2=49/8) (law : E^2=99/4+2*l)
    (slope : E*v*l=5*(82/100*l+18/100*(9/4+ee))) :
    9/10 < v ∧ E^2 < (9/2)^2+4^2 := by
  have lo : 247/100 < l := by nlinarith
  have hi : l < 248/100 := by nlinarith
  have up : E < 5451/1000 := by nlinarith
  constructor
  · apply lt_of_mul_lt_mul_left _ (show 0 ≤ E*l by positivity)
    linarith [mul_le_mul_of_nonneg_right up.le hl]
  · linarith

theorem pair_surplus (l k incoming outgoing daughter : ℝ)
    (hl : 0 ≤ l) (hk : 0 ≤ k) (hi : 0 ≤ incoming)
    (hp : l^2=1693216/10000) (hq : k^2=31136/10000)
    (a : incoming^2=12233/100+2*l)
    (b : outgoing^2=1737/100+2*k)
    (c : daughter^2=1737/100-2*k) :
    16/100 < incoming-outgoing-2*daughter := by
  have lp : 13012/1000 < l := by nlinarith
  have kq : 1764/1000 < k := by nlinarith
  have ku : k < 1765/1000 := by nlinarith
  have i : 12179/1000 < incoming := by nlinarith
  have o : outgoing < 4572/1000 := by nlinarith
  have d : daughter < 3721/1000 := by nlinarith
  linarith

#print axioms bounds
#print axioms mass_floor
#print axioms moving_price
#print axioms curvature
#print axioms upper_speed
#print axioms pair_surplus
end HybridWave
