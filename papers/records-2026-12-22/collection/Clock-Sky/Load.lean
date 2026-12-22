import Mathlib
namespace Load
def correction (x u h k : ℝ) := k*(x-u)^2*(x-u-h)^2

theorem sameHardware (u h k : ℝ) :
    correction u u h k = 0 ∧ correction (u+h) u h k = 0 ∧
    correction (u+2*h) u h k = 4*k*h^4 := by
  unfold correction
  constructor
  · ring
  constructor <;> ring

theorem flatStart (u h k : ℝ) :
    HasDerivAt (fun x : ℝ => correction x u h k) 0 u := by
  unfold correction
  convert (((hasDerivAt_id' u).sub_const u |>.pow 2 |>.const_mul k).mul
    ((((hasDerivAt_id' u).sub_const u).sub_const h).pow 2)) using 1
  simp [Pi.pow_apply]

theorem flatEnd (u h k : ℝ) :
    HasDerivAt (fun x : ℝ => correction x u h k) 0 (u+h) := by
  unfold correction
  convert (((hasDerivAt_id' (u+h)).sub_const u |>.pow 2 |>.const_mul k).mul
    ((((hasDerivAt_id' (u+h)).sub_const u).sub_const h).pow 2)) using 1
  simp [Pi.pow_apply]

theorem separated (u h k : ℝ) (hk : 0 < k) (hh : 0 < h) :
    0 < correction (u+2*h) u h k := by
  rw [(sameHardware u h k).2.2]
  positivity

theorem neededRank (m r e t : ℝ) (hm : 0 < m)
    (h : 1 - r/m ≤ (e+t)^2) : m * (1 - (e+t)^2) ≤ r := by
  have q : 1 - (e+t)^2 ≤ r/m := by linarith
  rw [le_div_iff₀ hm] at q
  linarith

theorem rank64 (r : ℕ)
    (h : 1 - (r:ℝ)/64 ≤ ((5:ℝ)/100+2/100)^2) : 64 ≤ r := by
  by_contra! hh
  have hr : (r:ℝ) ≤ 63 := by exact_mod_cast (show r ≤ 63 by omega)
  linarith

theorem rank256 (r : ℕ)
    (h : 1 - (r:ℝ)/256 ≤ ((5:ℝ)/100+51/10000)^2) : 256 ≤ r := by
  by_contra! hh
  have hr : (r:ℝ) ≤ 255 := by exact_mod_cast (show r ≤ 255 by omega)
  linarith

#print axioms sameHardware
#print axioms flatStart
#print axioms flatEnd
#print axioms separated
#print axioms neededRank
#print axioms rank64
#print axioms rank256
end Load
