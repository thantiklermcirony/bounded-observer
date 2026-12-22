import Contact

noncomputable section
open Real
namespace Price

variable {M : Type*} [NormedAddCommGroup M] [InnerProductSpace ℂ M]

/-- In the two equally likely flip eigenstates, the tagged amplitude
gets either sign. Their average has the ideal count law. -/
theorem random (x y z : M) :
    (Contact.hit x y + Contact.hit x (-y))/2 = (‖x‖^2+‖y‖^2)/2 ∧
    (Contact.miss x y z + Contact.miss x (-y) z)/2 = (‖x‖^2+‖y‖^2)/2 + ‖z‖^2/2 := by
  have a := Contact.all x y z
  have b := Contact.all x (-y) z
  rw [norm_neg] at b
  have t : Contact.hit x y + Contact.hit x (-y) = ‖x‖^2+‖y‖^2 := by
    unfold Contact.hit
    rw [← sub_eq_add_neg]
    linarith [parallelogram_law_with_norm ℂ x y]
  constructor <;> linarith

theorem contrast (p a : ℝ) :
    (1+a)/2*p + (1-a)/2*(1-p) = (1-a)/2+a*p := by ring

variable {ι : Type*} [Fintype ι]

def rel (p q : ι → ℝ) := ∑ i, p i * (log (p i) - log (q i))

theorem relativeNonneg (p q : ι → ℝ) (pos : ∀ i, 0 ≤ p i) (ref : ∀ i, 0 < q i)
    (hp : ∑ i, p i = 1) (hq : ∑ i, q i = 1) : 0 ≤ rel p q := by
  have t : ∑ i, (p i - q i) ≤ rel p q := by
    apply Finset.sum_le_sum
    intro i _
    rcases (pos i).eq_or_lt with h|h
    · rw [← h,zero_mul]
      linarith [ref i]
    have a := log_le_sub_one_of_pos (div_pos (ref i) h)
    rw [Real.log_div (ref i).ne' h.ne'] at a
    have u := mul_le_mul_of_nonneg_left a h.le
    rw [mul_sub (p i) (q i / p i),mul_div_cancel₀ _ h.ne'] at u
    linarith
  rwa [Finset.sum_sub_distrib,hp,hq,sub_self] at t

/-- A normalized tilted reference with zero expected score certifies
a global minimum, even when some rival probabilities vanish. -/
theorem optimal (q r score : ι → ℝ) {s Z : ℝ}
    (ref : ∀ i, 0 < q i) (hs : 0 ≤ s) (hz : 0 < Z)
    (tilt : ∀ i, r i = q i * exp (s * score i) / Z)
    (norm : ∑ i, r i = 1) (root : ∑ i, r i * score i = 0) :
    rel r q = -log Z ∧ ∀ p : ι → ℝ, (∀ i, 0 ≤ p i) → ∑ i, p i = 1 →
      0 ≤ ∑ i, p i * score i → rel r q ≤ rel p q := by
  have positive (i : ι) : 0 < r i := by
    rw [tilt]
    exact div_pos (mul_pos (ref i) (exp_pos _)) hz
  have dec (p : ι → ℝ) (hp : ∑ i, p i = 1) :
      rel p q = rel p r + s*(∑ i, p i * score i) - log Z := by
    have lm (i : ι) : log (r i) = log (q i) + s*score i - log Z := by
      rw [tilt,Real.log_div (mul_pos (ref i) (exp_pos _)).ne' hz.ne',
          Real.log_mul (ref i).ne' (exp_pos _).ne', Real.log_exp]
    calc
      _ = ∑ i, (p i*(log (p i)-log (r i)) + s*(p i*score i) - p i*log Z) := by
        apply Finset.sum_congr rfl
        intro i _
        rw [lm]
        ring
      _ = _ := by
        rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
            ← Finset.sum_mul,hp,one_mul]
        rfl
  have eq : rel r q = -log Z := by
    rw [dec r norm,root]
    simp [rel]
  refine ⟨eq,?_⟩
  intro p pos hp ok
  rw [eq,dec p hp]
  linarith [relativeNonneg p r pos positive hp norm,mul_nonneg hs ok]

end Price

#print axioms Price.random
#print axioms Price.contrast
#print axioms Price.relativeNonneg
#print axioms Price.optimal
