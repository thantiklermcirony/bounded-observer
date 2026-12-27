import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
open Matrix
namespace Record272
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000


open Finset
variable {E : Type*} [Ring E] [Algebra ℝ E]

theorem chronological_cancellation (X Y : E) (f : ℝ)
    (h : X * Y + Y * X = f • (1:E) + f • (1:E))
    (L : E →ₗ[ℝ] ℝ) (w : L 1 ≠ 0) :
    (L (X*Y) / L 1 + L (Y*X) / L 1) / 2 = f := by
  have t := congrArg L h
  simp only [map_add, map_smul, smul_eq_mul] at t
  field_simp
  linarith

theorem mixed_product (X Y : E) (x : X*X=1) (y : Y*Y=1) (f : ℝ)
    (h : X * Y + Y * X = f • (1:E) + f • (1:E)) :
    (X+Y)*(X+Y) = (1:E)+1 + (f • (1:E) + f • (1:E)) ∧
    (X-Y)*(X-Y) = (1:E)+1 - (f • (1:E) + f • (1:E)) := by
  rw [← h]
  constructor
  · rw [add_mul,mul_add,mul_add,x,y]
    abel
  · rw [sub_mul,mul_sub,mul_sub,x,y]
    abel

theorem survival_ratio {a b c : ℝ} (w : a+b ≠ 0) (h : a ≠ 0) :
    (c/(a+b))/(2*((a/2)/(a+b))) = c/a := by
  field_simp

theorem even_response {w f t : ℝ} (h : w ≠ 0) :
    ((f*w+t)/w + (f*w-t)/w)/2=f := by field_simp; ring

theorem error_average {a b x y e f : ℝ} (ha : |a-x| ≤ e) (hb : |b-y| ≤ f) :
    |(a+b)/2-(x+y)/2| ≤ (e+f)/2 := by
  rw [abs_le] at *
  constructor <;> linarith

/-- Remove a mode from the sequence by taking its shifted difference. -/
def Modes : List ℂ → (ℤ → ℂ) → Prop
  | [], s => ∀ i, s i = 0
  | z :: tail, s => Modes tail (fun i => s (i+1) - z * s i)

theorem preceding_zero (zs : List ℂ) (hz : ∀ z ∈ zs, z ≠ 0) (s : ℤ → ℂ)
    (hs : Modes zs s) (i : ℤ)
    (h : ∀ j : ℕ, j < zs.length → s (i+j) = 0) : s (i-1) = 0 := by
  induction zs generalizing s with
  | nil => exact hs _
  | cons z zs ih =>
    have z0 := hz z (by simp)
    have zt : ∀ x ∈ zs, x ≠ 0 := fun x hx => hz x (List.mem_cons_of_mem _ hx)
    have hc : ∀ j : ℕ, j < zs.length → s (i+j+1)-z*s (i+j)=0 := by
      intro j hj
      have h1 := h (j+1) (by simp [hj])
      rw [Nat.cast_add, Nat.cast_one, ← add_assoc] at h1
      rw [h1,h j (by simp; omega),mul_zero,sub_zero]
    have a := ih zt (fun k => s (k+1)-z*s k) hs hc
    have b := h 0 (by simp)
    simp only [Nat.cast_zero,add_zero] at b
    rw [sub_add_cancel, b, zero_sub, neg_eq_zero] at a
    exact (mul_eq_zero.mp a).resolve_left z0

theorem backward_unique (zs : List ℂ) (hz : ∀ z ∈ zs, z ≠ 0) (s : ℤ → ℂ)
    (hs : Modes zs s) (h : ∀ j : ℕ, j < zs.length → s j = 0) (k : ℕ) :
    s (-(k:ℤ)) = 0 := by
  have a : ∀ m : ℕ, ∀ j : ℕ, j < zs.length → s (-(m:ℤ)+j) = 0 := by
    intro m
    induction m with
    | zero => simpa using h
    | succ m ih =>
      intro j hj
      cases j with
      | zero =>
        convert preceding_zero zs hz s hs (-(m:ℤ)) ih using 2
        omega
      | succ j =>
        rw [show -((↑(m+1)):ℤ)+↑(j+1) = -(m:ℤ)+↑j by omega]
        exact ih j (by omega)
  cases k with
  | zero =>
    by_cases he : zs.length = 0
    · have w := preceding_zero zs hz s hs 1 (by intro j hj; omega)
      simpa using w
    · simpa using h 0 (by omega)
  | succ k =>
    rw [show -((↑(k+1)):ℤ)= -(k:ℤ)-1 by omega]
    exact preceding_zero zs hz s hs _ (a k)

theorem one_invisible_end {x y : ℝ} :
    (x^2)^2+x^2*y^2=x^2*(x^2+y^2) := by ring

theorem third_link {a b c : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    (a^2*(a^2+b^2)^2 + a^2*b^2*c^2 - a^2*(a^2+b^2)^2)/(a^2*b^2)=c^2 := by
  field_simp
  ring

def signal : List (ℂ × ℂ) → ℤ → ℂ
  | [], _ => 0
  | (z,c)::tail, j => c*z^j + signal tail j

def shifted (x : ℂ) (l : List (ℂ × ℂ)) : List (ℂ × ℂ) :=
  l.map fun z => (z.1,z.2*(z.1-x))

theorem shifted_signal (x : ℂ) (l : List (ℂ × ℂ)) (hn : ∀ y ∈ l, y.1 ≠ 0) (k : ℤ) :
    signal (shifted x l) k = signal l (k+1) - x*signal l k := by
  induction l with
  | nil => simp [shifted,signal]
  | cons z l ih =>
    have nz := hn z (by simp)
    have n : ∀ y ∈ l, y.1 ≠ 0 := fun y hy => hn y (List.mem_cons_of_mem _ hy)
    rw [show shifted x (z::l) = (z.1,z.2*(z.1-x)) :: shifted x l by rfl]
    rcases z with ⟨a,c⟩
    simp only [signal,ih n,zpow_add₀ (show a ≠ 0 from nz),zpow_one]
    ring

theorem signal_modes (l : List (ℂ × ℂ)) (hn : ∀ y ∈ l, y.1 ≠ 0) :
    Modes (l.map Prod.fst) (signal l) := by
  suffices h : ∀ n : ℕ, ∀ s : List (ℂ × ℂ), s.length = n →
      (∀ y ∈ s, y.1 ≠ 0) → Modes (s.map Prod.fst) (signal s) from
    h l.length l rfl hn
  intro n
  induction n with
  | zero =>
    intro s hs _
    have e : s=[] := List.length_eq_zero_iff.mp hs
    simp only [e,List.map_nil,Modes,signal,implies_true]
  | succ n ih =>
    intro s hs h
    cases s with
    | nil => simp at hs
    | cons z l =>
      have t := ih (shifted z.1 l) (by simpa [shifted] using hs) (by
        intro y hy
        obtain ⟨v,hv,rfl⟩ := List.mem_map.mp hy
        exact h v (List.mem_cons_of_mem _ hv))
      have q : (shifted z.1 l).map Prod.fst = l.map Prod.fst := by simp [shifted, Function.comp_def]
      rw [q] at t
      rw [List.map_cons,Modes]
      have eq : (fun i => signal (z::l) (i+1) - z.1 * signal (z::l) i) =
          signal (shifted z.1 l) := by
        funext i
        rw [← shifted_signal z.1 (z::l) h]
        rcases z with ⟨a,b⟩
        simp [shifted,signal]
      rw [eq]
      exact t

theorem finite_modes_identifiable (l : List (ℂ × ℂ)) (hn : ∀ y ∈ l, y.1 ≠ 0)
    (h : ∀ j : ℕ, j < l.length → signal l j = 0) (k : ℕ) :
    signal l (-(k:ℤ)) = 0 := by
  apply backward_unique (l.map Prod.fst) _ _ (signal_modes l hn) _ k
  · intro z hz
    obtain ⟨v,hv,rfl⟩ := List.mem_map.mp hz
    exact hn v hv
  · simpa using h

theorem path_deep_term {p x y r : ℝ} (hp : 0 < p)
    (eq : p*x^2+r=p*y^2+r) (hx : 0 < x) (hy : 0 < y) : x=y := by
  have e := mul_left_cancel₀ hp.ne' (add_right_cancel eq)
  have k : (x-y)*(x+y)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp k).resolve_right (add_pos hx hy).ne')

theorem two_orders {a b c d f : ℝ} (h : (a+b)/2=f) (k : (c+d)/2=f) :
    ((a+d)/2+(c+b)/2)/2=f := by linarith

theorem real_residue {z : ℂ} {w : ℝ} (h : (z + star z)/2 = (w:ℂ)) :
    z.re = w := by
  have t := congrArg Complex.re ((div_eq_iff (by norm_num : (2:ℂ) ≠ 0)).mp h)
  simp at t
  linarith

theorem visible_mode {z : ℂ} {w : ℝ} (h : (z + star z)/2 = (w:ℂ)) (hw : 0 < w) :
    z ≠ 0 := by
  have t := real_residue h
  intro k
  rw [k,Complex.zero_re] at t
  linarith

end

#print axioms chronological_cancellation
#print axioms mixed_product
#print axioms survival_ratio
#print axioms even_response
#print axioms error_average
#print axioms preceding_zero
#print axioms backward_unique
#print axioms one_invisible_end
#print axioms third_link
#print axioms shifted_signal
#print axioms signal_modes
#print axioms finite_modes_identifiable
#print axioms path_deep_term
#print axioms two_orders
#print axioms real_residue
#print axioms visible_mode
end Record272
