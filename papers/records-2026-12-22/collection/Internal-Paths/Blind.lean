import Select

noncomputable section
open LoopTest ObserverClosure

namespace Blind

def test (a b : ℂ) : ℝ :=
  1 - ‖2*a^2-b‖^2 - (‖3*a^2-b‖^2 - 4*‖a‖^2)

theorem sq (z : ℂ) : z * star z = (↑(‖z‖^2) : ℂ) := by
  rw [Complex.sq_norm,Complex.star_def,Complex.mul_conj]

theorem scatter (x y z a d : ℂ) (h : 3*a = x+y+z)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1)
    (e : two a ((x^2+y^2+z^2)/3) d = 0) :
    res a d x * star (res a d x) + res a d y * star (res a d y) +
    res a d z * star (res a d z) = 3*(1-d*star d) := by
  have u (v : ℂ) (hv : v * star v = 1) :
      res a d v * star (res a d v) =
      4*a*star a - 2*a*star v - 2*v*star a + 1 + d*star d -
        d*(2*a*v-v^2) - star d*(2*star a*star v-star v^2) := by
    simp only [res,star_mul,star_sub,star_ofNat,star_star]
    linear_combination (1+d*star d)*hv
  rw [u x hx,u y hy,u z hz]
  have s := congrArg star h
  simp only [star_mul,star_add,star_ofNat] at s
  unfold two at e
  have t := congrArg star e
  simp only [star_add,star_sub,star_mul,star_pow,star_div₀,star_ofNat,star_star,star_zero] at t
  linear_combination (2*star a + 2*d*a)*h + (2*a + 2*star d*star a)*s +
    (3*d)*e + (3*star d)*t


theorem bound (x y z : ℂ) (hx : x * star x = 1) (hy : y * star y = 1)
    (hz : z * star z = 1) :
    let a := (x+y+z)/3
    let b := (x^2+y^2+z^2)/3
    0 ≤ 1 - ‖2*a^2-b‖^2 ∧ (1 - ‖2*a^2-b‖^2 = 0 ↔ x = y ∧ x = z) := by
  intro a b
  let d := star (2*a^2-b)
  have h : 3*a = x+y+z := by unfold a; ring
  have e : two a ((x^2+y^2+z^2)/3) d = 0 := by
    rw [two,show star d = 2*a^2-b from star_star _]
    unfold b
    ring
  have sc := scatter x y z a d h hx hy hz e
  have dd : d * star d = (↑(‖2*a^2-b‖^2) : ℂ) := by
    unfold d
    rw [star_star,mul_comm,sq]
  have val := sc
  rw [dd,sq,sq,sq] at val
  have upper : 0 ≤ 1 - ‖2*a^2-b‖^2 := by
    have k := congrArg Complex.re val
    simp [-Complex.ofReal_pow] at k
    nlinarith [sq_nonneg ‖res a d x‖,sq_nonneg ‖res a d y‖,sq_nonneg ‖res a d z‖]
  refine ⟨upper,?_⟩
  constructor
  · intro r0
    have s : ‖2*a^2-b‖^2 = 1 := (sub_eq_zero.mp r0).symm
    rw [dd,s,Complex.ofReal_one,sub_self,mul_zero] at sc
    obtain ⟨b,c,f⟩ := each_zero _ _ _ sc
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
  · rintro ⟨rfl,rfl⟩
    have w : 2*a^2-b = x^2 := by unfold a b; ring
    rw [w]
    have q := sq x
    rw [hx] at q
    have u : ‖x‖^2 = 1 := by exact_mod_cast q.symm
    rw [norm_pow,u,one_pow,sub_self]

theorem three (x y z : ℂ) (hx : x * star x = 1) (hy : y * star y = 1)
    (hz : z * star z = 1) :
    let a := (x+y+z)/3
    let b := (x^2+y^2+z^2)/3
    0 ≤ test a b ∧ (test a b = 0 ↔ x = y ∧ x = z) := by
  intro a b
  have k : 3*a^2-b = 2*(x*y*z)*star a := by
    have h := three_relation x y z hx hy hz
    unfold LoopTest.three at h
    unfold a b
    linear_combination -h
  have g : ‖x*y*z‖ = 1 := by
    have s : x*y*z*star (x*y*z) = 1 := by
      simp only [star_mul]
      calc
        _ = (x*star x)*(y*star y)*(z*star z) := by ring
        _ = _ := by rw [hx,hy,hz,one_mul,one_mul]
    rw [sq] at s
    have p : ‖x*y*z‖^2 = 1 := by exact_mod_cast s
    nlinarith [norm_nonneg (x*y*z)]
  have t : test a b = 1 - ‖2*a^2-b‖^2 := by
    rw [test,k,norm_mul,norm_mul,g,norm_star,Complex.norm_ofNat]
    ring
  rw [t]
  exact bound x y z hx hy hz

theorem two (x y : ℂ) (hx : x * star x = 1) (hy : y * star y = 1) :
    let a := (x+y)/2
    let b := (x^2+y^2)/2
    test a b ≤ 0 ∧ (test a b = 0 ↔ x = y) := by
  intro a b
  have p : x*y*star (x*y) = 1 := by
    simp only [star_mul]
    linear_combination y*star y*hx + hy
  have s : x*y*star a = a := by
    simp only [a,star_div₀,star_add,star_ofNat]
    linear_combination y/2*hx + x/2*hy
  have t : 2*a^2-b = x*y := by unfold a b; ring
  have k : 3*a^2-b = x*y*(↑(‖a‖^2) + 1) := by
    rw [← sq]
    linear_combination t - a*s
  rw [sq] at p
  have w : ‖x*y‖^2 = 1 := by exact_mod_cast p
  have e : test a b = -(1-‖a‖^2)^2 := by
    rw [test,t,w,k,norm_mul,mul_pow,w,← Complex.ofReal_one,← Complex.ofReal_add,
      Complex.norm_real,Real.norm_eq_abs,sq_abs]
    ring
  rw [e]
  refine ⟨neg_nonpos.mpr (sq_nonneg _),?_⟩
  rw [neg_eq_zero,sq_eq_zero_iff]
  constructor
  · intro q
    have f : a * star a = 1 := by
      rw [sq,(sub_eq_zero.mp q).symm,Complex.ofReal_one]
    have z : (x-y)^2 = 0 := by
      have g : a^2 = x*y := by linear_combination x*y*f - a*s
      unfold a at g
      linear_combination 4*g
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp z)
  · rintro rfl
    have h : a = x := by unfold a; ring
    rw [h]
    rw [sq] at hx
    apply sub_eq_zero.mpr
    exact_mod_cast hx.symm

theorem invariant (a b z : ℂ) (h : ‖z‖ = 1) : test (z*a) (z^2*b) = test a b := by
  have t (r : ℂ) : r*(z*a)^2-z^2*b = z^2*(r*a^2-b) := by ring
  rw [test,t,t,norm_mul,norm_mul,norm_mul,norm_pow,h,one_pow,one_mul,one_mul,one_mul,test]

/-- The repeated-arm cross term is invariant under a common unknown
phase because both routes use the same operation exactly twice. -/
theorem four (a b : ℂ) :
    test a b = 1 + 4*‖a‖^2 - 13*‖a‖^4 - 2*‖b‖^2 + 10*pairReading id (a^2) b := by
  rw [test,show ‖a‖^4 = (‖a‖^2)^2 by ring]
  simp only [Complex.sq_norm]
  simp [pairReading,Complex.normSq_apply,Complex.mul_re,Complex.mul_im,pow_two]
  ring

/-- Common sign for the two alternatives forces both spectra to be scalar.
No determinant channel or relative phase of an isolated loop is an input. -/
theorem scalar_only (x y z p q : ℂ)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1)
    (hp : p * star p = 1) (hq : q * star q = 1)
    (e : test ((x+y+z)/3) ((x^2+y^2+z^2)/3) = test ((p+q)/2) ((p^2+q^2)/2)) :
    x = y ∧ x = z ∧ p = q := by
  obtain ⟨a,b⟩ := three x y z hx hy hz
  obtain ⟨c,d⟩ := two p q hp hq
  obtain ⟨r,s⟩ := b.mp (by linarith)
  exact ⟨r,s,d.mp (by linarith)⟩

/-- Averaged channel coefficient for distinct matrix units of a
uniformly permuted diagonal unitary, with given squared normalized trace. -/
def coefficient (N : ℕ) (r : ℝ) := ((N:ℝ)*r-1)/((N:ℝ)-1)

/-- Exact arithmetic for the explicit two-candidate example. The
permutation and entangled-pair implementation are given in the paper. -/
theorem five_pairs :
    coefficient 6 ((-1/3 : ℝ)^2) = coefficient 6 ((1/3 : ℝ)^2) ∧
    coefficient 6 ((1/3 : ℝ)^2) = -1/15 ∧
    (2*(1/3 : ℝ)^2-1)^2 = 49/81 ∧
    (1/20 : ℝ) < 1/2 * (49/81)^4 ∧ (1/2 : ℝ) * (49/81)^5 < 1/20 := by
  norm_num [coefficient]

end Blind

#print axioms Blind.sq
#print axioms Blind.scatter
#print axioms Blind.bound
#print axioms Blind.three
#print axioms Blind.two
#print axioms Blind.invariant
#print axioms Blind.four
#print axioms Blind.scalar_only
#print axioms Blind.five_pairs
