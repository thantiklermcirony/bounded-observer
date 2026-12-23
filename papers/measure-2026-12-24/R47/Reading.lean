import Mathlib

/- R47. Charges are dimensionless squared matter loads. The geometry
   reading y is left free in the identification theorem. -/
namespace R47

theorem shiftPhase (a c : ℕ) :
    ((a+1)*a/2 + (c+1)*c/2 : ℕ) =
      a*(a-1)/2 + c*(c-1)/2 + (a+c) := by
  have tri (i : ℕ) : (i+1)*i/2 = i*(i-1)/2 + i := by
    cases i with
    | zero => decide
    | succ k =>
      rw [show (k+1+1)*(k+1) = (k+1)*((k+1)-1) + 2*(k+1) by
        rw [Nat.add_sub_cancel]
        ring]
      omega
  rw [tri a,tri c]
  omega

theorem phaseDifference (a c : ℝ) :
    (a+1)*a/2 - c*(c-1)/2 - (a*(a-1)/2 - (c+1)*c/2) = a+c := by ring

theorem jointSign (x a c : ℕ) :
    ((2+x+a+c)%2 + (a+c)%2)%2 = x%2 := by omega

theorem parityAlias (e : ℕ) : (e*e)%2 = e%2 := by
  rw [Nat.mul_mod]
  rcases Nat.mod_two_eq_zero_or_one e with h | h <;> rw [h]

theorem saturated {ι : Type*} (s : Finset ι) (w c : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (hc : ∀ i ∈ s, c i ≤ 1)
    (eq : (∑ i ∈ s, w i * c i) = ∑ i ∈ s, w i) :
    ∀ i ∈ s, c i = 1 := by
  intro i hi
  by_contra h
  have ht : c i < 1 := lt_of_le_of_ne (hc i hi) h
  have hm : (∑ j ∈ s, w j * c j) < ∑ j ∈ s, w j := by
    apply Finset.sum_lt_sum
    · intro j hj
      exact mul_le_of_le_one_right (hw j hj).le (hc j hj)
    · exact ⟨i,hi,mul_lt_of_lt_one_right (hw i hi) ht⟩
  exact (ne_of_lt hm) eq

theorem noAlias (r : ℝ) (h : ∀ t : ℝ, Real.cos (t*r) = 1) : r = 0 := by
  by_contra hr
  have he := h (Real.pi/r)
  rw [div_mul_cancel₀ _ hr, Real.cos_pi] at he
  norm_num at he

def fits (n : ℕ) (y u v : ℕ → ℝ) (a b : ℝ) :=
  ∀ i j : ℕ, i < n → j < n →
    y (i+j) = a + u i + v j ∧ y (i+j+1) = b + u i + v j

theorem splitIndex (n k : ℕ) (hk : k+2 ≤ 2*n) :
    ∃ i j : ℕ, i < n ∧ j < n ∧ i+j=k := by
  exact ⟨min k (n-1),k-min k (n-1),by omega,by omega,by omega⟩

theorem slope (n : ℕ) (y u v : ℕ → ℝ) (a b : ℝ)
    (h : fits n y u v a b) (k : ℕ) (hk : k+2 ≤ 2*n) :
    y (k+1) - y k = b-a := by
  obtain ⟨i,j,hi,hj,rfl⟩ := splitIndex n k hk
  obtain ⟨h0,h1⟩ := h i j hi hj
  linarith

theorem affine (n : ℕ) (y u v : ℕ → ℝ) (a b : ℝ)
    (h : fits n y u v a b) (k : ℕ) (hk : k < 2*n) :
    y k = y 0 + k*(b-a) := by
  induction k with
  | zero => simp
  | succ i ih =>
    have hs := slope n y u v a b h i (by omega)
    rw [Nat.cast_succ]
    linarith [ih (by omega)]

theorem identification (n : ℕ) (y u v : ℕ → ℝ) (a b : ℝ)
    (h : ∀ i j : ℕ, i < n → j < n → ∀ t : ℝ,
     Real.cos (t*(y (i+j)-a-u i-v j)) = 1 ∧
     Real.cos (t*(y (i+j+1)-b-u i-v j)) = 1) :
    ∀ k < 2*n, y k = y 0 + k*(b-a) := by
  apply affine n y u v a b
  intro i j hi hj
  have f := noAlias _ (fun t => (h i j hi hj t).1)
  have g := noAlias _ (fun t => (h i j hi hj t).2)
  constructor <;> linarith

theorem readSquare (n : ℕ) (p u v : ℕ → ℝ) (a b : ℝ)
    (h : fits n (fun k => (p k)^2) u v a b)
    (hp : ∀ k, 0 ≤ p k) (k : ℕ) (hk : k < 2*n) :
    p k = Real.sqrt ((p 0)^2 + k*(b-a)) := by
  rw [← affine n _ u v a b h k hk]
  exact (Real.sqrt_sq (hp k)).symm

theorem slopeStability (r s d : ℝ) (h : r^2+s^2 ≤ d) : (s-r)^2 ≤ 2*d := by
  nlinarith [sq_nonneg (r+s)]

theorem additiveGrowth (f : ℕ → ℝ) (h : ∀ k, f (k+1)^2 = f k ^ 2 + f 1 ^ 2)
    (h0 : f 0 = 0) (k : ℕ) : f k ^ 2 = k * f 1 ^ 2 := by
  induction k with
  | zero => simp [h0]
  | succ k ih =>
    rw [h,ih,Nat.cast_succ]
    ring

theorem fourthOrder (x y : ℝ) :
    (x+y)^2/24 - (x^2/24+y^2/24+x*y/4) = -x*y/6 := by ring

theorem noExactProduct (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (x+y)^2/24 < x^2/24+y^2/24+x*y/4 := by
  linarith [fourthOrder x y, mul_pos hx hy]

theorem clockLeak (b c a0 a1 p0 p1 : ℝ)
    (h0 : a0+p0 = 2) (h1 : a1+p1 = 1)
    (ha : a0-a1 ≤ 3*b) (hp : p0-p1 ≤ 2*c) :
    1 ≤ 3*b+2*c := by linarith

theorem coherentCeiling (q r c : ℝ) (h : c^2 ≤ q*r) :
    (2*c)^2 ≤ (q+r)^2-(q-r)^2 := by nlinarith

theorem lossEnclosure (q d t : ℝ) (hq : 0 < q) (ht : 0 ≤ t)
    (hb : t ≤ q) (h : t^2 = q^2-d^2) :
    d^2/(2*q) ≤ q-t ∧ q-t ≤ d^2/q := by
  constructor
  · rw [div_le_iff₀ (by positivity : 0 < 2*q)]
    nlinarith [sq_nonneg (q-t)]
  · rw [le_div_iff₀ hq]
    nlinarith [mul_nonneg ht (sub_nonneg.mpr hb)]


/-- Common phase scan with arbitrary strictly positive finite weights. -/
noncomputable def rTerm (y u v : ℕ → ℝ) (c : ℝ) (x : ℕ) (t : ℝ) (p : ℕ × ℕ) :=
    Real.cos (t * (y (p.1+p.2+x) - c - u p.1 - v p.2))

def Fringe (n : ℕ) (w : ℕ × ℕ → ℝ) (y u v : ℕ → ℝ) (c : ℝ) (x : ℕ) :=
  ∀ t : ℝ, (∑ p ∈ (Finset.range n ×ˢ Finset.range n),
      w p * rTerm y u v c x t p) = ∑ p ∈ (Finset.range n ×ˢ Finset.range n), w p

theorem calibrated (n : ℕ) (w : ℕ × ℕ → ℝ) (hw : ∀ p, 0 < w p)
    (y u v : ℕ → ℝ) (a b : ℝ)
    (h0 : Fringe n w y u v a 0) (h1 : Fringe n w y u v b 1) :
    ∀ k < 2*n, y k = y 0 + k*(b-a) := by
  apply identification n y u v a b
  intro i j hi hj t
  have hm : (i,j) ∈ (Finset.range n ×ˢ Finset.range n) := by simp [hi,hj]
  constructor
  · exact saturated _ w (rTerm y u v a 0 t) (fun p _ => hw p)
      (fun _ _ => Real.cos_le_one _) (h0 t) (i,j) hm
  · exact saturated _ w (rTerm y u v b 1 t) (fun p _ => hw p)
      (fun _ _ => Real.cos_le_one _) (h1 t) (i,j) hm

theorem scannedExpansion (n : ℕ) (w : ℕ × ℕ → ℝ) (hw : ∀ p, 0 < w p)
    (f u v : ℕ → ℝ) (a b : ℝ) (hf : ∀ k, 0 ≤ f k)
    (h0 : Fringe n w (fun k => f k ^ 2) u v a 0)
    (h1 : Fringe n w (fun k => f k ^ 2) u v b 1)
    (k : ℕ) (hk : k < 2*n) :
    f k = Real.sqrt (f 0 ^ 2 + k*(b-a)) := by
  rw [← calibrated n w hw _ u v a b h0 h1 k hk]
  exact (Real.sqrt_sq (hf k)).symm

theorem productCriterion (f : ℕ → ℝ) (hf : ∀ k, 0 ≤ f k)
    (h : ∀ i j : ℕ, f (i+j)^2 = f i ^ 2 + f j ^ 2) (k : ℕ) :
    f k = Real.sqrt k * f 1 := by
  have hz : f 0 = 0 := by
    have hh := h 0 0
    simp only [Nat.zero_add] at hh
    nlinarith
  have ht := additiveGrowth f (fun i => h i 1) hz k
  calc f k = Real.sqrt (f k ^ 2) := (Real.sqrt_sq (hf k)).symm
       _ = Real.sqrt k * f 1 := by rw [ht, Real.sqrt_mul (by positivity), Real.sqrt_sq (hf 1)]
#print axioms shiftPhase
#print axioms phaseDifference
#print axioms jointSign
#print axioms parityAlias
#print axioms saturated
#print axioms noAlias
#print axioms splitIndex
#print axioms slope
#print axioms affine
#print axioms identification
#print axioms readSquare
#print axioms slopeStability
#print axioms additiveGrowth
#print axioms fourthOrder
#print axioms noExactProduct
#print axioms clockLeak
#print axioms coherentCeiling
#print axioms lossEnclosure
#print axioms calibrated
#print axioms scannedExpansion
#print axioms productCriterion
end R47
