import Mathlib

/-!
# Virtual motion with fixed exterior mass
All variations below are linearized in one face displacement. No temporal
equations or physical existence theorem are presupposed. L and R refer to
the cells on the two sides, with R possibly vacuum. E is a shell increment of
the spherical mass. b is the conserved particle content.
-/
noncomputable section
namespace Balance

theorem thermodynamic {n V b ρ μ p dV dn dΓ dE : ℝ}
    (density : V * dn + n * dV = b * dΓ)
    (energy : dE = V * μ * dn + ρ * dV)
    (pressure : p = n * μ - ρ) :
    dE = b * μ * dΓ - p * dV := by
  rw [pressure]
  linear_combination energy + μ * density

theorem isolated {A l r p q t : ℝ} (hl : 0 < l) (hr : 0 ≤ r) :
    (l * t - A * p) + (r * t + A * q) = 0 ↔
      t = A * (p-q) / (l+r) := by
  have hp : 0 < l+r := by positivity
  rw [eq_div_iff hp.ne']
  constructor <;> intro h <;> linear_combination h

theorem work {A l r p q t : ℝ} (hl : 0 < l) (hr : 0 ≤ r)
    (isolated : (l * t - A * p) + (r * t + A * q) = 0) :
    l * t - A * p = -A * ((r*p + l*q) / (l+r)) := by
  have hp : 0 < l+r := by positivity
  field_simp
  linear_combination l * isolated

/-- If δΓ permits a derivative of the test displacement, the same integrated
cancellation admits a correction k to the boundary work. Here w = A p,
dw denotes its derivative, s = bμθ, and j = A' p. -/
theorem derivative_freedom {s k dk w dw j ξ dξ : ℝ}
    (condition : s = dk - dw + j) :
    s * ξ + k * dξ - (j * ξ + w * dξ) = (dk - dw) * ξ + (k - w) * dξ := by
  rw [condition]
  ring

/-- Local inversion of the two oriented area-radius rates. -/
theorem radar {U Γ plus minus R mass G : ℝ} (h : G ≠ 0)
    (a : plus = U + Γ) (b : minus = U - Γ)
    (constraint : 2*G*mass = R*(1 + U^2 - Γ^2)) :
    (plus + minus)/2 = U ∧ (plus - minus)/2 = Γ ∧
      R*(1 + plus*minus)/(2*G) = mass := by
  rw [a,b]
  refine ⟨by ring, by ring, ?_⟩
  rw [div_eq_iff (by positivity : 2 * G ≠ 0)]
  linear_combination -constraint

/-- For a positive middle shell and nonnegative neighbouring cells,
the response at face i strictly increases along the virtual displacement
of face i+1. d is the change in the intervening density per displacement.
The hypotheses give the face matches and their differentiated forms. -/
theorem order_effect {A C n b a V l r P Q t u d z : ℝ}
    (hA : 0 < A) (hC : 0 < C) (hn : 0 < n) (hb : 0 < b)
    (hV : 0 < V) (hl : 0 ≤ l) (hP : 0 ≤ P) (hQ : 0 ≤ Q)
    (ha : a = b * (1 + 2*n) / 2)
    (left : (l+a)*t = A*(P-n^2)) (hr : 0 ≤ r)
    (right : (a+r)*u = C*(n^2-Q))
    (dens : V*d = b*u/2 - n*C)
    (turn : (l+a)*z = -(2*A*n+b*t)*d) : 0 < z := by
  have h : 0 < a := by rw [ha]; positivity
  have e : 0 < (l+a)*(2*A*n+b*t) := by
    have eq : (l+a)*(2*A*n+b*t) = 2*l*A*n + A*b*(n+n^2+P) := by
      linear_combination b * left + 2*A*n * ha
    rw [eq]
    positivity
  have f := pos_of_mul_pos_right e (by positivity : 0 ≤ l+a)
  have g : (a+r)*V*d < 0 := by
    have eq : (a+r)*V*d = -(C*b*(n+n^2+Q)/2 + r*n*C) := by
      linear_combination (a+r) * dens + b/2 * right - n*C * ha
    rw [eq]
    exact neg_neg_of_pos (by positivity)
  have dd : 0 < -d := pos_of_mul_pos_right (show 0 < (a+r)*V*(-d) by
    rw [mul_neg]; exact neg_pos.mpr g) (by positivity)
  apply pos_of_mul_pos_right (a := l+a) _ (by positivity)
  rw [turn, neg_mul, ← mul_neg]
  exact mul_pos f dd

#print axioms order_effect
#print axioms thermodynamic
#print axioms isolated
#print axioms work
#print axioms derivative_freedom
#print axioms radar
end Balance
