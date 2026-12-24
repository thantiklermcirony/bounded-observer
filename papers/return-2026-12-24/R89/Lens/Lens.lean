import Speed
import BoundedObserver.Einstein
noncomputable section
open Polynomial BoundedObserver
namespace Lens

theorem edge {h : ℕ} (P Q R : ℝ[X]) (nz : P.eval 0 ≠ 0)
    (root : X^2 ∣ Q) (deg : R.natDegree ≤ 2*h) (eq : Q^h = R * P^(h-1)) :
    ∃ c : ℝ, R = X^(2*h) * C c := by
  have hp : ¬X ∣ P^(h-1) := by
    rintro ⟨g,hg⟩
    have he := congrArg (Polynomial.eval (0:ℝ)) hg
    simp [nz] at he
  have hx : X^(2*h) ∣ R := by
    apply prime_X.pow_dvd_of_dvd_mul_right _ hp
    rw [←eq,pow_mul]
    exact pow_dvd_pow_of_dvd root h
  obtain ⟨f,rfl⟩ := hx
  by_cases hf : f = 0
  · exact ⟨0,by simp [hf]⟩
  rw [natDegree_mul (pow_ne_zero _ X_ne_zero) hf,natDegree_X_pow] at deg
  exact ⟨f.coeff 0,congrArg (X^(2*h) * ·) (eq_C_of_natDegree_eq_zero (by omega))⟩

theorem odds {h : ℕ} (hh : h ≠ 0) {r a s : ℝ} (hr : 0 ≤ r) (ha : 0 ≤ a)
    (e : r^h = a^h * s^(2*h)) : r = a*s^2 := by
  rw [pow_mul,←mul_pow] at e
  exact (pow_left_inj₀ hr (by positivity) hh).mp e

def coord (u : ℝ) := (u-1)/(u+1)
theorem interval {u : ℝ} (hu : 0<u) : -1 < coord u ∧ coord u < 1 := by
  unfold coord
  constructor
  · rw [lt_div_iff₀ (by positivity : 0<u+1)]
    linarith
  · rw [div_lt_iff₀ (by positivity : 0<u+1)]
    linarith

theorem add {r u : ℝ} (hr : 0<r) (hu : 0<u) :
    coord (r*u) = eadd (coord r) (coord u) := by
  have e : 1 + coord r * coord u = 2*(r*u+1)/((r+1)*(u+1)) := by
    unfold coord
    field_simp
    ring
  unfold eadd
  rw [e]
  unfold coord
  field_simp
  ring

theorem bridge {r u : ℝ} (hr : 0<r) (hu : 0<u) :
    rap (coord (r*u)) = rap (coord r) + rap (coord u) := by
  rw [add hr hu]
  exact rap_eadd (interval hr).1 (interval hr).2 (interval hu).1 (interval hu).2

theorem cost {h : ℕ} {p u c : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) (hu : 0<u)
    (left : c ≤ 1) (right : c*u^h ≤ 1) :
    c*(1-p+u*p)^h ≤ ((1-p+u*p)/(max 1 u))^h := by
  rw [div_pow,le_div_iff₀ (by positivity)]
  have e : c*(max 1 u)^h ≤ 1 := by
    rcases le_total u 1 with h1|h1
    · simpa [max_eq_left h1] using left
    · simpa [max_eq_right h1] using right
  have hv : 0 ≤ 1-p := sub_nonneg.mpr hp'
  rw [mul_right_comm]
  exact mul_le_of_le_one_left (by positivity) e
end Lens
#print axioms Lens.edge
#print axioms Lens.odds
#print axioms Lens.interval
#print axioms Lens.add
#print axioms Lens.bridge
#print axioms Lens.cost
