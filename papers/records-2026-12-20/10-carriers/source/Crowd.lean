import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Energy envelopes hold even after arbitrary transverse recoil.
   Components p are the projections along the starting direction.
   The paper sums the one-body estimates for each final particle. -/
namespace Crowd

theorem fast_lower (p e : ℝ) (he : 0 ≤ e) (hs : p^2+4 ≤ e^2) :
    (788/1000)*p+2*(61567/100000) ≤ e := by
  have h : ((788/1000)*p+2*(61567/100000))^2 ≤ e^2 := by
    nlinarith [sq_nonneg ((61567/100000)*p-2*(788/1000)),
      sq_nonneg p]
  nlinarith

theorem daughter_lower (p e : ℝ) (he : 0 ≤ e)
    (hs : (16/25)*p^2+1 ≤ e^2) :
    (788/1000)*p+17255/100000 ≤ e := by
  have h : ((788/1000)*p+17255/100000)^2 ≤ e^2 := by
    nlinarith [sq_nonneg ((17255/100000)*(4/5)*p-985/1000),
      sq_nonneg p]
  nlinarith

theorem blocked (n incoming final : ℝ) (hn : 0 ≤ n) (hk : n ≤ 33)
    (hc : incoming^2=13)
    (hf : (788/1000)*(3*n)+2*n*(61567/100000)+2*(17255/100000) ≤ final) :
    n*incoming + 784/100000 ≤ final := by
  have u : incoming ≤ 360556/100000 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left u hn]

theorem released (incoming parents daughters : ℝ)
    (hi : 0 ≤ incoming) (hc : incoming^2=13)
    (hp : parents^2=12193) (hd : daughters^2=148) :
    parents+daughters+125/100000 < 34*incoming := by
  have x : 360555/100000 < incoming := by nlinarith
  have y : parents < 11042192/100000 := by nlinarith
  have z : daughters < 1216553/100000 := by nlinarith
  linarith

theorem kick (e b h : ℝ)
    (hk : 34^2*h^2=(34*e-b)^2-12193) :
    (34:ℝ)^2*(4+(87/34)^2+h^2)=(34*e-b)^2 := by
  linarith

theorem recoil (b e a : ℝ) (he : 0 ≤ a) (hb : b ≤ 34*e)
    (hs : (34*a)^2=(34*e-b)^2) : 34*a+b = 34*e := by
  have h1 : 0 ≤ 34*a := by linarith
  have h2 : 0 ≤ 34*e-b := by linarith
  have h3 : (34*a-(34*e-b))*(34*a+(34*e-b))=0 := by nlinarith
  rcases mul_eq_zero.mp h3 with z|z <;> linarith

theorem many (n margin g L r : ℝ) (hn : 0 < n)
    (small : L*r^2 < 2*n*margin)
    (bound : 2*n*(margin-g) ≤ L*r^2) : 0 < g := by
  by_contra! h
  nlinarith

theorem kick_bound (g δ κ jump n : ℝ) (hn : 0 < n) (hk : 0 < κ)
    (h : g ≤ δ) (curve : n*κ*jump^2 ≤ 2*g) :
    jump^2 ≤ 2*δ/(n*κ) := by
  apply (le_div_iff₀ (mul_pos hn hk)).mpr
  rw [mul_comm]
  linarith

#print axioms fast_lower
#print axioms daughter_lower
#print axioms blocked
#print axioms released
#print axioms kick
#print axioms recoil
#print axioms many
#print axioms kick_bound
end Crowd
