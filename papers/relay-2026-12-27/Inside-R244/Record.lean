import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record244
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/-- A square remainder at a finite crossing. -/
theorem one_root (r x e m : ℝ) (pr : 0 < r) (hx : (1+r)*x=1)
    (he : r*e=x) :
    (1-m)^2*e + (m^2-2*m)*x + m^2 = (1+1/r)*(x-m)^2 := by
  field_simp
  linear_combination (1-m)^2 * he + (m^2-x)*hx

theorem gap_sum {ι : Type*} (s : Finset ι) (w r x e : ι → ℝ) (m E : ℝ)
    (mass : ∑ i ∈ s, w i = 1)
    (pr : ∀ i ∈ s, 0 < r i)
    (hx : ∀ i ∈ s, (1+r i)*x i=1)
    (he : ∀ i ∈ s, r i*e i=x i)
    (bar : ∑ i ∈ s, w i*x i=m)
    (energy : ∑ i ∈ s, w i*e i=E) :
    (1-m)*((1-m)*E-m^2) =
    ∑ i ∈ s, w i*((1+1/r i)*(x i-m)^2) := by
  calc
    _ = (1-m)^2*(∑ i ∈ s, w i*e i) +
       (m^2-2*m)*(∑ i ∈ s, w i*x i) + m^2*(∑ i ∈ s, w i) := by
          rw [mass, bar, energy]
          ring
    _ = _ := by
      simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i hi
      rw [← one_root (r i) (x i) (e i) m (pr i hi) (hx i hi) (he i hi)]
      ring

theorem one_scale {ι : Type*} (s : Finset ι) (w r x e D : ι → ℝ) (m E K : ℝ)
    (mass : ∑ i ∈ s, w i = 1) (pw : ∀ i ∈ s, 0 < w i)
    (pr : ∀ i ∈ s, 0 < r i) (sr : ∀ i ∈ s, r i < 1)
    (hx : ∀ i ∈ s, (1+r i)*x i=1)
    (he : ∀ i ∈ s, r i*e i=x i)
    (ten : ∀ i ∈ s, D i*(1-(r i)^2)=K)
    (bar : ∑ i ∈ s, w i*x i=m)
    (energy : ∑ i ∈ s, w i*e i=E)
    (pass : (1-m)*E=m^2) :
    ∀ i ∈ s, x i=m ∧ D i=K*m^2/(2*m-1) := by
  have H := gap_sum s w r x e m E mass pr hx he bar energy
  rw [pass, sub_self, mul_zero] at H
  have p : ∀ i ∈ s, 0 ≤ w i*((1+1/r i)*(x i-m)^2) := by
    intro i hi
    have hp := pw i hi
    have hr := pr i hi
    positivity
  have h := (Finset.sum_eq_zero_iff_of_nonneg p).mp H.symm
  intro i hi
  have rp := pr i hi
  have hp := pw i hi
  have pp : 0 < 1+1/r i := by positivity
  have z := h i hi
  have xi : x i=m := by
    by_contra ne
    exact (ne_of_gt (mul_pos hp (mul_pos pp (sq_pos_of_ne_zero (sub_ne_zero.mpr ne))))) z
  refine ⟨xi, ?_⟩
  have hxm := hx i hi
  rw [xi] at hxm
  have pos : 0 < m := pos_of_mul_pos_right (by linarith : 0 < (1+r i)*m) (by linarith)
  have ps := mul_pos (sub_pos.mpr (sr i hi)) pos
  apply (eq_div_iff (show 2*m-1 ≠ 0 by linarith)).mpr
  linear_combination m^2 * (ten i hi) + D i*(1+(r i-1)*m)*hxm

theorem recover_fraction {ι : Type*} (s : Finset ι) (x u : ι → ℝ) (m y : ℝ)
    (pos : 0 < m) (one : ∀ i ∈ s, x i=m) (readout : ∑ i ∈ s, u i*x i=y) :
    ∑ i ∈ s, u i = y/m := by
  apply (eq_div_iff pos.ne').mpr
  rw [← readout, Finset.sum_mul]
  exact Finset.sum_congr rfl fun i hi => by rw [one i hi]

theorem full_function {ι : Type*} (s : Finset ι) (u v D : ι → ℝ)
    (A B : ℝ → ℝ) (d b l r : ℝ)
    (one : ∀ i ∈ s, D i=d) (mass : ∑ i ∈ s, u i=l) (rest : ∑ i ∈ s, v i=r) :
    ∑ i ∈ s, (u i*A (D i)+v i*b*B (D i)) = l*A d+r*b*B d := by
  rw [← mass, ← rest, Finset.sum_add_distrib, Finset.sum_mul, Finset.sum_mul,
    Finset.sum_mul]
  congr 1
  · exact Finset.sum_congr rfl fun i hi => by rw [one i hi]
  · exact Finset.sum_congr rfl fun i hi => by rw [one i hi]

theorem shear_balance (x y s t a b c u w g K h P Q L : ℝ)
    (rx : x+t*s=K*(P+h)) (ry : y+t*u=K*(Q+h))
    (px : P=L+a*b+w+g) (py : Q=L+a*c+w) :
    x-y+t*(s-u)-K*(a*b-a*c)=K*g := by
  linear_combination rx - ry + K * px - K * py

theorem unforced_ratio (g L a x y P Q : ℝ) (pl : 0 < L)
    (shear : P-Q=a*(x-y)+g*L) : (P-Q-a*(x-y))/L=g := by
  apply (div_eq_iff pl.ne').mpr
  linarith

theorem read_order (C ε lo hi d R S : ℝ)
    (gap : 2*ε < C*d*(hi-lo)) (left : R ≤ C*d*lo+ε)
    (right : C*d*hi-ε ≤ S) : R < S := by linarith

theorem bounded_inference (l u m d z ε : ℝ) (p : 0 < d)
    (gain : d*(u-l) ≤ z-m) (overlap : z-ε ≤ m+ε) :
    u-l ≤ 2*ε/d := by
  apply (le_div_iff₀ p).mpr
  linarith

section
variable {X : Type*} [AddCommGroup X] [Module ℝ X] (A : X →ₗ[ℝ] X)

def step (g : ℝ) (x : X) : X := A x + g • x

def factors : List ℝ → X → X
  | [], x => x
  | a :: l, x => step A a (factors l x)

theorem commute (a b : ℝ) (x : X) :
    step A a (step A b x) = step A b (step A a x) := by
  simp only [step, map_add, map_smul, smul_add, smul_smul, mul_comm a b]
  ac_rfl

theorem divide_once (a b : ℝ) (x y : X) (ne : b ≠ a)
    (eq : step A a x = step A b y) :
    step A b ((b-a)⁻¹ • (x-y))=x := by
  have main : A (x-y)+ b • (x-y)=(b-a) • x := by
    unfold step at eq
    rw [map_sub, smul_sub, sub_smul]
    rw [show A y = A x+a • x-b • y from eq_sub_of_add_eq eq.symm]
    abel
  unfold step
  rw [map_smul, smul_comm b, ← smul_add, main, inv_smul_smul₀ (sub_ne_zero.mpr ne)]

theorem common_return (l : List ℝ) (nd : l.Nodup) (h : X) :
    (∀ g ∈ l, ∃ x, step A g x=h) ↔ ∃ x, factors A l x=h := by
  induction l generalizing h with
  | nil => simp [factors]
  | cons a l ih =>
    obtain ⟨na, nl⟩ := List.nodup_cons.mp nd
    constructor
    · intro all
      obtain ⟨x, hx⟩ := all a (by simp)
      have rest : ∀ g ∈ l, ∃ y, step A g y=x := by
        intro g hg
        obtain ⟨y, hy⟩ := all g (List.mem_cons_of_mem a hg)
        exact ⟨_, divide_once A a g x y (fun e => na (e ▸ hg)) (hx.trans hy.symm)⟩
      obtain ⟨v, hv⟩ := (ih nl x).mp rest
      exact ⟨v, by rw [factors, hv, hx]⟩
    · rintro ⟨u, rfl⟩ g hg
      rcases List.mem_cons.mp hg with eq | tail
      · exact ⟨_, by rw [eq, factors]⟩
      obtain ⟨y, hy⟩ := (ih nl (factors A l u)).mpr ⟨u,rfl⟩ g tail
      exact ⟨step A a y, by rw [commute, hy, factors]⟩
end

theorem edge_bound (a b x y : ℝ) (pa : 0 < a) (pb : 0 < b) :
    2*x*y ≤ b/a*x^2 + a/b*y^2 := by
  field_simp
  nlinarith [sq_nonneg (b*x-a*y)]

/-- Rational certificate for the norm comparison in Short. -/
theorem small_path (x1 x2 x3 x4 x5 x6 y1 y2 y3 y4 y5 y6 : ℝ)
   (px : x1^2+x2^2+x3^2+x4^2+x5^2+x6^2=1)
   (py : y1^2+y2^2+y3^2+y4^2+y5^2+y6^2=1)
   (vis : 0.9 ≤ x1*y1+x2*y2+x3*y3+x4*y4+x5*y5+x6*y6)
   (shift : 0.99803 ≤ 0+x2*y1+x3*y2+x4*y3+x5*y4+x6*y5) : False := by
  have e11 := edge_bound 3170636 28168690 x1 y1 (by norm_num) (by norm_num)
  norm_num at e11
  have e22 := edge_bound 30885839 49047634 x2 y2 (by norm_num) (by norm_num)
  norm_num at e22
  have e21 := edge_bound 30885839 28168690 x2 y1 (by norm_num) (by norm_num)
  norm_num at e21
  have e33 := edge_bound 50608128 57233591 x3 y3 (by norm_num) (by norm_num)
  norm_num at e33
  have e32 := edge_bound 50608128 49047634 x3 y2 (by norm_num) (by norm_num)
  norm_num at e32
  have e44 := edge_bound 57233591 50608128 x4 y4 (by norm_num) (by norm_num)
  norm_num at e44
  have e43 := edge_bound 57233591 57233591 x4 y3 (by norm_num) (by norm_num)
  norm_num at e43
  have e55 := edge_bound 49047634 30885839 x5 y5 (by norm_num) (by norm_num)
  norm_num at e55
  have e54 := edge_bound 49047634 50608128 x5 y4 (by norm_num) (by norm_num)
  norm_num at e54
  have e66 := edge_bound 28168690 3170636 x6 y6 (by norm_num) (by norm_num)
  norm_num at e66
  have e65 := edge_bound 28168690 30885839 x6 y5 (by norm_num) (by norm_num)
  norm_num at e65
  linarith [sq_nonneg x1,sq_nonneg y1,sq_nonneg x2,sq_nonneg y2,sq_nonneg x3,sq_nonneg y3,sq_nonneg x4,sq_nonneg y4,sq_nonneg x5,sq_nonneg y5,sq_nonneg x6,sq_nonneg y6]

theorem sparse_loss (t L ε : ℝ)
    (small : ε ≤ 0.0000005) (tv : t^2 ≤ (5+(13/8)^2)*ε)
    (good : 1-t ≤ L) : 0.99803 ≤ L := by
  nlinarith

/-- Subtract moving endpoint terms before interpreting an action slope. -/
theorem internal_slope (gain k W U Q Z h e : ℝ)
    (p : 0 < k) (shape : W=k*gain*U)
    (onShell : e=-Q/k)
    (vary : e= -U/2-Z/k+h) :
    W = 2*gain*(Q-Z+k*h) := by
  have a : k*e = -Q := by rw [onShell]; field_simp
  have b : k*e = -k*U/2-Z+k*h := by rw [vary]; field_simp
  linear_combination shape - 2*gain*a + 2*gain*b

theorem slope_at_rest (g K U W phi q p x y : ℝ)
    (shape : W=K*g*U) (vary : 2*phi= -U+x*p-q*y)
    (rq : q=0) (rp : p=0) : W= -2*K*g*phi := by
  rw [rq, rp, mul_zero, zero_mul, add_zero, sub_zero] at vary
  linear_combination shape + K*g*vary

theorem signed_slope (k g plus minus a b : ℝ)
    (one : plus= -2*k*g*a) (two : minus= -2*k*g*b) :
    (plus-minus)/2= -2*k*g*((a-b)/2) := by
  rw [one,two]
  ring

theorem total_action (Q Ω u s k A y P D F : ℝ)
    (pk : 0 < k) (constraint : 2*Q*Ω-u=k*(A*y+P)+2*A*s)
    (area : u=2*k*(D-F+P/2)) :
    (-Q*Ω+A*s)/k+A*y/2-D+F= -u/k := by
  field_simp
  linarith

theorem time_budget (T S P χ : ℝ) (work : T=S-P)
    (pos : 0 ≤ S) (cb : S ≤ χ*P) (short : χ < 1) (paid : 0 < P) :
    -P ≤ T ∧ T < 0 := by
  constructor
  · linarith
  · nlinarith

theorem clock_remembers (gain P c d e t : ℝ)
    (paid : 0 < P)
    (bound : (2*c-2*d*t-e*t^2)*P ≤ gain)
    (fast : 0 < 2*c-2*d*t-e*t^2) :
    0 < gain := lt_of_lt_of_le (mul_pos fast paid) bound

theorem no_double_reset (N F G : ℝ)
    (loss : 0 < F)
    (spent : F ≤ N-G)
    (reset : G=N) : False := by linarith

/-- Independent restricted modes give the endpoint rank argument. -/
theorem isolated_mode {ι X : Type*} [AddCommGroup X] [Module ℝ X]
    (s : Finset ι) (i : ι) (hi : i ∈ s) (w : ι → X)
    (P : X →ₗ[ℝ] X) (c : ℝ) (hc : c ≠ 0)
    (kill : ∀ j ∈ s, j ≠ i → P (w j)=0)
    (keep : P (w i)=c • w i) (dep : ∑ j ∈ s, w j=0) : w i=0 := by
  have h : ∑ j ∈ s, P (w j)=0 := by rw [← map_sum, dep, map_zero]
  rw [Finset.sum_eq_single_of_mem i hi kill, keep] at h
  exact (smul_eq_zero.mp h).resolve_left hc

/-- The source action can be recovered only with endpoint data. -/
theorem slope_residual (d u p q v w : ℝ)
    (pair : 2*d= -u+v*p-q*w) :
    2*d= -u ↔ v*p=q*w := by constructor <;> intro <;> linarith

theorem focus_sum {ι : Type*} (s : Finset ι) (d N : ι → ℝ) (k C L : ℝ)
    (p : 0 < k) (nn : 0 ≤ C)
    (each : ∀ i ∈ s, 2*k*|d i| ≤ C*N i)
    (cap : ∑ i ∈ s, N i ≤ L) :
    ∑ i ∈ s, |d i| ≤ C*L/(2*k) := by
  apply (le_div_iff₀ (by positivity : 0 < 2*k)).mpr
  rw [mul_comm, Finset.mul_sum]
  apply le_trans (Finset.sum_le_sum each)
  rw [← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left cap nn

end

#print axioms one_root
#print axioms gap_sum
#print axioms one_scale
#print axioms recover_fraction
#print axioms full_function
#print axioms shear_balance
#print axioms unforced_ratio
#print axioms read_order
#print axioms bounded_inference
#print axioms commute
#print axioms divide_once
#print axioms common_return
#print axioms edge_bound
#print axioms small_path
#print axioms sparse_loss
#print axioms internal_slope
#print axioms slope_at_rest
#print axioms signed_slope
#print axioms total_action
#print axioms time_budget
#print axioms clock_remembers
#print axioms no_double_reset
#print axioms isolated_mode
#print axioms slope_residual
#print axioms focus_sum
end Record244
