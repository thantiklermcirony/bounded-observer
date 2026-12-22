import Mathlib
noncomputable section
open Real
namespace FlipRatio

theorem odds {p q w : ℝ} (hp : p ≠ 0) (hw : w ≠ 0) :
    q*w / (p*w) = q/p := by field_simp

def invRate (p g v x w : ℝ) := (w+4*g^2+(v-x)^2)/(2*p*g^2)

theorem curvature {p g : ℝ} (hp : 0 < p) (hg : g ≠ 0) (v k w : ℝ) :
    invRate p g v k w + invRate p g v (-k) w - 2*invRate p g v 0 w =
    k^2 / (p*g^2) := by
  unfold invRate
  field_simp
  ring

def gap (l m r : ℝ) := (l-r)/(2*(r+l-2*m))

theorem vertex {p g k : ℝ} (hp : 0 < p) (hg : g ≠ 0) (hk : k ≠ 0) (v w : ℝ) :
    gap (invRate p g v (-k) w) (invRate p g v 0 w) (invRate p g v k w) = v/k := by
  unfold gap
  rw [curvature hp hg v k w]
  unfold invRate
  field_simp
  ring

theorem fourth {p g : ℝ} (hp : 0 < p) (hg : g ≠ 0) (v k w : ℝ) :
    invRate p g v (2*k) w =
      3*invRate p g v k w - 3*invRate p g v 0 w + invRate p g v (-k) w := by
  unfold invRate
  field_simp
  ring

/-- A common positive rate of exponential readout changes the constant
    term of the inverse response. The cosine mean is an input here. -/
theorem exposure {p g u h v x : ℝ} (hp : 0 < p) (hg : g ≠ 0)
    (hh : 0 < h) (block : 4*u = 4*g^2+(v-x)^2) :
    (p*g^2/u*((1-h^2/(h^2+4*u))/2))*invRate p g v x (h^2) = 1 := by
  have hu : 0 < u := by nlinarith [sq_pos_of_ne_zero hg,sq_nonneg (v-x)]
  have pos : 0 < h^2+4*u := by positivity
  unfold invRate
  rw [add_assoc (h^2) (4*g^2),← block]
  field_simp
  ring

/-- Race one, two and three independent readout timers. -/
theorem timers {p g : ℝ} (hp : 0 < p) (hg : g ≠ 0) (v x h : ℝ) :
    invRate p g v x (h^2) - 2*invRate p g v x ((2*h)^2) +
    invRate p g v x ((3*h)^2) = h^2 / (p*g^2) := by
  unfold invRate
  field_simp
  ring

theorem units {p g k : ℝ} (hp : 0 < p) (hg : g ≠ 0) (hk : k ≠ 0) (v h : ℝ) :
    (invRate p g v 0 (h^2) - 2*invRate p g v 0 ((2*h)^2) +
    invRate p g v 0 ((3*h)^2)) /
    (invRate p g v k (h^2) + invRate p g v (-k) (h^2) - 2*invRate p g v 0 (h^2))
    = (h/k)^2 := by
  rw [timers hp hg,curvature hp hg]
  field_simp

/-- One-rate ambiguity with a symmetric two-state jump model. -/
theorem single {p g h : ℝ} (hp : 0 < p) (hg : g ≠ 0) (hh : 0 < h) (v x : ℝ) :
    let j := 2*h*g^2/(h^2+(v-x)^2)
    (h+2*j)/(p*j) = invRate p g v x (h^2) := by
  dsimp only [invRate]
  have pos : 0 < h^2+(v-x)^2 := by positivity
  field_simp
  ring

/-- A fixed jump rate gives zero second difference. -/
theorem linear (p j h : ℝ) :
    (h+2*j)/(p*j) - 2*((2*h+2*j)/(p*j)) + (3*h+2*j)/(p*j)=0 := by ring

variable {ι : Type*}

def fit (O L M R : ι → ℝ) (o : ι) :=
  ∃ s : ℝ, ∀ i, i ≠ o → gap (L i) (M i) (R i) = -s * log (O i)

/-- The inputs are ideal mean ratios and three inverse transfer rates.
    The dynamics producing that quadratic and the timing mixture are separate. -/
theorem test {p E g w O L M R : ι → ℝ} {o : ι} {k : ℝ}
    (hp : ∀ i, 0 < p i) (hk : k ≠ 0)
    (samples : ∀ i, i ≠ o → g i ≠ 0 ∧ O i = p i / p o ∧
      L i = invRate (p o) (g i) (E i-E o) (-k) (w i) ∧
      M i = invRate (p o) (g i) (E i-E o) 0 (w i) ∧
      R i = invRate (p o) (g i) (E i-E o) k (w i)) :
    fit O L M R o ↔ ∃ c d : ℝ, ∀ i, E i=d-c*log (p i) := by
  have read : ∀ i, i ≠ o → gap (L i) (M i) (R i) = (E i-E o)/k ∧
      log (O i) = log (p i)-log (p o) := by
    intro i ne
    obtain ⟨hg,b,l,m,r⟩ := samples i ne
    rw [l,m,r,b,vertex (hp o) hg hk,log_div (hp i).ne' (hp o).ne']
    simp
  constructor
  · rintro ⟨s,h⟩
    refine ⟨s*k,E o+s*k*log (p o),?_⟩
    intro i
    by_cases eq : i=o
    · rw [eq]; ring
    have u := h i eq
    rw [(read i eq).1,(read i eq).2] at u
    linarith [(div_eq_iff hk).mp u]
  · rintro ⟨c,d,h⟩
    refine ⟨c/k,?_⟩
    intro i ne
    rw [(read i ne).1,(read i ne).2,h i,h o]
    field_simp
    ring

end FlipRatio

#print axioms FlipRatio.odds
#print axioms FlipRatio.curvature
#print axioms FlipRatio.vertex
#print axioms FlipRatio.fourth
#print axioms FlipRatio.exposure
#print axioms FlipRatio.timers
#print axioms FlipRatio.units
#print axioms FlipRatio.single
#print axioms FlipRatio.linear
#print axioms FlipRatio.test
