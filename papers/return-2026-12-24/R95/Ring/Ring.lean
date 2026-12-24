import Mathlib
namespace BO95.Ring
open Polynomial

theorem eleven (N D P Q : ℂ[X]) (s : Finset ℂ) (hc : s.card = 11)
    (hn : N.natDegree ≤ 6) (hd : D.natDegree ≤ 4)
    (hp : P.natDegree ≤ 6) (hq : Q.natDegree ≤ 4)
    (d : ∀ w ∈ s, D.eval w ≠ 0) (q : ∀ w ∈ s, Q.eval w ≠ 0)
    (eq : ∀ w ∈ s, N.eval w / D.eval w = P.eval w / Q.eval w) :
    N*Q = P*D := by
  apply eq_of_natDegree_lt_card_of_eval_eq' _ _ s
  · intro w hw
    simp only [eval_mul]
    exact (div_eq_div_iff (d w hw) (q w hw)).mp (eq w hw)
  · have t := natDegree_mul_le (p := N) (q := Q)
    have u := natDegree_mul_le (p := P) (q := D)
    omega

theorem reduced (N D P Q : ℂ[X]) (s : Finset ℂ) (k : ℕ)
    (hc : k + 4 < s.card)
    (hn : N.natDegree ≤ k) (hd : D.natDegree ≤ 4)
    (hp : P.natDegree ≤ k) (hq : Q.natDegree ≤ 4)
    (eq : ∀ w ∈ s, N.eval w * Q.eval w = P.eval w * D.eval w) :
    N*Q = P*D := by
  apply eq_of_natDegree_lt_card_of_eval_eq' _ _ s
  · intro w hw
    simp only [eval_mul]
    exact eq w hw
  · have t := natDegree_mul_le (p := N) (q := Q)
    have u := natDegree_mul_le (p := P) (q := D)
    omega

theorem endpoint (u v E z w : ℂ) :
    (u-2*z*w-v*w^2)^2 =
      (-u+(4*z-2*E)*w-v*w^2)*(2*E*w-v*w^2-u) +
      4*w^2*((E-z)^2-u*v+2*z*v*w) := by ring

theorem conserve (u v E z : Fin 3 → ℂ) (w : ℂ)
    (hu : ∑ i, u i = 0) (hv : ∑ i, v i = 0)
    (he : ∑ i, E i = 1) (hz : ∑ i, z i = 0) :
    ∑ i, (-u i+(4*z i-2*E i)*w-v i*w^2) = -2*w := by
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_neg_distrib,
    ← Finset.sum_mul, ← Finset.mul_sum, hu, hv, he, hz]
  ring

theorem octagon {a b q r c : ℂ} (top : b - a = c)
    (constant : (b*r)*q - (a*q)*r = -c) (hne : c ≠ 0) :
    q*r = -1 := by
  apply mul_left_cancel₀ hne
  calc
    c * (q * r) = (b*r)*q - (a*q)*r := by rw [← top]; ring
    _ = c * (-1) := by rw [constant]; ring

theorem samePoles {N D P Q : ℂ[X]} (eq : N*Q = P*D) (w : ℂ)
    (dp : D.eval w = 0) (np : N.eval w ≠ 0) : Q.eval w = 0 := by
  have h := congrArg (fun f : ℂ[X] => f.eval w) eq
  simp only [eval_mul, dp, mul_zero] at h
  exact (mul_eq_zero.mp h).resolve_left np

theorem photon (a b w k : ℂ) (h : w ≠ a) (g : k ≠ 0) (e : 1-b*w ≠ 0) :
    (k*a-k*(1-a*b)*w-k*b*w^2)^2/(k*(1+a*b)*w-k*b*w^2-k*a) =
      k*(w-a)*(1+b*w)^2/(1-b*w) := by
  rw [show k*(1+a*b)*w-k*b*w^2-k*a=k*(w-a)*(1-b*w) by ring]
  have hp := sub_ne_zero.mpr h
  field_simp
  ring

theorem residue (a b r k : ℂ) (hb : b*r=1) :
    k*(r-a)*(1+b*r)^2 = (-b)*(-4*k*r*(r-a)) := by
  rw [hb]
  linear_combination -4*k*(r-a) * hb

theorem noCancel (u v E z w : ℂ)
    (h : 2*E*w-v*w^2-u = 0) (hz : u-2*z*w-v*w^2 = 0) (hw : w ≠ 0) :
    E^2-z^2-u*v=0 := by
  have h1 : E-z-v*w = 0 := by
    apply (mul_eq_zero.mp (show (E-z-v*w)*w = 0 by linear_combination h/2 + hz/2)).resolve_right hw
  have h2 : u = (E+z)*w := by linear_combination -h/2+hz/2
  rw [h2, show E = z+v*w by linear_combination h1]
  ring

#print axioms eleven
#print axioms reduced
#print axioms endpoint
#print axioms conserve
#print axioms octagon
#print axioms samePoles
#print axioms photon
#print axioms residue
#print axioms noCancel
end BO95.Ring
