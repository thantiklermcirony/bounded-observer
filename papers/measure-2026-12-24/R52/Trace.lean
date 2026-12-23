import Mathlib

/-!
R52. What the scale response can identify in a finite two-level reduction.
Variables a, b below represent the real and imaginary parts of the coherence.
The dynamic reduction, differentiability, calibration and interpretation are
separate mathematical and physical assumptions.
-/
namespace ScaleTrace
noncomputable section

theorem work {x r e : ℝ → ℝ} {t X R : ℝ}
    (hx : HasDerivAt x X t) (hr : HasDerivAt r R t)
    (he : HasDerivAt e (X * r t) t) :
    HasDerivAt (fun s => e s - x s * r s) (-(x t) * R) t := by
  convert he.sub (hx.mul hr) using 1
  ring

theorem spin_balance (ω m k x b dp da dr dq : ℝ)
    (hp : dp = -2*ω*k*x*b)
    (ha : da = -ω*((1-k^2)*x-m)*b)
    (hr : dr = (k^2-1)*dp+2*k*da)
    (hq : dq = m*dp) :
    dq + x*dr = 0 := by
  rw [hq,hr,hp,ha]
  ring

/-- Polynomial constraint on observables with all denominators cleared. -/
theorem curve (ω m k x p a b r q dq : ℝ)
    (hs : a^2+b^2=p*(1-p))
    (hr : r=1+(k^2-1)*p+2*k*a) (hq : q=m*p)
    (hd : dq= -2*ω*m*k*x*b) :
    dq^2 = x^2*(4*ω^2*m*k^2*q -
      (ω^2*m^2*(1-r)^2 - 2*ω^2*m*(1-k^2)*q*(1-r) +
       ω^2*(1+k^2)^2*q^2)) := by
  rw [hr,hq,hd]
  linear_combination 4*ω^2*m^2*k^2*x^2*hs

theorem tangent (ω m k x p a b dp da db : ℝ)
    (hp : dp = -2*ω*k*x*b)
    (ha : da = -ω*((1-k^2)*x-m)*b)
    (hd : 2*a*da+2*b*db=(1-2*p)*dp)
    (hb : b ≠ 0) :
    db = ω*(((1-k^2)*x-m)*a+k*x*(2*p-1)) := by
  apply mul_left_cancel₀ (show 2*b ≠ 0 by positivity)
  rw [hp,ha] at hd
  linear_combination hd

theorem fit_three (u v w U V W a b c : ℝ)
    (hab : a ≠ b) (hbc : b ≠ c) (hac : a ≠ c)
    (A : u*a^2-2*v*a+w=U*a^2-2*V*a+W)
    (B : u*b^2-2*v*b+w=U*b^2-2*V*b+W)
    (C : u*c^2-2*v*c+w=U*c^2-2*V*c+W) :
    u=U ∧ v=V ∧ w=W := by
  have eq (x y : ℝ) (h : x ≠ y)
      (X : u*x^2-2*v*x+w=U*x^2-2*V*x+W)
      (Y : u*y^2-2*v*y+w=U*y^2-2*V*y+W) :
      (u-U)*(x+y)=2*(v-V) := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr h)
    linear_combination X - Y
  have I := eq a b hab A B
  have J := eq b c hbc B C
  have hu : u=U := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr hac)
    linear_combination I - J
  subst U
  have hv : v=V := by linarith
  subst V
  exact ⟨rfl,rfl,by linarith⟩

theorem response_constraint (ω m k : ℝ) :
    (ω^2*m^2)*(ω^2*(1+k^2)^2) =
      (ω^2*m*(1-k^2) + (4*ω^2*m*k^2)/2)^2 := by ring

theorem recovered (ω m k B U V : ℝ)
    (ho : 0 < ω) (hm : 0 < m)
    (hB : B=4*ω^2*m*k^2) (hU : U=ω^2*m^2) (hV : V=ω^2*m*(1-k^2)) :
    let D := V+B/4
    0 < D ∧ m=U/D ∧ k^2=B/(4*D) ∧ ω^2=D^2/U := by
  dsimp
  have eq : V+B/4=ω^2*m := by rw [hB,hV]; ring
  rw [eq,hU,hB]
  exact ⟨by positivity, by field_simp, by field_simp, by field_simp⟩

theorem count_inverse (x p m r e : ℝ) (hm : 0 < m)
    (h : e=m*p+x*r) : p=(e-x*r)/m := by
  rw [h,add_sub_cancel_right]
  field_simp

/-- The same test allowing a general positive semidefinite slope. -/
theorem general_curve (ω m k d x p a b r q dq : ℝ)
    (hs : a^2+b^2=p*(1-p))
    (hr : r=1+(d-1)*p+2*k*a) (hq : q=m*p)
    (hd : dq= -2*ω*m*k*x*b) :
    dq^2 = x^2*(4*ω^2*m*k^2*q -
      (ω^2*m^2*(1-r)^2 - 2*ω^2*m*(1-d)*q*(1-r) +
       ω^2*((1-d)^2+4*k^2)*q^2)) := by
  rw [hr,hq,hd]
  linear_combination 4*ω^2*m^2*k^2*x^2*hs

theorem slope_rank (ω m k d : ℝ) :
    (ω^2*m^2)*(ω^2*((1-d)^2+4*k^2)) -
      (ω^2*m*(1-d) + (4*ω^2*m*k^2)/2)^2 =
    (4*ω^2*m*k^2)*(ω^2*m)*(d-k^2) := by ring

theorem general_recovery (ω m k d B U V W : ℝ)
    (ho : 0 < ω) (hm : 0 < m) (hk : 0 < k)
    (hB : B=4*ω^2*m*k^2) (hU : U=ω^2*m^2) (hV : V=ω^2*m*(1-d))
    (hW : W=ω^2*((1-d)^2+4*k^2)) :
    let D := (U*W - V^2)/B
    0 < D ∧ m=U/D ∧ k^2=B/(4*D) ∧ ω^2=D^2/U ∧ d=1-V/D := by
  dsimp
  have eq : (U*W - V^2)/B=ω^2*m := by
    rw [hU,hV,hW,hB]
    field_simp
    ring
  rw [eq,hU,hV,hB]
  exact ⟨by positivity, by field_simp, by field_simp, by field_simp, by field_simp; ring⟩

#print axioms work
#print axioms spin_balance
#print axioms curve
#print axioms tangent
#print axioms fit_three
#print axioms response_constraint
#print axioms recovered
#print axioms count_inverse
#print axioms general_curve
#print axioms slope_rank
#print axioms general_recovery
end
end ScaleTrace
