import ThreeWaits
noncomputable section
open ThreeWaits
namespace CountMotion

def escape (x : ℝ) := x^4-4*x^2

/-- Terms pairing a cubic with a first power need only the frequency
support of the first power. The other mixed term uses second powers. -/
theorem fourth (x y : ℝ) : escape (y-x) =
    (y^4-4*y^2) + (x^4-4*x^2) -4*x*y^3 -4*y*x^3 + 6*x^2*y^2 + 8*x*y := by
  unfold escape
  ring

theorem evenSteps {z : ℤ} : 0 ≤ escape (2*(z:ℝ)) ∧
    (escape (2*(z:ℝ)) = 0 → z = -1 ∨ z = 0 ∨ z = 1) := by
  rcases (show z ≤ -2 ∨ z = -1 ∨ z = 0 ∨ z = 1 ∨ 2 ≤ z by omega) with h|h|h|h|h
  · have v : (z:ℝ) ≤ -2 := by exact_mod_cast h
    have e : 4 < (2*(z:ℝ))^2 := by nlinarith
    have pos : 0 < escape (2*(z:ℝ)) := by
      unfold escape
      nlinarith [mul_pos (show 0 < (2*(z:ℝ))^2 by linarith) (sub_pos.mpr e)]
    exact ⟨pos.le, fun bad => (pos.ne' bad).elim⟩
  · subst z; norm_num [escape]
  · subst z; norm_num [escape]
  · subst z; norm_num [escape]
  · have v : (2:ℝ) ≤ z := by exact_mod_cast h
    have e : 4 < (2*(z:ℝ))^2 := by nlinarith
    have pos : 0 < escape (2*(z:ℝ)) := by
      unfold escape
      nlinarith [mul_pos (show 0 < (2*(z:ℝ))^2 by linarith) (sub_pos.mpr e)]
    exact ⟨pos.le, fun bad => (pos.ne' bad).elim⟩

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

/-- Tracial probabilities P for basis transitions. c is the signed
spectral expansion of their fourth-minus-four-second statistic.
The zero second coefficient comes from two-site locality. -/
theorem noLeak (w x c : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i)
    (support : ∀ i, w i = 0 → c i = 0)
    {b : ℝ} (hb : 0 < b)
    (zero : test b (meter w x 1) (meter w x 4) (meter w x 9) = 0)
    (locality : ∑ i, c i * x i = 0)
    (f : ℝ → ℝ) (hf : f 0 = 0)
    (P : κ → ℝ) (z : κ → ℤ) (nn : ∀ k, 0 ≤ P k)
    (expand : ∑ k, P k * escape (2*(z k:ℝ)) = ∑ i, c i * f (x i)) :
    ∀ k, P k ≠ 0 → z k = -1 ∨ z k = 0 ∨ z k = 1 := by
  rw [transport w x c hw hx support hb zero f hf, locality,mul_zero] at expand
  have a := (Finset.sum_eq_zero_iff_of_nonneg
      (fun k _ => mul_nonneg (nn k) (evenSteps (z := z k)).1)).mp expand
  intro k ne
  exact (evenSteps (z := z k)).2 ((mul_eq_zero.mp (a k (Finset.mem_univ k))).resolve_left ne)

def unmix (m s : ℝ) := (s+2*m)/8
theorem probabilities {m s r u d : ℝ} (first : m = 2*r*(u-d))
    (second : s = 4*r*(u+d)) : unmix m s = r*u ∧ unmix (-m) s = r*d := by
  unfold unmix
  rw [first,second]
  constructor <;> ring

theorem countRate {n q j z t : ℝ} (size : z+t+j=n) (charge : z-t=q) :
    z*t = ((n-j)^2-q^2)/4 := by
  rw [← size,← charge]
  ring

/-- Once the jumping support is known, the two measured increments
suffice for the expected value of *every* count statistic. -/
theorem predict (p z : κ → ℝ) (unit : ∑ k, p k = 1)
    (jumps : ∀ k, p k ≠ 0 → z k = -2 ∨ z k = 0 ∨ z k = 2)
    {r u d : ℝ} (first : ∑ k, p k*z k = 2*r*(u-d))
    (second : ∑ k, p k*(z k)^2 = 4*r*(u+d)) (j : ℝ) (f : ℝ → ℝ) :
    ∑ k, p k*f (j+z k) =
      f j + r*(u*(f (j+2)-f j) + d*(f (j-2)-f j)) := by
  let a := (f (j+2)-f (j-2))/4
  let b := (f (j+2)+f (j-2)-2*f j)/8
  have h (k : κ) :
      p k*f (j+z k) = p k*f j + p k*z k*a + p k*(z k)^2*b := by
    by_cases e : p k = 0
    · simp [e]
    unfold a b
    rcases jumps k e with t | t | t
    · rw [t,← sub_eq_add_neg]; ring
    · rw [t,add_zero]; ring
    · rw [t]; ring
  simp_rw [h]
  rw [Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.sum_mul,
    ← Finset.sum_mul,← Finset.sum_mul,unit,first,second]
  unfold a b
  ring

end CountMotion

#print axioms CountMotion.fourth
#print axioms CountMotion.evenSteps
#print axioms CountMotion.noLeak
#print axioms CountMotion.probabilities
#print axioms CountMotion.countRate
#print axioms CountMotion.predict
