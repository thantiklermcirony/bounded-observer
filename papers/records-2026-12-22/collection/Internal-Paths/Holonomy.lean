import Central

noncomputable section
open Matrix InsideKernel.Reconstruction ObserverClosure InternalReader ThermalPath

namespace LoopTest

def three (a b d : ℂ) := b - 3*a^2 + 2*d*star a
def two (a b d : ℂ) := b - 2*a^2 + star d

/-- a is the normalized first trace, b the normalized trace after two
windings. d is the determinant of the other (weak) block. -/
def score (a b d : ℂ) : ℝ := ‖two a b d‖^2 - ‖three a b d‖^2

theorem three_relation (x y z : ℂ)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1) :
    three ((x+y+z)/3) ((x^2+y^2+z^2)/3) (x*y*z) = 0 := by
  simp only [three,star_div₀,star_add,star_ofNat]
  linear_combination (2*y*z/3)*hx + (2*x*z/3)*hy + (2*x*y/3)*hz

theorem two_relation (x y : ℂ) :
    two ((x+y)/2) ((x^2+y^2)/2) (star (x*y)) = 0 := by
  rw [two,star_star]
  ring

def res (a d x : ℂ) := 2*a - x - star (x*d)

/-- Unit phases satisfying the two-colour trace relation have zero
residual for each individual eigenphase. -/
theorem sum_value (x y z a d : ℂ) (h : 3*a = x+y+z)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1)
    (hd : d * star d = 1)
    (e : two a ((x^2+y^2+z^2)/3) d = 0) :
    res a d x * star (res a d x) + res a d y * star (res a d y) +
    res a d z * star (res a d z) = 0 := by
  have u (v : ℂ) (hv : v * star v = 1) :
      res a d v * star (res a d v) =
      4*a*star a - 2*a*star v - 2*v*star a + 2 -
        d*(2*a*v-v^2) - star d*(2*star a*star v-star v^2) := by
    simp only [res,star_mul,star_sub,star_ofNat,star_star]
    linear_combination (1+d*star d)*hv + hd
  rw [u x hx,u y hy,u z hz]
  have s := congrArg star h
  simp only [star_mul,star_add,star_ofNat] at s
  unfold two at e
  have t := congrArg star e
  simp only [star_add,star_sub,star_mul,star_pow,star_div₀,star_ofNat,star_star,star_zero] at t
  linear_combination (2*star a + 2*d*a)*h + (2*a + 2*star d*star a)*s +
    (3*d)*e + (3*star d)*t - 6*hd

theorem each_zero (x y z : ℂ) (h : x * star x + y * star y + z * star z = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  have r := congrArg Complex.re h
  simp [Complex.mul_re] at r
  have f (a b c : ℂ) (k :
      a.re * a.re + a.im * a.im + (b.re * b.re + b.im * b.im) +
      (c.re * c.re + c.im * c.im) = 0) : a = 0 := by
    apply Complex.ext <;> simp <;> nlinarith [sq_nonneg a.re,sq_nonneg a.im,sq_nonneg b.re,sq_nonneg b.im,sq_nonneg c.re,sq_nonneg c.im]
  exact ⟨f x y z (by linarith),f y z x (by linarith),f z x y (by linarith)⟩

theorem same_three (x y z : ℂ)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1)
    (e : two ((x+y+z)/3) ((x^2+y^2+z^2)/3) (x*y*z) = 0) :
    x = y ∧ x = z := by
  let a := (x+y+z)/3
  let d := x*y*z
  have h : 3*a = x+y+z := by unfold a; ring
  have hd : d * star d = 1 := by
    simp only [d,star_mul]
    calc
      _ = (x*star x)*(y*star y)*(z*star z) := by ring
      _ = _ := by rw [hx,hy,hz,one_mul,one_mul]
  obtain ⟨b,c,f⟩ := each_zero _ _ _ (sum_value x y z a d h hx hy hz hd e)
  have root (u : ℂ) (hu : u * star u = 1) (j : res a d u = 0) :
      2*a*u-u^2 = star d := by
    rw [res,star_mul] at j
    linear_combination u*j + star d*hu
  have p := root x hx b
  have q := root y hy c
  have r := root z hz f
  have split (u v : ℂ) (w : 2*a*u-u^2 = star d) (v' : 2*a*v-v^2 = star d) :
      u = v ∨ 2*a = u+v := by
    have l : (u-v)*(2*a-(u+v)) = 0 := by linear_combination w - v'
    simpa only [mul_eq_zero,sub_eq_zero] using l
  rcases split x y p q with u|u <;> rcases split x z p r with v|v <;>
    rcases split y z q r with w|w <;> constructor <;> grind +ring

theorem same_two (x y : ℂ) (hx : x * star x = 1) (hy : y * star y = 1)
    (e : three ((x+y)/2) ((x^2+y^2)/2) (star (x*y)) = 0) :
    x = y := by
  let a := (x+y)/2
  let p := x*y
  have s : p * star a = a := by
    simp only [p,a,star_div₀,star_add,star_ofNat]
    linear_combination y/2*hx + x/2*hy
  have t : p * star p = 1 := by
    simp only [p,star_mul]
    linear_combination y*star y*hx + hy
  have l : a^2+p = 2*star p*star a := by
    unfold three at e
    unfold a p
    linear_combination -e
  have r := congrArg star l
  simp only [star_add,star_pow,star_mul,star_star,star_ofNat] at r
  have m : (a^2+p)*p^2 = 2*a := by
    linear_combination p^2*l + 2*p*star a*t + 2*s
  have n : a^2+p = 2*p^3*a := by
    linear_combination p^2*r - (a+p*star a)*s - p*t
  have k : (a^2-p)^2 * p^2 = 0 := by
    linear_combination (a^2+p)*m + 2*a*n
  have pn : p ≠ 0 := by intro h; rw [h,zero_mul] at t; exact zero_ne_one t
  have u : a^2-p = 0 :=
    (sq_eq_zero_iff.mp ((mul_eq_zero.mp k).resolve_right (pow_ne_zero 2 pn)))
  apply sub_eq_zero.mp
  apply sq_eq_zero_iff.mp
  unfold a p at u
  linear_combination 4*u

theorem fifth (x : ℂ) (hx : x * star x = 1) :
    (x^2 = star x ^ 3 ↔ x^5 = 1) := by
  have h := congrArg (fun w : ℂ => w^3) hx
  simp only [mul_pow,one_pow] at h
  constructor
  · intro p
    rw [show x^5 = x^3*x^2 by ring,p,h]
  · intro p
    calc
      _ = x^2 * (x^3 * star x ^ 3) := by rw [h,mul_one]
      _ = x^5 * star x ^ 3 := by ring
      _ = _ := by rw [p,one_mul]

theorem three_sign (x y z : ℂ)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1) :
    let v := score ((x+y+z)/3) ((x^2+y^2+z^2)/3) (x*y*z)
    0 ≤ v ∧ (v = 0 ↔ x = y ∧ x = z ∧ x^5 = 1) := by
  dsimp only
  rw [score,three_relation x y z hx hy hz,norm_zero,zero_pow (by decide : 2 ≠ 0),sub_zero]
  refine ⟨sq_nonneg _,?_⟩
  rw [sq_eq_zero_iff,norm_eq_zero]
  constructor
  · intro e
    obtain ⟨r,s⟩ := same_three x y z hx hy hz e
    subst y
    subst z
    refine ⟨rfl,rfl,(fifth x hx).mp ?_⟩
    simp only [two,star_mul] at e
    linear_combination -e
  · rintro ⟨rfl,rfl,k⟩
    simp only [two,star_mul]
    linear_combination -(fifth x hx).mpr k

theorem two_sign (x y : ℂ) (hx : x * star x = 1) (hy : y * star y = 1) :
    let v := score ((x+y)/2) ((x^2+y^2)/2) (star (x*y))
    v ≤ 0 ∧ (v = 0 ↔ x = y ∧ x^5 = 1) := by
  dsimp only
  rw [score,two_relation,norm_zero,zero_pow (by decide : 2 ≠ 0),zero_sub]
  refine ⟨neg_nonpos.mpr (sq_nonneg _),?_⟩
  rw [neg_eq_zero,sq_eq_zero_iff,norm_eq_zero]
  constructor
  · intro e
    obtain rfl := same_two x y hx hy e
    refine ⟨rfl,(fifth x hx).mp ?_⟩
    simp only [three,star_mul,star_add,star_div₀,star_ofNat] at e
    linear_combination -e/2
  · rintro ⟨rfl,k⟩
    simp only [three,star_mul,star_add,star_div₀,star_ofNat]
    linear_combination -2*(fifth x hx).mpr k

def meter {M : Type*} (G : M → M → ℝ) (u v r t : M) : ℝ :=
  -5*G v v + G r r - 4*G t t + 2*G u v + 2*G u r - 4*G v r - 4*G u t + 12*G v t

theorem gram {M : Type*} (f : M → ℂ) (u v r t : M) :
    meter (pairReading f) u v r t =
      ‖f u - 2*f v + f r‖^2 - ‖f u - 3*f v + 2*f t‖^2 := by
  simp [meter,pairReading,Complex.sq_norm,Complex.normSq_apply,Complex.mul_re,Complex.mul_im]
  ring

variable {X : Type*} [Fintype X] [DecidableEq X]
    {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {W : M → ℂ}

def needed (u v r t x y : M) : Prop :=
  ((x=u ∨ x=v) ∧ (y=v ∨ y=r ∨ y=t)) ∨ (x=r ∧ y=r) ∨ (x=t ∧ y=t)

/-- Use b, a^2, the reverse determinant and d times the conjugate of a.
All eight terms use the same loop and the same reader response. -/
theorem physical_score {Q : QuantumWeb M n} (hQ : ∀ g, (Q.act g).trace = W g)
    (D : Reader X) (u v r t : M) (a b d : ℂ)
    (hu : unitReturn W u = b) (hv : unitReturn W v = a^2)
    (hr : unitReturn W r = star d) (ht : unitReturn W t = d*star a)
    (R : M → M → ℝ)
    (h : reports D Q R (needed u v r t)) :
    0 < gain D ∧ meter R u v r t = gain D * score a b d := by
  have key (x y : M) (p : needed u v r t x y) :
      R x y = gain D * pairReading (unitReturn W) x y := by
    obtain ⟨Z,_,_,port,eq⟩ := h x y p
    rw [eq,live_block]
    exact signal_value Q hQ _ _ _
  refine ⟨gain_positive D,?_⟩
  have eq : meter (pairReading (unitReturn W)) u v r t = score a b d := by
    rw [gram,hu,hv,hr,ht,score,two,three,mul_assoc (2 : ℂ) d]
  rw [← eq,meter,meter,key v v (by unfold needed; tauto),key r r (by unfold needed; tauto),
    key t t (by unfold needed; tauto),key u v (by unfold needed; tauto),
    key u r (by unfold needed; tauto),key v r (by unfold needed; tauto),
    key u t (by unfold needed; tauto),key v t (by unfold needed; tauto)]
  ring

end LoopTest

#print axioms LoopTest.three_relation
#print axioms LoopTest.two_relation
#print axioms LoopTest.sum_value
#print axioms LoopTest.each_zero
#print axioms LoopTest.same_three
#print axioms LoopTest.same_two
#print axioms LoopTest.fifth
#print axioms LoopTest.three_sign
#print axioms LoopTest.two_sign
#print axioms LoopTest.gram
#print axioms LoopTest.physical_score
