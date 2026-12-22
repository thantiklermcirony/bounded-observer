import RescueWindow

/-! Rational identities for a two-signal generator affine in a calibrated knob.
The fold basis and the affine dependence are hypotheses. -/

namespace AffineFold
open Real
noncomputable section

def C (k b f : ℝ) := 1 + b*f/k
def disc (k b f : ℝ) := k*f + b*f^2

theorem shear {k : ℝ} (hk : k ≠ 0) (r l f d u v : ℝ) :
    let U := d*u+r*f*u+k*f*v
    let V := d*v+(1+l*f)*u-r*f*v
    U = d*u + k*f*(v+r/k*u) ∧
    V + r/k*U = d*(v+r/k*u) + C k (r^2+k*l) f * u := by
  dsimp [C]
  constructor <;> field_simp <;> ring

theorem ratio {u v : ℝ → ℝ} {d k b f t : ℝ} (hv : v t ≠ 0)
    (du : HasDerivAt u (d*u t+k*f*v t) t)
    (dv : HasDerivAt v (d*v t+C k b f*u t) t) :
    HasDerivAt (fun s => u s/v s) (k*f - C k b f * (u t/v t)^2) t := by
  refine (du.div dv hv).congr_deriv ?_
  field_simp
  ring

theorem rate_square {k b f x : ℝ} (hk : k ≠ 0)
    (atRest : k*f = C k b f * x^2) :
    (2*C k b f*x)^2 = 4*disc k b f := by
  calc
    _ = 4*C k b f*(C k b f*x^2) := by ring
    _ = _ := by
      rw [← atRest]
      unfold C disc
      field_simp

theorem identify {k b u v : ℝ} (hu : u ≠ 0) (hv : v ≠ 0) (huv : u ≠ v) :
    disc k b u/u = disc k b v/v ↔ b = 0 := by
  have div (f : ℝ) (hf : f ≠ 0) : disc k b f / f = k + b*f := by
    unfold disc
    field_simp
  rw [div u hu, div v hv, add_right_inj, ← sub_eq_zero, ← mul_sub, mul_eq_zero]
  simp [sub_ne_zero.mpr huv]

theorem rigidity {k b u v : ℝ} (hu : u ≠ 0) (hv : v ≠ 0) (huv : u ≠ v)
    (eq : disc k b u/u = disc k b v/v) :
    ∀ f x : ℝ, k*f - C k b f*x^2 = k*f - x^2 := by
  rw [(identify hu hv huv).mp eq]
  simp [C]

theorem transit {x : ℝ → ℝ} {k b a A B T : ℝ} (hk : 0 < k)
    (ha : 0 < a) (hc : 0 < C k b (-a))
    (ini : x 0 = A) (exit : x T = -B)
    (h : ∀ t ∈ Set.uIcc 0 T, HasDerivAt x (k*(-a)-C k b (-a)*x t^2) t) :
    T = RescueWindow.passageTime (C k b (-a)) A B (k*a/C k b (-a)) := by
  refine RescueWindow.normal_form_passage_time hc (by positivity) ini exit ?_
  intro t ht
  refine (h t ht).congr_deriv ?_
  field_simp
  ring

#print axioms shear
#print axioms ratio
#print axioms rate_square
#print axioms rigidity
#print axioms transit
end
end AffineFold
