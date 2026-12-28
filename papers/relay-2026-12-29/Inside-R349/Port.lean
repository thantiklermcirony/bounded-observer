import Moment
import Span

/-! One-site prediction from the common table of probabilities. -/
namespace Port349
noncomputable section
open Counts349 Moment349 Span349 Complex
open scoped ComplexConjugate

theorem expand {F : List Tag → ℂ} (hf : cuts F) (p q : List Tag) (s : Tag) :
    F (p ++ s :: q) = F (p ++ Tag.idle :: q) + (phase s - 1) * F p * F q := by
  obtain ⟨a,h⟩ := hf p q
  rw [h,h]
  simp only [amp,phase]
  ring

theorem transfer {F G : List Tag → ℂ} (hf : cuts F) (hg : cuts G)
    (eq : ∀ k, F (List.replicate k Tag.idle) = G (List.replicate k Tag.idle))
    (l : List Tag) : F l = G l := by
  suffices step : ∀ n, ∀ p : List Tag, p.length = n → F p = G p from step _ l rfl
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    suffices shift : ∀ (w : List Tag) (k : ℕ), k + w.length = n →
        F (List.replicate k Tag.idle ++ w) = G (List.replicate k Tag.idle ++ w) by
      intro w hw
      simpa using shift w 0 (by omega)
    intro w
    induction w with
    | nil => intro k _;simpa using eq k
    | cons s w h =>
      intro k hk
      rw [List.length_cons] at hk
      have e := h (k+1) (by omega)
      rw [List.replicate_add, List.replicate_one, List.append_assoc, List.singleton_append] at e
      rw [expand hf,expand hg,e,ih k (by omega) _ (List.length_replicate ..),
        ih w.length (by omega) _ rfl]

variable {E M : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup M] [InnerProductSpace ℂ M]

def probe (v : E) : E →ₗ[ℂ] ℂ where
  toFun x := inner ℂ v x
  map_add' _ _ := inner_add_right _ _ _
  map_smul' _ _ := inner_smul_right _ _ _

def table (U : E →ₗ[ℂ] E) (v : E) := reading U v (probe v)

theorem idle_run (U : E →ₗ[ℂ] E) (v : E) (k : ℕ) :
    run U v (probe v) (List.replicate k Tag.idle) v = orbit U v (k+1) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [List.replicate_add, List.replicate_one, split, ih]
    simp [plate,phase,run,orbit]

theorem first (U : E →ₗ[ℂ] E) (v : E) (k : ℕ) :
    table U v (List.replicate k Tag.idle) = gram U v 0 (k+1) := by
  unfold table reading
  rw [idle_run]
  rfl

theorem scale (U : E →ₗ[ℂ] E) (v : E) (z : ℂ) (p : List Tag) (x : E) :
    run (z • U) v (probe v) p x = z^(p.length+1) • run U v (probe v) p x := by
  induction p generalizing x with
  | nil => simp [run]
  | cons s p ih =>
    simp only [run,LinearMap.comp_apply,LinearMap.smul_apply,map_smul,ih,smul_smul,List.length_cons]
    rw [pow_succ _ (p.length+1) ]

theorem scaled (U : E →ₗ[ℂ] E) (v : E) (z : ℂ) (p : List Tag) :
    table (z • U) v p = z^(p.length+1) * table U v p := by
  unfold table reading
  rw [scale,map_smul,smul_eq_mul]

/-- Two isometric models of any dimensions with the same exact three-setting
    probabilities through max(n,n(n−1)) ticks, and a dependence at n in the
    first model, give identical probabilities for every subsequent program. -/
theorem predict (U : E →ₗ[ℂ] E) (v : E) (V : M →ₗ[ℂ] M) (w : M)
    (hu : ∀ a b, inner ℂ (U a) (U b) = inner ℂ a b)
    (hv : ∀ a b, inner ℂ (V a) (V b) = inner ℂ a b)
    (norms : inner ℂ v v = inner ℂ w w)
    {n H : ℕ} (dep : orbit U v n ∈ prior U v n)
    (hn : n ≤ H+1) (hq : n*(n-1) ≤ H+1)
    (data : same (table U v) (table V w) H) :
    ∃ z : ℂ, ‖z‖ = 1 ∧
      (∀ i j, gram U v i j = gram (z • V) w i j) ∧
      (∀ p, table U v p = z^(p.length+1) * table V w p) ∧
      (∀ p, count (table U v p) = count (table V w p)) := by
  have cf : cuts (table U v) := cuts_reading _ _ _
  have cg : cuts (table V w) := cuts_reading _ _ _
  obtain ⟨z,hz,he⟩ := common_phase cf cg data hn hq
  have unit : conj z * z = 1 := by rw [Complex.conj_mul',hz];norm_num
  have iso (a b : M) : inner ℂ ((z • V) a) ((z • V) b) = inner ℂ a b := by
    rw [LinearMap.smul_apply,LinearMap.smul_apply, inner_smul_left, inner_smul_right,hv,
        ← mul_assoc,unit,one_mul]
  have prefix_eq (j : ℕ) (hj : j ≤ n) : gram U v 0 j = gram (z • V) w 0 j := by
    cases j with
    | zero => exact norms
    | succ j =>
      rw [← first,← first,scaled,List.length_replicate]
      exact he (j+1) (by omega) hj
  have eq := moments U v (z • V) w hu iso dep prefix_eq
  have h (p : List Tag) : table U v p = z^(p.length+1) * table V w p := by
    rw [← scaled]
    have cc : cuts (table (z • V) w) := cuts_reading _ _ _
    apply transfer cf cc
    intro k
    rw [first,first,eq]
  refine ⟨z,hz,eq,h,?_⟩
  intro p
  have id : count (z^(p.length+1)) = 1 := by
    rw [count,map_pow,← mul_pow,mul_comm z,unit,one_pow]
  rw [h,count_mul,id,one_mul]

end
end Port349
#print axioms Port349.expand
#print axioms Port349.transfer
#print axioms Port349.idle_run
#print axioms Port349.first
#print axioms Port349.scale
#print axioms Port349.scaled
#print axioms Port349.predict
