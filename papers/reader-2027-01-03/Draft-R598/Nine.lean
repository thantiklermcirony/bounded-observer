import Mathlib

namespace Nine
noncomputable section

def rate (A β : ℝ) : ℝ :=
  let ρ := 1 + 25*A/64
  let p := 5/64 + 5*A/4
  let C := 9/8 + 4/27*(ρ-1)
  3/4*(2*(9/4+C)*C - 16 - (5+45/64+(ρ-p)/2)/3) + 2/3*β

theorem optical (A β : ℝ) :
    rate A β - rate 0 β = 255/512*A + 625/124416*A^2 := by
  unfold rate
  ring

theorem halfPeriod (z : ℂ) (h : IsPrimitiveRoot z 500) : z^250 = -1 := by
  have hn : z^250 ≠ 1 :=
    fun e => (by decide : ¬500 ∣ (250:ℕ)) (h.dvd_of_pow_eq_one _ e)
  have hh : z^250*z^250 = 1 := by rw [← pow_add]; exact h.pow_eq_one
  have eq : (z^250-1)*(z^250+1)=0 := by linear_combination hh
  exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp eq).resolve_left (sub_ne_zero.mpr hn))

theorem returns (z : ℂ) (h : IsPrimitiveRoot z 500) :
    1+z^50+z^100+z^150+z^200 ≠ 0 := by
  have a : (1-z^50)*(1+z^50+z^100+z^150+z^200) = 1-z^250 := by ring
  intro b
  rw [b,halfPeriod z h] at a
  norm_num at a

theorem positive (z : ℂ) (h : IsPrimitiveRoot z 500) :
    z^300+z^500+z^700+z^900+z^1100=0 := by
  have hn : z^200 ≠ 1 :=
    fun e => (by decide : ¬500 ∣ (200:ℕ)) (h.dvd_of_pow_eq_one _ e)
  have f : (1-z^200)*(z^300+z^500+z^700+z^900+z^1100)=z^300*(1-z^1000) := by ring
  have g : z^1000=1 := by
    rw [show z^1000=z^500*z^500 by rw [← pow_add],h.pow_eq_one,one_mul]
  rw [g,sub_self,mul_zero] at f
  exact (mul_eq_zero.mp f).resolve_left (sub_ne_zero.mpr hn.symm)

theorem negative (z : ℂ) (h : IsPrimitiveRoot z 500) :
    1+z^150+z^1250+z^1400=0 := by
  have d : z^1250=z^500*z^500*z^250 := by ring
  have f : 1+z^150+z^1250+z^1400=(1+z^150)*(1+z^1250) := by ring
  rw [f,d,h.pow_eq_one,halfPeriod z h]
  ring

theorem localCancel (z A B : ℂ) (h : IsPrimitiveRoot z 500) :
    A*(z^300+z^500+z^700+z^900+z^1100)+B*(1+z^150+z^1250+z^1400)=0 := by
  rw [positive z h,negative z h]
  ring

theorem net (x : ℝ) : 5*x+4*(-x)=x := by ring

theorem sharpWindow (z : ℂ) (h : IsPrimitiveRoot z 500) :
    1-z^150-z^1100+z^1250 ≠ 0 := by
  have a : z^50 ≠ -1 := by
    intro hv
    have he : z^100=1 := by
      rw [show z^100=z^50*z^50 by ring,hv]
      norm_num
    exact (by decide : ¬500 ∣ (100:ℕ)) (h.dvd_of_pow_eq_one _ he)
  have b : 1+z^50 ≠ 0 := by
    intro hv
    exact a (eq_neg_of_add_eq_zero_left (by rw [add_comm]; exact hv))
  have d : z^1250=z^500*z^500*z^250 := by ring
  have e : z^1100=z^500*z^500*z^100 := by ring
  rw [d,e,h.pow_eq_one,halfPeriod z h]
  have n : z ≠ 0 := by
    intro hv
    have eq := h.pow_eq_one
    rw [hv, zero_pow (by decide : (500:ℕ)≠0)] at eq
    exact zero_ne_one eq
  have w : -z^100*(1+z^50) ≠ 0 := mul_ne_zero (neg_ne_zero.mpr (pow_ne_zero _ n)) b
  convert w using 1
  ring

theorem narrow (r : ℝ) (hu : r ≤ 33754/100000) (π₀ : ℝ)
    (hp : 3141/1000 ≤ π₀) :
    1*(2*π₀/1000)+2*r < 109*(2*π₀/1000) := by linarith

theorem tidalGap (u v e₀ e₁ d₀ d₁ ε : ℝ) (hu : |e₀| ≤ ε) (hv : |e₁| ≤ ε)
    (hw : |d₀| ≤ ε) (hx : |d₁| ≤ ε) (hg : 4*128*ε < v-u) :
    u + 128*(e₁-e₀) < v + 128*(d₁-d₀) := by
  rw [abs_le] at hu hv hw hx
  linarith

theorem precision : (4*128*80:ℝ)<42353 ∧ (4*128*160:ℝ)<86864 := by norm_num

theorem radius (v d p : ℝ) (hv : v ≤ 1634/1000) (hd : 223/100 ≤ d) (hp : 3141/1000 ≤ p) :
    2*(v-1)/d < 57/100 ∧ 57/100 < 92*(2*p/1000) := by
  constructor
  · apply (div_lt_iff₀ (by linarith : 0 < d)).mpr
    linarith
  · linarith

end
end Nine

#print axioms Nine.optical
#print axioms Nine.halfPeriod
#print axioms Nine.returns
#print axioms Nine.positive
#print axioms Nine.negative
#print axioms Nine.localCancel
#print axioms Nine.net
#print axioms Nine.sharpWindow
#print axioms Nine.narrow
#print axioms Nine.tidalGap
#print axioms Nine.precision
#print axioms Nine.radius
