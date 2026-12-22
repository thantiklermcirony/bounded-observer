import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
A local reconstruction at one event in a supplied orthonormal frame of
signature (-+++). Each direction must refer to the same symmetric tensor.
-/

namespace Focus
noncomputable section

/-- The ten independent entries of a symmetric covariant 4 by 4 tensor. -/
@[ext] structure Form where
  tt : ℝ
  tx : ℝ
  ty : ℝ
  tz : ℝ
  xx : ℝ
  yy : ℝ
  zz : ℝ
  xy : ℝ
  xz : ℝ
  yz : ℝ

structure Vec where
  x : ℝ
  y : ℝ
  z : ℝ

def quad (R : Form) (t : ℝ) (v : Vec) : ℝ :=
  R.tt * t ^ 2 + 2 * t * (R.tx * v.x + R.ty * v.y + R.tz * v.z) +
  R.xx * v.x ^ 2 + R.yy * v.y ^ 2 + R.zz * v.z ^ 2 +
  2 * (R.xy * v.x * v.y + R.xz * v.x * v.z + R.yz * v.y * v.z)

def den (v : Vec) : ℝ := 1 - (v.x ^ 2 + v.y ^ 2 + v.z ^ 2)
def reading (R : Form) (v : Vec) : ℝ := quad R 1 v / den v
def boost (v : Vec) : ℝ := (Real.sqrt (den v))⁻¹
def spatial (v : Vec) : Vec := ⟨boost v * v.x, boost v * v.y, boost v * v.z⟩
def metric : Form := ⟨-1, 0, 0, 0, 1, 1, 1, 0, 0, 0⟩

/-- Evaluate R on u = (1,v)/√(1−|v|²). -/
theorem normalized (R : Form) {v : Vec} (hv : 0 < den v) :
    quad R (boost v) (spatial v) = reading R v := by
  calc
    _ = quad R 1 v * boost v ^ 2 := by unfold quad spatial; dsimp only; ring
    _ = reading R v := by rw [boost, inv_pow, Real.sq_sqrt hv.le, reading, div_eq_mul_inv]

theorem unit_timelike {v : Vec} (hv : 0 < den v) :
    quad metric (boost v) (spatial v) = -1 := by
  rw [normalized metric hv, reading, div_eq_iff hv.ne']
  unfold quad metric den
  dsimp only
  ring

def rest : Vec := ⟨0, 0, 0⟩

inductive Ray where
  | xp | xm | yp | ym | zp | zm | xy | xz | yz

def move (b : ℝ) : Ray → Vec
  | .xp => ⟨b, 0, 0⟩
  | .xm => ⟨-b, 0, 0⟩
  | .yp => ⟨0, b, 0⟩
  | .ym => ⟨0, -b, 0⟩
  | .zp => ⟨0, 0, b⟩
  | .zm => ⟨0, 0, -b⟩
  | .xy => ⟨b, b, 0⟩
  | .xz => ⟨b, 0, b⟩
  | .yz => ⟨0, b, b⟩

theorem rest_valid : 0 < den rest := by simp [den, rest]

theorem move_valid {b : ℝ} (h : 2 * b ^ 2 < 1) (r : Ray) :
    0 < den (move b r) := by
  cases r <;> dsimp only [den, move] <;> linarith

/-- The rest reading and nine moving readings determine every component.
Opposite probes isolate time-space terms. Paired probes isolate spatial mixed terms. -/
theorem ten_determine {A B : Form} {b : ℝ} (hb : 0 < b) (hs : 2 * b ^ 2 < 1)
    (h0 : reading A rest = reading B rest)
    (hm : ∀ r, reading A (move b r) = reading B (move b r)) : A = B := by
  have tt : A.tt = B.tt := by simpa [reading, den, rest, quad] using h0
  have h (r : Ray) : quad A 1 (move b r) = quad B 1 (move b r) :=
    (div_left_inj₀ (move_valid hs r).ne').mp (hm r)
  have xp := h .xp
  have xm := h .xm
  have yp := h .yp
  have ym := h .ym
  have zp := h .zp
  have zm := h .zm
  have xy := h .xy
  have xz := h .xz
  have yz := h .yz
  simp [quad, move] at xp xm yp ym zp zm xy xz yz
  have b2 := pow_ne_zero 2 hb.ne'
  apply Form.ext
  · exact tt
  · exact mul_right_cancel₀ hb.ne' (by linarith only [xp, xm])
  · exact mul_right_cancel₀ hb.ne' (by linarith only [yp, ym])
  · exact mul_right_cancel₀ hb.ne' (by linarith only [zp, zm])
  · exact mul_right_cancel₀ b2 (by linarith only [tt, xp, xm])
  · exact mul_right_cancel₀ b2 (by linarith only [tt, yp, ym])
  · exact mul_right_cancel₀ b2 (by linarith only [tt, zp, zm])
  · exact mul_right_cancel₀ b2 (by linarith only [tt, xp, yp, xy])
  · exact mul_right_cancel₀ b2 (by linarith only [tt, xp, zp, xz])
  · exact mul_right_cancel₀ b2 (by linarith only [tt, yp, zp, yz])

/-- Add c times the metric with signature (-+++). -/
def shift (A : Form) (c : ℝ) : Form :=
  ⟨A.tt - c, A.tx, A.ty, A.tz, A.xx + c, A.yy + c, A.zz + c, A.xy, A.xz, A.yz⟩

theorem reading_shift (A : Form) (c : ℝ) {v : Vec} (hv : 0 < den v) :
    reading (shift A c) v = reading A v - c := by
  unfold reading
  field_simp
  dsimp only [quad, den, shift]
  ring

/-- Relative readings miss exactly an additive multiple of the metric. -/
theorem contrasts_iff {A B : Form} {b : ℝ} (hb : 0 < b) (hs : 2 * b ^ 2 < 1) :
    (∀ r, reading A (move b r) - reading A rest =
      reading B (move b r) - reading B rest) ↔ ∃ c : ℝ, B = shift A c := by
  constructor
  · intro h
    refine ⟨reading A rest - reading B rest, ten_determine hb hs ?_ ?_⟩
    · rw [reading_shift _ _ rest_valid]
      ring
    · intro r
      rw [reading_shift _ _ (move_valid hs r)]
      linarith only [h r]
  · rintro ⟨c, rfl⟩ r
    rw [reading_shift _ _ (move_valid hs r), reading_shift _ _ rest_valid]
    ring

/-- With p the clock rate and p' = −θp, differentiating p' gives the
Schwarzian of the accumulated clock reading. The rate must be nonzero. -/
theorem clock_schwarzian {p theta : ℝ → ℝ} {t thetaDot : ℝ}
    (hn : p t ≠ 0) (hp : ∀ u, HasDerivAt p (-(theta u * p u)) u)
    (ht : HasDerivAt theta thetaDot t) :
    deriv (deriv p) t / p t - 3 / 2 * (deriv p t / p t) ^ 2 =
      -thetaDot - theta t ^ 2 / 2 := by
  have eq : deriv p = -(theta * p) := funext fun u => (hp u).deriv
  have h2 : HasDerivAt (deriv p) (-(thetaDot * p t + theta t * (-(theta t * p t)))) t := by
    rw [eq]
    exact (ht.mul (hp t)).neg
  rw [h2.deriv, (hp t).deriv]
  field_simp
  ring

/-- Scalar correction assuming the Schwarzian and Raychaudhuri relations.
The shear and vorticity arguments are squared contractions. -/
theorem corrected_focus {S theta thetaDot shearSq rotationSq ricci divA : ℝ}
    (clock : S = -thetaDot - theta ^ 2 / 2)
    (ray : thetaDot = -theta ^ 2 / 3 - shearSq + rotationSq - ricci + divA) :
    S + theta ^ 2 / 6 - shearSq + rotationSq + divA = ricci := by
  rw [clock, ray]
  ring

end
end Focus

#print axioms Focus.normalized
#print axioms Focus.unit_timelike
#print axioms Focus.rest_valid
#print axioms Focus.move_valid
#print axioms Focus.ten_determine
#print axioms Focus.reading_shift
#print axioms Focus.contrasts_iff
#print axioms Focus.clock_schwarzian
#print axioms Focus.corrected_focus
