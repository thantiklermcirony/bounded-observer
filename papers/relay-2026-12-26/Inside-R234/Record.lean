import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Fin

namespace Record234
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- A finite message with one decoded response for two inputs. -/
theorem common_record (x y z ε : ℝ) (a : |x-z| ≤ ε) (b : |y-z| ≤ ε) :
    |x-y| ≤ 2*ε := by
  rw [abs_le] at *
  constructor <;> linarith

theorem half_gap (x y z : ℝ) :
    |x-y|/2 ≤ max |x-z| |y-z| := by
  have h := common_record x y z _ (le_max_left _ _) (le_max_right _ _)
  linarith

/- Evaluation on the binary cube determines a separately affine response.
   The base vector x is arbitrary. Recursion sets each listed coordinate. -/
def interpolate {ι : Type} [DecidableEq ι] (x : ι → ℝ)
    (f : (ι → ℝ) → ℝ) : List ι → (ι → ℝ) → ℝ
  | [], y => f y
  | i :: tail, y =>
      (1 - x i) * interpolate x f tail (Function.update y i 0) +
      x i * interpolate x f tail (Function.update y i 1)

theorem expand {ι : Type} [DecidableEq ι] (x : ι → ℝ)
    (f : (ι → ℝ) → ℝ)
    (affine : ∀ (y : ι → ℝ) i, f y =
      (1 - y i)*f (Function.update y i 0) + y i*f (Function.update y i 1))
    (l : List ι) (hl : l.Nodup)
    (y : ι → ℝ) (h : ∀ i ∈ l, x i = y i) :
    interpolate x f l y = f y := by
  induction l generalizing y with
  | nil => rfl
  | cons i l ih =>
    obtain ⟨fresh,tail⟩ := List.nodup_cons.mp hl
    have same (a : ℝ) (j) (hj : j ∈ l) : x j = Function.update y i a j := by
      have hne : j ≠ i := by
        intro e
        exact fresh (e ▸ hj)
      rw [Function.update_of_ne hne]
      exact h j (List.mem_cons_of_mem i hj)
    rw [interpolate, ih tail _ (same 0), ih tail _ (same 1), h i (by simp)]
    exact (affine y i).symm

theorem scaling (m r : ℕ) (hm : 2 ≤ m) (hr : 1 ≤ r) :
    (r + 1 < m*r) ↔ ¬(m = 2 ∧ r = 1) := by
  constructor
  · rintro bad ⟨rfl,rfl⟩
    norm_num at bad
  intro hex
  by_cases e : m = 2
  · subst m
    have := fun (u : r = 1) => hex ⟨rfl,u⟩
    omega
  have ht : 3 ≤ m := by omega
  have := Nat.mul_le_mul_right r ht
  omega

theorem selected_cell (N w c α leading rem : ℝ)
    (hn : 0 < N) (hw : 0 ≤ w) (ha : 0 ≤ α)
    (hl : c ≤ leading) (he : -(N*α*c/2) ≤ rem) :
    w*α*c/2 ≤ w/N*(N*α*leading+rem) := by
  have h := mul_le_mul_of_nonneg_left hl (mul_nonneg hn.le ha)
  have k : N*α*c/2 ≤ N*α*leading+rem := by linarith
  calc
    _ = w/N*(N*α*c/2) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left k (div_nonneg hw hn.le)

/- A uniform signal would contradict convergence. -/
theorem obstruction (x : ℕ → ℝ) (c : ℝ) (hc : 0 < c)
    (h : ∀ᶠ i in Filter.atTop, c ≤ |x i|) :
    ¬ Filter.Tendsto x Filter.atTop (nhds 0) := by
  intro t
  have b := (Metric.tendsto_nhds.mp t) c hc
  obtain ⟨i,hi,hj⟩ := (h.and b).exists
  rw [Real.dist_eq,sub_zero] at hj
  exact (not_lt_of_ge hi) hj

theorem symbol_gain (N signal cost : ℝ) (hn : 0 < N) (h : cost < signal * N) :
    cost*N < signal*N^2 := by
  nlinarith [mul_lt_mul_of_pos_right h hn]

theorem pulse (A B b E S : ℝ)
    (h : A*(E+1)+B*S+b=A*E+B*S+b) : A = 0 := by linarith

theorem spatial_projection (E S : ℝ) :
    -E - (-2*E + 2*S)/2 = -S := by ring

theorem time_average (A B b E S : ℝ) :
    A*E+B*S+b = (-(A+B))*(-S) + (-A/2)*(-2*E+2*S) + b := by ring

theorem conservation (c grad : ℝ) (h : c*grad = 0) (e : grad ≠ 0) :
    c = 0 := (mul_eq_zero.mp h).resolve_right e

/- Robust finite communication for all requests, taking the output metric
   to be uniform error over the requests. -/
def RobustFinite {X Y : Type*} [MetricSpace X] [MetricSpace Y] (f : X → Y) :=
  ∀ K : Set X, IsCompact K → ∀ ε : ℝ, 0 < ε →
    ∃ δ : ℝ, 0 < δ ∧ ∃ codes : Set Y, codes.Finite ∧
      ∀ x ∈ K, ∃ z ∈ codes, ∀ y ∈ K, dist y x < δ → dist (f y) z < ε

theorem communication {X Y : Type*} [MetricSpace X] [MetricSpace Y] (f : X → Y) :
    Continuous f ↔ RobustFinite f := by
  constructor
  · intro h K hk ε he
    obtain ⟨δ,hd,hu⟩ := Metric.uniformContinuousOn_iff.mp
      (hk.uniformContinuousOn_of_continuous h.continuousOn) ε he
    have hp : 0 < δ/2 := by linarith
    obtain ⟨t,sub,fin,cov⟩ := hk.finite_cover_balls hp
    refine ⟨δ/2,hp,f '' t,fin.image f,?_⟩
    intro x hx
    obtain ⟨a,ha,ha'⟩ := Set.mem_iUnion₂.mp (cov hx)
    refine ⟨f a,Set.mem_image_of_mem f ha,?_⟩
    intro y hy hb
    apply hu y hy a (sub ha)
    have hz := Metric.mem_ball.mp ha'
    linarith [dist_triangle y x a]
  intro h
  apply continuous_iff_seqContinuous.mpr
  intro u x hx
  apply Metric.tendsto_nhds.mpr
  intro ε he
  obtain ⟨δ,hd,codes,_,cover⟩ := h _ hx.isCompact_insert_range (ε/2) (by linarith)
  have hm : x ∈ insert x (Set.range u) := Set.mem_insert x _
  obtain ⟨z,_,hz⟩ := cover x hm
  have hb := hz x hm (by simpa using hd)
  filter_upwards [Metric.tendsto_nhds.mp hx δ hd] with i hi
  have ha := hz (u i) (Set.mem_insert_of_mem _ (Set.mem_range_self i)) hi
  change dist (f (u i)) (f x) < ε
  linarith [dist_triangle (f (u i)) z (f x),dist_comm (f x) z]

theorem ripple_average (t s : ℝ) (ht : t ≠ 0) (hs : 0 < s)
    (h : s^2 + t^2 = 1) :
    (1/s - 1)/t^2 = 1/(s*(1+s)) := by
  have hh : 1+s ≠ 0 := by linarith
  field_simp
  nlinarith

theorem ripple_floor (s : ℝ) (hs : 0 < s) (hu : s ≤ 1) :
    1/2 ≤ 1/(s*(1+s)) := by
  have h : 0 < s*(1+s) := mul_pos hs (by linarith)
  rw [le_div_iff₀ h]
  nlinarith

end

#print axioms common_record
#print axioms half_gap
#print axioms expand
#print axioms scaling
#print axioms selected_cell
#print axioms obstruction
#print axioms symbol_gain
#print axioms pulse
#print axioms spatial_projection
#print axioms time_average
#print axioms conservation
#print axioms communication
#print axioms ripple_average
#print axioms ripple_floor
end Record234
