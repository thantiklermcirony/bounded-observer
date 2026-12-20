import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Energy-current coasting. Algebraic identities do not require matrices.
   The scalar-commutant hypothesis below is the input from irreducibility.
   Matrix exponential phase separation and experimental access are separate. -/
namespace Coast

section RingIdentities
variable {A : Type*} [Ring A]

def bracket (x y : A) : A := x*y-y*x
def anti (x y : A) : A := x*y+y*x
def central (x : A) : Prop := ∀ y : A, bracket x y = 0

/-- The current is half the anticommutator. -/
theorem current (K Y : A) :
    bracket K (anti K Y) = bracket (K*K) Y := by
  unfold bracket anti
  noncomm_ring

/-- Recover the commutator with the intercept from the three slopes.
    Here x,y,z already include their momentum factors. -/
theorem intercept (B x y z : A)
    (hx : bracket ((B+x+y+z)*(B+x+y+z)) x = 0)
    (hy : bracket ((B+x+y+z)*(B+x+y+z)) y = 0)
    (hz : bracket ((B+x+y+z)*(B+x+y+z)) z = 0) :
    bracket ((B+x+y+z)*(B+x+y+z)) B = 0 := by
  let K := B+x+y+z
  have h : bracket (K*K) K = 0 := by unfold bracket; noncomm_ring
  have add (s t : A) :
      bracket (K*K) (s+t) = bracket (K*K) s + bracket (K*K) t := by
    unfold bracket
    noncomm_ring
  change bracket (K*K) (B+x+y+z) = 0 at h
  rw [add,add,add,hx,hy,hz,add_zero,add_zero,add_zero] at h
  exact h

/-- The mixed term is central if the squares at two vertices and their
    sum are central. The sum is twice the operator at their midpoint. -/
theorem edge {a b : A} (ha : central (a*a)) (hb : central (b*b))
    (hab : central ((a+b)*(a+b))) : central (anti a b) := by
  intro x
  have eq : bracket (anti a b) x = bracket ((a+b)*(a+b)) x -
      bracket (a*a) x - bracket (b*b) x := by
    unfold bracket anti
    noncomm_ring
  rw [eq,hab x,ha x,hb x,sub_zero,sub_zero]

theorem swap {a b : A} (h : central (anti a b)) : central (anti b a) := by
  rwa [anti,add_comm,← anti]

theorem own {a b : A} (ha : central (a*a)) :
    bracket (anti a b) a = 0 := by
  have e : bracket (anti a b) a = -bracket (a*a) b := by
    unfold anti bracket
    noncomm_ring
  rw [e,ha b,neg_zero]

theorem across {a b x : A} (ha : central (anti a x)) (hb : central (anti b x)) :
    bracket (anti a b) x = 0 := by
  have e : bracket (anti a b) x =
      -bracket (anti b x) a - bracket (anti a x) b := by
    unfold anti bracket
    noncomm_ring
  rw [e,ha b,hb a,neg_zero,sub_zero]

/-- The missing diagonal commutes with each vertex of the cycle.
    This supplies the other diagonal as well, by relabelling. -/
theorem diagonal {a b c d : A}
    (schur : ∀ t : A, bracket t a = 0 → bracket t b = 0 →
      bracket t c = 0 → bracket t d = 0 → central t)
    (aa : central (a*a)) (cc : central (c*c))
    (ab : central (anti a b)) (bc : central (anti b c))
    (cd : central (anti c d)) (da : central (anti d a)) :
    central (anti a c) := by
  refine schur _ (own aa) (across ab (swap bc)) ?_ (across (swap da) cd)
  rw [show anti a c = anti c a by simp [anti,add_comm]]
  exact own cc

/-- Four vertices and the four successive edge midpoints suffice. -/
theorem eight_samples {a b c d : A}
    (schur : ∀ t : A, bracket t a = 0 → bracket t b = 0 →
      bracket t c = 0 → bracket t d = 0 → central t)
    (aa : central (a*a)) (bb : central (b*b))
    (cc : central (c*c)) (dd : central (d*d))
    (ab : central ((a+b)*(a+b))) (bc : central ((b+c)*(b+c)))
    (cd : central ((c+d)*(c+d))) (da : central ((d+a)*(d+a))) :
    central (anti a c) ∧ central (anti b d) := by
  have s := edge aa bb ab
  have t := edge bb cc bc
  have u := edge cc dd cd
  have v := edge dd aa da
  exact ⟨diagonal schur aa cc s t u v,
    diagonal (fun z h₁ h₂ h₃ h₄ => schur z h₄ h₁ h₂ h₃) bb dd t u v s⟩

/-- Four corners of a face determine its mixed term. -/
theorem face {b x y : A}
    (bb : central (b*b)) (bx : central ((b+x)*(b+x)))
    (byy : central ((b+y)*(b+y))) (bxy : central ((b+x+y)*(b+x+y))) :
    central (anti x y) := by
  intro t
  have e : bracket (anti x y) t =
      bracket ((b+x+y)*(b+x+y)) t - bracket ((b+x)*(b+x)) t -
      bracket ((b+y)*(b+y)) t + bracket (b*b) t := by
    unfold bracket anti
    noncomm_ring
  rw [e,bxy t,bx t,byy t,bb t]
  simp

/-- A slope square commutes with the intercept and the other slopes. -/
theorem slope_square {b x y z : A}
    (schur : ∀ t : A, bracket t b = 0 → bracket t x = 0 →
      bracket t y = 0 → bracket t z = 0 → central t)
    (bb : central (b*b)) (bx : central ((b+x)*(b+x)))
    (xy : central (anti x y)) (xz : central (anti x z)) :
    central (x*x) := by
  have e : bracket (x*x) b = bracket (b*b) x - bracket ((b+x)*(b+x)) x := by
    unfold bracket
    noncomm_ring
  have h (w : A) (c : central (anti x w)) : bracket (x*x) w = 0 := by
    have h0 : bracket (x*x) w = -bracket (anti x w) x := by
      unfold bracket anti
      noncomm_ring
    rw [h0,c x,neg_zero]
  apply schur _ _ _ (h y xy) (h z xz)
  · rw [e,bb x,bx x,sub_zero]
  · unfold bracket
    noncomm_ring

theorem central_plus {a b : A} (ca : central a) (cb : central b) :
    central (a+b) := by
  intro t
  have eq : bracket (a+b) t = bracket a t + bracket b t := by
    unfold bracket
    noncomm_ring
  rw [eq,ca t,cb t,add_zero]

theorem add_square {a b : A} (ca : central (a*a)) (cb : central (b*b))
    (cab : central (anti a b)) : central ((a+b)*(a+b)) := by
  rw [show (a+b)*(a+b) = a*a + b*b + anti a b by unfold anti; noncomm_ring]
  exact central_plus (central_plus ca cb) cab

theorem add_anti {a b c : A} (ac : central (anti a c)) (bc : central (anti b c)) :
    central (anti (a+b) c) := by
  rw [show anti (a+b) c = anti a c + anti b c by unfold anti; noncomm_ring]
  exact central_plus ac bc

end RingIdentities

section Calibration
variable {A : Type*} [Ring A] [Algebra ℝ A]

theorem scale {a : A} (s : ℝ) (ha : central a) : central (s • a) := by
  intro x
  have e : bracket (s • a) x = s • bracket a x := by
    simp only [bracket,smul_mul_assoc,mul_smul_comm,smul_sub]
  rw [e,ha x,smul_zero]

theorem scale_square {x : A} (s : ℝ) (h : central (x*x)) :
    central ((s • x)*(s • x)) := by
  rw [smul_mul_assoc,mul_smul_comm]
  exact scale s (scale s h)

theorem scale_anti {x y : A} (s : ℝ) (h : central (anti x y)) :
    central (anti x (s • y)) := by
  rw [show anti x (s • y) = s • anti x y by
      simp only [anti,smul_mul_assoc,mul_smul_comm,smul_add]]
  exact scale s h

/-- The seven points 0, eᵢ, eᵢ+eⱼ suffice in each irreducible block.
    The slopes may absorb any nonzero measurement spacing. -/
theorem seven_samples {b x y z : A}
    (schur : ∀ t : A, bracket t b = 0 → bracket t x = 0 →
      bracket t y = 0 → bracket t z = 0 → central t)
    (bb : central (b*b))
    (bx : central ((b+x)*(b+x))) (byy : central ((b+y)*(b+y)))
    (bz : central ((b+z)*(b+z)))
    (bxy : central ((b+x+y)*(b+x+y)))
    (bxz : central ((b+x+z)*(b+x+z)))
    (byz : central ((b+y+z)*(b+y+z))) (p q r : ℝ) :
    central ((b + p • x + q • y + r • z)*(b + p • x + q • y + r • z)) := by
  have xy := face bb bx byy bxy
  have xz := face bb bx bz bxz
  have yz := face bb byy bz byz
  have xx := slope_square schur bb bx xy xz
  have yy := slope_square (fun t h i j k => schur t h j i k) bb byy (swap xy) yz
  have zz := slope_square (fun t h i j k => schur t h j k i) bb bz (swap xz) (swap yz)
  have xq := scale_anti q (swap (scale_anti p (swap xy)))
  have xr := scale_anti r (swap (scale_anti p (swap xz)))
  have yr := scale_anti r (swap (scale_anti q (swap yz)))
  have s₁ := add_square bb (scale_square p xx) (scale_anti p (edge bb xx bx))
  have s₂ := add_square s₁ (scale_square q yy) (add_anti (scale_anti q (edge bb yy byy)) xq)
  exact add_square s₂ (scale_square r zz) (add_anti (add_anti (scale_anti r (edge bb zz bz)) xr) yr)

theorem shift (H Y : A) (z u : ℝ) :
    bracket ((H-z • (1:A))*(H-z • (1:A))) (Y-u • (1:A)) =
    bracket (H*H) Y - (2*z) • bracket H Y := by
  simp only [bracket, sub_mul, mul_sub, smul_mul_assoc, mul_smul_comm,
    one_mul, mul_one, smul_sub, two_mul, add_smul, smul_comm u z]
  abel

/-- A noncommuting channel fixes the scalar shift at that momentum. -/
theorem unique_shift (H Y : A) (z w u v : ℝ)
    (active : bracket H Y ≠ 0)
    (hz : bracket ((H-z • (1:A))*(H-z • (1:A))) (Y-u • (1:A)) = 0)
    (hw : bracket ((H-w • (1:A))*(H-w • (1:A))) (Y-v • (1:A)) = 0) :
    z = w := by
  rw [shift,sub_eq_zero] at hz hw
  have h : ((2*z)-(2*w)) • bracket H Y = 0 := by
    rw [sub_smul,←hz,←hw,sub_self]
  have hs := (smul_eq_zero.mp h).resolve_right active
  linarith

/-- A nonzero channel at one point pins the difference of two fitted
    affine calibrations everywhere. e0 and e1 are their differences at
    the active point and an arbitrary point, respectively. The third
    test is the midpoint equation with the denominators cleared. -/
theorem global_shift {X Y : A} {e₀ e₁ : ℝ}
    (active : X ≠ 0) (start : e₀ • X = 0) (finish : e₁ • Y = 0)
    (mid : (e₀ + e₁) • (X+Y) = 0) : e₁ = 0 := by
  have h₀ := (smul_eq_zero.mp start).resolve_right active
  rw [h₀, zero_add, smul_add, finish, add_zero] at mid
  exact (smul_eq_zero.mp mid).resolve_right active

end Calibration

section Samples

/-- Scalar projections of any quadratic residual in units of the
    sampling spacing δ. To apply, put x=p₁/δ, y=p₂/δ, z=p₃/δ. -/
structure Quad where
  o : ℝ
  i : ℝ
  j : ℝ
  k : ℝ
  ii : ℝ
  jj : ℝ
  kk : ℝ
  ij : ℝ
  ik : ℝ
  jk : ℝ

def eval (q : Quad) (x y z : ℝ) :=
  q.o + q.i*x + q.j*y + q.k*z + q.ii*(x*x) + q.jj*(y*y) + q.kk*(z*z)
    + q.ij*(x*y) + q.ik*(x*z) + q.jk*(y*z)

def samples (q : Quad) (η : ℝ) : Prop :=
  |eval q 0 0 0| ≤ η ∧
  |eval q 1 0 0| ≤ η ∧ |eval q (-1) 0 0| ≤ η ∧
  |eval q 0 1 0| ≤ η ∧ |eval q 0 (-1) 0| ≤ η ∧
  |eval q 0 0 1| ≤ η ∧ |eval q 0 0 (-1)| ≤ η ∧
  |eval q 1 1 0| ≤ η ∧ |eval q 1 0 1| ≤ η ∧ |eval q 0 1 1| ≤ η

theorem axis {o a b η : ℝ} (h : |o| ≤ η)
    (pos : |o+a+b| ≤ η) (neg : |o-a+b| ≤ η) :
    |a| ≤ η ∧ |b| ≤ 2*η := by
  rw [abs_le] at h pos neg
  rw [abs_le,abs_le]
  constructor <;> constructor <;> linarith

theorem mixed {u v w x c η : ℝ} (ident : c = u - v - w + x)
    (hu : |u| ≤ η) (hv : |v| ≤ η) (hw : |w| ≤ η) (hx : |x| ≤ η) :
    |c| ≤ 4*η := by
  rw [abs_le] at hu hv hw hx ⊢
  constructor <;> linarith

/-- Exact recovery at η=0, with finite error bounds for all coefficients. -/
theorem coefficients {q : Quad} {η : ℝ} (h : samples q η) :
    |q.o| ≤ η ∧ |q.i| ≤ η ∧ |q.j| ≤ η ∧ |q.k| ≤ η ∧
    |q.ii| ≤ 2*η ∧ |q.jj| ≤ 2*η ∧ |q.kk| ≤ 2*η ∧
    |q.ij| ≤ 4*η ∧ |q.ik| ≤ 4*η ∧ |q.jk| ≤ 4*η := by
  obtain ⟨o,i,ni,j,nj,k,nk,ij,ik,jk⟩ := h
  simp [eval, ← sub_eq_add_neg] at o i ni j nj k nk
  obtain ⟨a,d⟩ := axis o i ni
  obtain ⟨b,e⟩ := axis o j nj
  obtain ⟨c,f⟩ := axis o k nk
  refine ⟨o,a,b,c,d,e,f,mixed ?_ ij i j o,mixed ?_ ik i k o,mixed ?_ jk j k o⟩
  all_goals simp [eval]; ring

theorem with_weight {x η : ℝ} (b : |x| ≤ η) (t : ℝ) :
    -(η*|t|) ≤ x*t ∧ x*t ≤ η*|t| := by
  apply abs_le.mp
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right b (abs_nonneg t)

theorem error {q : Quad} {η : ℝ} (h : samples q η) (x y z : ℝ) :
    |eval q x y z| ≤ η*(1+(|x|+|y|+|z|)+2*(|x|+|y|+|z|)^2) := by
  obtain ⟨o,i,j,k,ii,jj,kk,ij,ik,jk⟩ := coefficients h
  have ha := with_weight i x
  have hb := with_weight j y
  have hc := with_weight k z
  have hd := with_weight ii (x*x)
  have he := with_weight jj (y*y)
  have hf := with_weight kk (z*z)
  have hg := with_weight ij (x*y)
  have hh := with_weight ik (x*z)
  have hi := with_weight jk (y*z)
  simp only [abs_mul] at hd he hf hg hh hi
  rw [abs_le] at o ⊢
  unfold eval
  constructor <;> linarith only [o,ha,hb,hc,hd,he,hf,hg,hh,hi]

theorem ten_samples {q : Quad} (h : samples q 0) (x y z : ℝ) :
    eval q x y z = 0 := by
  have he := error h x y z
  rw [zero_mul,abs_nonpos_iff] at he
  exact he

end Samples

section EchoError
open Real

/-- Each frequency separation d is the absolute energy difference.
    j is the modulus of one current entry. -/
theorem chord {t d j : ℝ} (ht : 0 < t) (hd : 0 ≤ d) (hj : 0 ≤ j)
    (small : t*d ≤ π) :
    t^2*(2*d*j)^2 ≤ π^2*(2*sin (t*d/2)*j)^2 := by
  have h := Real.mul_le_sin (show 0 ≤ t*d/2 by positivity) (by linarith)
  have g : t*d ≤ π*sin (t*d/2) := by
    have v : 2/π*(t*d/2) = (t*d)/π := by ring
    rw [v,div_le_iff₀ pi_pos] at h
    rwa [mul_comm π]
  have step : t*(2*d*j) ≤ π*(2*sin (t*d/2)*j) := by
    linarith [mul_le_mul_of_nonneg_right g hj]
  rw [← mul_pow, ← mul_pow]
  exact pow_le_pow_left₀ (by positivity) step _

/-- Sum over internal matrix entries and the three current components. -/
theorem echo_bound {ι : Type*} (s : Finset ι) (d j : ι → ℝ) {t : ℝ}
    (ht : 0 < t) (hd : ∀ i ∈ s, 0 ≤ d i) (hj : ∀ i ∈ s, 0 ≤ j i)
    (small : ∀ i ∈ s, t*d i ≤ π) :
    t^2*(∑ i ∈ s, (2*d i*j i)^2) ≤ π^2*(∑ i ∈ s, (2*sin (t*d i/2)*j i)^2) := by
  rw [Finset.mul_sum, Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => chord ht (hd i hi) (hj i hi) (small i hi)

/-- Given the conditioning and norm estimates, the scalar residual
    is bounded by π ε L/(tρ), with L bounding √(1+|p|²). -/
theorem conditioned {t ρ r b ε L : ℝ}
    (ht : 0 < t) (hρ : 0 < ρ) (hL : 0 ≤ L)
    (gap : ρ*r ≤ L*b) (echo : t*b ≤ π*ε) :
    r ≤ π*ε*L/(t*ρ) := by
  apply (le_div_iff₀ (mul_pos ht hρ)).mpr
  linarith [mul_le_mul_of_nonneg_left gap ht.le, mul_le_mul_of_nonneg_left echo hL]

end EchoError

#print axioms current
#print axioms intercept
#print axioms edge
#print axioms swap
#print axioms own
#print axioms across
#print axioms diagonal
#print axioms eight_samples
#print axioms face
#print axioms slope_square
#print axioms central_plus
#print axioms add_square
#print axioms add_anti
#print axioms scale
#print axioms scale_square
#print axioms scale_anti
#print axioms seven_samples
#print axioms shift
#print axioms unique_shift
#print axioms global_shift
#print axioms axis
#print axioms mixed
#print axioms coefficients
#print axioms with_weight
#print axioms error
#print axioms ten_samples
#print axioms chord
#print axioms echo_bound
#print axioms conditioned
end Coast
