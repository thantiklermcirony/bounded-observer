import Mathlib

namespace BO103
noncomputable section
open Finset

-- Clock rates cancel on a directed triangle.
theorem triangle (A B C D E F x y z : ℝ) (hx : x ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) :
    (x/y*A)*(y/z*B)*(z/x*C) - (y/x*D)*(z/y*E)*(x/z*F) = A*B*C-D*E*F := by
  field_simp

theorem calibrate {I : Type*} (A : I → I → ℝ) (o : I)
    (pos : ∀ i j, 0 < A i j)
    (cycle : ∀ i j, A o i * A i j * A j o = A i o * A j i * A o j) :
    ∃ h : I → ℝ, (∀ i, 0 < h i) ∧ ∀ i j, h i * A i j = h j * A j i := by
  refine ⟨fun i => A o i / A i o, fun i => div_pos (pos _ _) (pos _ _), ?_⟩
  intro i j
  have hi := (pos i o).ne'
  have hj := (pos j o).ne'
  field_simp
  linarith [cycle i j]

theorem chord (a b x y h k : ℝ) (ax : a < x) (xy : x < y) (yb : y < b)
    (recip : h * ((b-y)/(b-x)) = k * ((x-a)/(y-a))) :
    h / ((x-a)*(b-x)) = k / ((y-a)*(b-y)) := by
  have bx : b-x ≠ 0 := by linarith
  have by' : b-y ≠ 0 := by linarith
  have ya : y-a ≠ 0 := by linarith
  have xa : x-a ≠ 0 := by linarith
  field_simp at recip ⊢
  linarith

theorem obstruction (A B C D E F l : ℝ)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hC : 0 ≤ C)
    (x : A ≤ l * D) (y : B ≤ l * E) (z : C ≤ l * F) :
    A*B*C ≤ l^3*(D*E*F) := by
  calc
    _ ≤ l*D*(l*E)*(l*F) :=
      mul_le_mul (mul_le_mul x y hB (hA.trans x)) z hC
        (mul_nonneg (hA.trans x) (hB.trans y))
    _ = _ := by ring

-- A pair completed by a signed third axis admits no fourth axis.
section
variable {R : Type*} [Ring R]

theorem two_swaps (a b d : R) (da : d*a = -(a*d)) (db : d*b = -(b*d)) :
    d*(a*b) = a*b*d := by
  rw [← mul_assoc, da, neg_mul, mul_assoc, db, mul_neg, neg_neg, mul_assoc]

theorem fourth (a b c d t : R) (da : d*a = -(a*d)) (db : d*b = -(b*d))
    (dc : d*c = -(c*d)) (dt : d*t = t*d) (tc : t*(a*b) = c)
    (cc : c*c = 1) (dd : d*d = 1) :
    (1 : R) = -1 := by
  have eq : d*c = c*d := by
    conv_lhs => rw [← tc, ← mul_assoc, dt, mul_assoc, two_swaps a b d da db, ← mul_assoc, tc]
  have bad : d*c = -(d*c) := dc.trans (congrArg Neg.neg eq.symm)
  have r := congrArg (fun x => d*x*c) bad
  simp only [mul_neg, neg_mul, ← mul_assoc, dd, one_mul, cc] at r
  exact r

theorem flip (a b c m : R) (ma : m*a = -(a*m)) (mb : m*b = -(b*m))
    (mc : m*c = -(c*m)) :
    m*(a*b*c) = -(a*b*c*m) := by
  rw [← mul_assoc, two_swaps a b m ma mb, mul_assoc, mc, mul_neg]
  simp only [mul_assoc]

end

-- Mass and momentum, after the cone has been calibrated.
theorem comoving (e p m a b h : ℝ)
    (z0 : e^2 - p^2 = m^2)
    (z1 : (e+a)^2 - (p+b)^2 = (m+h)^2)
    (z2 : (e+2*a)^2 - (p+2*b)^2 = (m+2*h)^2) :
    a^2 - b^2 = h^2 ∧ e*b = p*a := by
  have d : a^2 - b^2 = h^2 := by linarith
  have t : e*a - p*b = m*h := by linarith
  have square : (e*b-p*a)^2 = 0 := by
    calc
      _ = (e*a-p*b)^2 - (e^2-p^2)*(a^2-b^2) := by ring
      _ = 0 := by rw [t, z0, d]; ring
  exact ⟨d, sub_eq_zero.mp (sq_eq_zero_iff.mp square)⟩

-- A tracial detector cannot see an odd product of three axes past a fourth.
section
variable {R : Type*} [Ring R]

theorem odd_trace (a b c d : R) (val : R → ℝ)
    (cyc : ∀ x, val (d*x) = val (x*d))
    (neg : ∀ x, val (-x) = -val x)
    (da : d*a = -(a*d)) (db : d*b = -(b*d)) (dc : d*c = -(c*d))
    (dd : d*d = 1) :
    val (a*b*c) = 0 := by
  have f := cyc (d*(a*b*c))
  rw [← mul_assoc d d, dd, one_mul, flip a b c d da db dc, neg_mul,
    mul_assoc (a*b*c) d d, dd, mul_one, neg] at f
  linarith

theorem gap (a b : R) (ab : a*a=1)
    (s : b*a = -(a*b)) :
    (a+b)*(a+b) = 1+b*b := by
  rw [add_mul, mul_add, mul_add, ab,s]
  abel

end

-- Spectral stability of a centered two-branch clock.
theorem rest (a b : ℝ) (h : 0 < b)
    (all : ∀ x : ℝ, 0 ≤ x*a + x^2*b) : a = 0 := by
  have t := all (-a/(2*b))
  field_simp at t
  nlinarith [sq_nonneg a]

#print axioms odd_trace
#print axioms gap
#print axioms rest

theorem compare_clocks (c d u v : ℝ) (dc : c < d) (uv : v < u)
    (cu : 0 < 1-c*u) (cv : 0 < 1-c*v)
    (du : 0 < 1-d*u) (dv : 0 < 1-d*v) :
    (1/(1-c*u)) * (1/(1-d*v)) < (1/(1-d*u)) * (1/(1-c*v)) := by
  rw [div_mul_div_comm, div_mul_div_comm, div_lt_div_iff₀ (mul_pos cu dv) (mul_pos du cv)]
  nlinarith [mul_pos (sub_pos.mpr dc) (sub_pos.mpr uv)]

theorem disguise (g c d u : ℝ) (hd : 0 < 1-d*u) :
    (g*(1-d*u)/(1-c*u))/(1-d*u) = g/(1-c*u) := by
  rw [div_right_comm, mul_div_cancel_right₀ _ hd.ne']

-- A common change of basis cannot make independent swaps order-dependent.
section
variable {R : Type*} [Monoid R]
theorem conjugate_pairs (u v a b : R) (cancel : v*u=1) :
    (u*a*v)*(u*b*v) = u*(a*b)*v := by
  simp only [mul_assoc]
  rw [← mul_assoc v u, cancel, one_mul]

theorem exchange (u v a b : R) (cancel : v*u=1) (ab : a*b=b*a) :
    (u*a*v)*(u*b*v)=(u*b*v)*(u*a*v) := by
  rw [conjugate_pairs u v _ _ cancel, conjugate_pairs u v b a cancel, ab]
end
#print axioms compare_clocks
#print axioms disguise
#print axioms conjugate_pairs
#print axioms exchange

#print axioms triangle
#print axioms calibrate
#print axioms chord
#print axioms obstruction
#print axioms two_swaps
#print axioms fourth
#print axioms flip
#print axioms comoving

end
end BO103
