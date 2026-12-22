import Repair
noncomputable section
namespace Flow

def weight (x y : ℝ) (w : List Bool) : ℝ :=
  x^(w.count true) * y^(w.count false)
def post (x y : ℝ) (w : List Bool) : ℝ :=
  weight x y w / (weight x y w + weight y x w)
def path (x y : ℝ) (w : List Bool) : ℝ :=
  (weight x y w + weight y x w) / (2*(x+y)^w.length)

/-- Each node is a history in reverse order. No independence assumption. -/
def calibrated (x y : ℝ) (P : List Bool → ℝ) : Prop :=
  P [] = 1 ∧ ∀ w,
    P (true::w) + P (false::w) = P w ∧
    P (true::w) * post x y (true::w) + P (false::w) * post x y (false::w) =
      P w * post x y w

theorem grow (x y : ℝ) (w : List Bool) :
    weight x y (true::w) = weight x y w * x ∧
    weight x y (false::w) = weight x y w * y := by
  constructor <;> simp [weight,pow_succ] <;> ring

variable {x y : ℝ} (hx : 0 < x) (hy : 0 < y)
include hx hy

theorem positive (w : List Bool) : 0 < weight x y w ∧ 0 < weight y x w := by
  unfold weight
  constructor <;> positivity

theorem possible : calibrated x y (path x y) := by
  refine ⟨by norm_num [path,weight],?_⟩
  intro w
  obtain ⟨a,b⟩ := positive hx hy w
  simp only [path,post,(grow x y w).1,(grow y x w).1,(grow x y w).2,
    (grow y x w).2,List.length_cons,pow_succ]
  constructor <;> field_simp
  ring

theorem distinct (neq : x ≠ y) (w : List Bool) :
    post x y (true::w) ≠ post x y (false::w) := by
  obtain ⟨a,b⟩ := positive hx hy w
  simp only [post,(grow x y w).1,(grow y x w).1,(grow x y w).2,(grow y x w).2]
  intro h
  field_simp at h
  have e : weight x y w * weight y x w * (x+y) * (x-y) = 0 := by linear_combination weight x y w * h
  exact (mul_ne_zero (by positivity) (sub_ne_zero.mpr neq)) e

theorem forced (neq : x ≠ y) (P : List Bool → ℝ) (h : calibrated x y P) :
    P = path x y := by
  have c := possible hx hy
  funext w
  induction w with
  | nil => exact h.1.trans c.1.symm
  | cons s w ih =>
    obtain ⟨d,e⟩ := h.2 w
    obtain ⟨a,b⟩ := c.2 w
    rw [ih] at d e
    have v : (P (true::w) - path x y (true::w)) *
        (post x y (true::w) - post x y (false::w)) = 0 := by
      linear_combination e - b - post x y (false::w) * d + post x y (false::w) * a
    have u := sub_eq_zero.mp ((mul_eq_zero.mp v).resolve_right
      (sub_ne_zero.mpr (distinct hx hy neq w)))
    cases s
    · linarith
    · exact u

theorem counts (neq : x ≠ y) (P : List Bool → ℝ) (h : calibrated x y P)
    (w : List Bool) :
    (w.length.choose (w.count true) : ℝ) * P w =
      Peaks.mix x y w.length (w.count true) / (2*(x+y)^w.length) := by
  have u : w.count true + w.count false = w.length := by
    clear h
    induction w with
    | nil => simp
    | cons s w ih =>
      cases s <;> simp <;> omega
  rw [forced hx hy neq P h]
  unfold path weight Peaks.mix
  rw [show w.length - w.count true = w.count false by omega]
  ring

omit hx hy in
theorem size (x y : ℝ) (w : List Bool) :
    weight x y w * weight y x w = (x*y)^w.length := by
  induction w with
  | nil => simp [weight]
  | cons s w ih =>
    rw [List.length_cons,pow_succ,← ih]
    cases s
    · rw [(grow x y w).2,(grow y x w).2]; ring
    · rw [(grow x y w).1,(grow y x w).1]; ring

def radius (x y d : ℝ) (w : List Bool) : ℝ :=
  2*d^w.length/(weight x y w + weight y x w)

theorem circle {d : ℝ} (e : d^2 = x*y) (w : List Bool) :
    (2*post x y w - 1)^2 + radius x y d w ^ 2 = 1 := by
  obtain ⟨a,b⟩ := positive hx hy w
  have h : (d^w.length)^2 = weight x y w * weight y x w := by
    rw [size,← e,← pow_mul,← pow_mul,mul_comm w.length]
  unfold post radius
  field_simp
  linear_combination 4*h

theorem shrink (neq : x ≠ y) (P : List Bool → ℝ) (h : calibrated x y P)
    (d : ℝ) (w : List Bool) :
    P w * radius x y d w = (2*d/(x+y))^w.length / 2^w.length := by
  obtain ⟨a,b⟩ := positive hx hy w
  rw [forced hx hy neq P h]
  unfold path radius
  rw [div_pow,mul_pow]
  field_simp

end Flow

#print axioms Flow.grow
#print axioms Flow.positive
#print axioms Flow.possible
#print axioms Flow.distinct
#print axioms Flow.forced
#print axioms Flow.counts
#print axioms Flow.size
#print axioms Flow.circle
#print axioms Flow.shrink
