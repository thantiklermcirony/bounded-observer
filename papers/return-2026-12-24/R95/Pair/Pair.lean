import Escape

/-! R93. The even harmonic sector of the internal pair.
The Casimir operator and the inertia ratio are physical inputs. -/
namespace BO93.Pair
noncomputable section

def mass (L J m : ℝ) (n l : ℕ) := m + J*(L*(2*(n:ℝ))^2+l*((l:ℝ)+2))

theorem ground {L J m : ℝ} (hL : 0 < L) (hJ : 0 < J)
    {n l : ℕ} (hn : 1 ≤ n) :
    mass L J m 1 0 ≤ mass L J m n l := by
  unfold mass
  have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hx : (2*(1:ℝ))^2 ≤ (2*(n:ℝ))^2 := by nlinarith
  push_cast
  rw [zero_mul,add_zero]
  exact add_le_add_right (mul_le_mul_of_nonneg_left (le_add_of_le_of_nonneg
    (mul_le_mul_of_nonneg_left hx hL.le) (by positivity)) hJ.le) _

theorem pairGaps (L J m : ℝ) :
    mass L J m 2 0 - mass L J m 1 0 = 12*L*J ∧
    mass L J m 1 2 - mass L J m 1 0 = 8*J ∧
    3*(mass L J m 1 0 - m) = 12*L*J := by
  unfold mass
  push_cast
  constructor
  · ring
  · constructor <;> ring

theorem detChannel (t : ℝ) :
    Real.cos (2*t) * Real.sin (2*t) = Real.sin (4*t)/2 := by
  rw [show 4*t = 2*(2*t) by ring, Real.sin_two_mul (2*t)]
  ring

theorem traceChannel (x : ℝ) :
    Real.sin x * ((2*Real.cos x)^2-1) = Real.sin (3*x) := by
  rw [Real.sin_three_mul]
  have h := congrArg (fun a => a * Real.sin x) (Real.sin_sq_add_cos_sq x)
  linarith

open BO93.Escape

def ready (L J m s A B : ℝ) :=
  let g := mass L J m 1 0
  let a := mass L J m 2 0 - g
  let b := mass L J m 1 2 - g
  edge g a * s ≤ 2*A ∧ 2*A ≤ a*s ∧ edge g b * s ≤ 2*B ∧ 2*B ≤ b*s

theorem discriminate {J m s A B : ℝ} (hJ : 0 < J) (hm : 0 ≤ m) (hs : 0 < s) :
    (ready 1 J m s A B → A/B ≤ 9/4) ∧
    (ready 3 J m s A B → 45/16 ≤ A/B) := by
  constructor
  · intro h
    obtain ⟨ha,hb,hg⟩ := pairGaps 1 J m
    exact (meanReal (by linarith only [hb,hJ]) (by linarith only [ha,hb])
      (by linarith only [ha,hg,hm]) hs h.2.1 h.2.2.1).2
  · intro h
    obtain ⟨ha,hb,hg⟩ := pairGaps 3 J m
    have hbp : 0 < mass 3 J m 1 2 - mass 3 J m 1 0 := by linarith
    have hgp : 0 < mass 3 J m 1 0 := by linarith
    have hep := (limits hgp hbp).1
    have hl := h.2.2.1
    have hp : 0 < B := by
      nlinarith [mul_pos (show 0 < edge (mass 3 J m 1 0) (mass 3 J m 1 2 - mass 3 J m 1 0)
          by linarith) hs]
    exact meanComplex hbp (by linarith only [ha,hb])
      (by linarith only [ha,hg,hm]) hs h.1 h.2.2.2 hp

#print axioms ground
#print axioms pairGaps
#print axioms detChannel
#print axioms traceChannel
#print axioms discriminate
end
end BO93.Pair
