import Speed
namespace Witness

theorem tangent {b d t : ℝ} (hb : 0 ≤ b) (hd : 0 ≤ d) (ht : 0 < t) :
    2*Real.sqrt (b*d) ≤ t*b+d/t := by
  have eq := Real.sq_sqrt (mul_nonneg hb hd)
  have hh : 2*Real.sqrt (b*d)*t ≤ t*b*t+d := by
    by_cases eb : b = 0
    · simpa [eb] using hd
    apply le_of_mul_le_mul_left _ (lt_of_le_of_ne hb (Ne.symm eb))
    nlinarith only [eq,sq_nonneg (t*b-Real.sqrt (b*d))]
  rw [←sub_le_iff_le_add] at hh
  rw [add_comm,←sub_le_iff_le_add,le_div_iff₀ ht,sub_mul]
  linarith only [hh]

theorem binary {b d : ℝ} (hb : 0 ≤ b) (hd : 0 ≤ d) (hb' : b ≤ 1) (hd' : d ≤ 1)
    (e : 1-b ≤ 1/1000) (u : d ≤ (16/17)^16+1/1000) :
    Real.sqrt (b*d) + Real.sqrt ((1-b)*(1-d)) ≤ 642/1000 := by
  have g := tangent hb hd (show (0:ℝ)<617/1000 by norm_num)
  have f := tangent (sub_nonneg.mpr hb') (sub_nonneg.mpr hd') (show (0:ℝ)<25 by norm_num)
  linarith only [e,u,g,f]

theorem twoProbes {x y a b g q : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (one : x^2+a^2 = 1) (two : y^2+b^2 = 1) (p : q ≤ x^2) (r : q ≤ y^2)
    (shape : g ≤ 642/1000) (overlap : (64/65)^8 ≤ x*y*g+a*b) :
    q < 326/1000 := by
  have h : (64/65:ℝ)^8 ≤ x*y*(642/1000)+a*b :=
    overlap.trans (add_le_add_left (mul_le_mul_of_nonneg_left shape (mul_nonneg hx hy)) _)
  have u : (8833/10000:ℝ) < (64/65)^8 := by norm_num
  nlinarith only [u.trans_le h,one,two,p,r,sq_nonneg (x-y),sq_nonneg (a-b)]

theorem counted {u v : ℝ}
    (low : (64/65)^16 * u * (1-1/1000) ≤ v*((16/17)^16+1/1000))
    (high : v ≤ 1-(64/65)^16+(64/65)^16*u) :
    u < 173/1000 := by
  linarith only [low,high]

theorem countedEvent {r₀ r₁ k z₀ z₁ : ℝ} (hr : 0 ≤ r₁) (hr' : r₀ ≤ 1) (hk : 0 ≤ k)
    (first : z₀ ≤ r₀*k+(1-r₀)) (second : r₁*k ≤ z₁) :
    r₁*(z₀+r₀-1) ≤ z₁ := by
  have h : z₀+r₀-1 ≤ k := by nlinarith
  exact (mul_le_mul_of_nonneg_left h hr).trans second

theorem separation {q : ℝ} (hq : 0 < q) :
    (16/17)^16*q < (64/65)^16*q :=
  mul_lt_mul_of_pos_right (by norm_num) hq

end Witness
#print axioms Witness.tangent
#print axioms Witness.binary
#print axioms Witness.twoProbes
#print axioms Witness.counted
#print axioms Witness.countedEvent
#print axioms Witness.separation
