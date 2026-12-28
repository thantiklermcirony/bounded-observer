import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! R349. From counts with three local phase settings to coherent overlaps.
    A list of n settings means n+1 uses. The first element is earliest.
    We allow arbitrary complex linear systems with one input and readout.
    The dynamics need not be normal or invertible for this step. -/

namespace Counts349
noncomputable section
open Complex
open scoped ComplexConjugate

inductive Tag where
  | idle | flip | quarter
  deriving DecidableEq

open Tag

def phase : Tag → ℂ
  | idle => 1
  | Tag.flip => -1
  | quarter => I

def amp (a b : ℂ) (s : Tag) := a + phase s * b
def count (x : ℂ) := x * conj x

theorem count_zero {x : ℂ} : count x = 0 ↔ x = 0 := by
  simp [count]

theorem count_mul (x y : ℂ) : count (x*y) = count x * count y := by
  simp only [count,map_mul]
  ring

theorem recover (a b : ℂ) :
    count (amp a b idle) - count (amp a b flip) +
    I * (count (amp a b idle) + count (amp a b flip) - 2 * count (amp a b quarter)) =
    4 * (b * conj a) := by
  simp only [count,amp,phase,map_add,map_mul,map_one,map_neg,conj_I]
  ring_nf
  simp only [show I^3 = -I by rw [pow_succ,I_sq, neg_one_mul], I_sq]
  ring

theorem line_pair {a b c d : ℂ}
    (h : ∀ s, count (amp a b s) = count (amp c d s))
    (hb : count b = count d) (s t : Tag) :
    amp a b s * conj (amp a b t) = amp c d s * conj (amp c d t) := by
  have hc := recover a b
  rw [h,h,h,recover] at hc
  have x : b * conj a = d * conj c := mul_left_cancel₀ (by norm_num : (4:ℂ) ≠ 0) hc.symm
  have y : a * conj b = c * conj d := by
    have u := congrArg (fun z => conj z) x
    simpa only [map_mul,starRingEnd_self_apply,mul_comm] using u
  have z := h idle
  simp only [amp,phase,one_mul,count,map_add] at z
  unfold count at hb
  have aa : a * conj a = c * conj c := by
    linear_combination z - x - y - hb
  simp only [amp,map_add,map_mul]
  linear_combination aa + phase s * x + conj (phase t) * y + phase s * conj (phase t) * hb

theorem common_tag {a b c d : ℂ} {s t : Tag}
    (hs : amp a b s ≠ 0) (ht : amp c d t ≠ 0) :
    ∃ u, amp a b u ≠ 0 ∧ amp c d u ≠ 0 := by
  have inject : Function.Injective phase := by
    intro x y eq
    have u := congrArg Complex.re eq
    cases x <;> cases y <;> first | rfl | norm_num [phase] at u
  have atMost {p q : ℂ} {z : Tag} (h : amp p q z ≠ 0) {x y : Tag}
      (hne : x ≠ y) (hx : amp p q x = 0) : amp p q y ≠ 0 := by
    intro hy
    unfold amp at hx hy h
    have eq : phase x * q = phase y * q := add_left_cancel (hx.trans hy.symm)
    by_cases hq : q = 0
    · rw [hq,mul_zero,add_zero] at h hx
      exact h hx
    · exact hne (inject (mul_right_cancel₀ hq eq))
  by_cases x : amp a b idle = 0
  · by_cases y : amp c d flip = 0
    · exact ⟨quarter,atMost hs (by decide) x,atMost ht (by decide) y⟩
    · exact ⟨flip,atMost hs (by decide) x,y⟩
  by_cases y : amp c d idle = 0
  · by_cases z : amp a b flip = 0
    · exact ⟨quarter,atMost hs (by decide) z,atMost ht (by decide) y⟩
    · exact ⟨flip,z,atMost ht (by decide) y⟩
  exact ⟨idle,x,y⟩

theorem join_pair {a b c x y z : ℂ} (p : a * conj b = x * conj y)
    (q : b * conj c = y * conj z) (ne : b ≠ 0) (eq : count b = count y) :
    a * conj c = x * conj z := by
  apply mul_right_cancel₀ (show count b ≠ 0 from mt count_zero.mp ne)
  calc
    _ = (a * conj b) * (b * conj c) := by unfold count; ring
    _ = (x * conj z) * count y := by rw [p,q]; unfold count; ring
    _ = _ := by rw [eq]

def cuts (F : List Tag → ℂ) : Prop :=
  ∀ p q : List Tag, ∃ a, ∀ s, F (p ++ s :: q) = amp a (F p * F q) s
def same (F G : List Tag → ℂ) (n : ℕ) : Prop :=
  ∀ w : List Tag, w.length ≤ n → count (F w) = count (G w)

variable {F G : List Tag → ℂ} {n : ℕ}

theorem edge (hf : cuts F) (hg : cuts G) (data : same F G n)
    (p q : List Tag) (s t : Tag) (hn : p.length + (q.length+1) ≤ n) :
    F (p ++ s :: q) * conj (F (p ++ t :: q)) =
    G (p ++ s :: q) * conj (G (p ++ t :: q)) := by
  obtain ⟨a,ha⟩ := hf p q
  obtain ⟨b,hb⟩ := hg p q
  rw [ha,ha,hb,hb]
  apply line_pair
  · intro u
    rw [← ha,← hb]
    exact data _ (by simpa using hn)
  · rw [count_mul,count_mul,data p (by omega), data q (by omega)]

theorem connected (hf : cuts F) (hg : cuts G) (data : same F G n)
    (p l r : List Tag) (he : l.length = r.length) (hn : p.length + l.length ≤ n) :
    F (p ++ l) * conj (F (p ++ r)) = G (p ++ l) * conj (G (p ++ r)) := by
  induction l generalizing p r with
  | nil =>
      have h : r = [] := List.length_eq_zero_iff.mp he.symm
      subst r
      exact data _ (by simpa using hn)
  | cons s l ih =>
      cases r with
      | nil => simp at he
      | cons t r =>
        simp only [List.length_cons,Nat.succ.injEq] at hn he
        by_cases h1 : F (p ++ s :: l) = 0
        · have hz := data (p ++ s :: l) (by simpa using hn)
          rw [h1,count_zero.mpr rfl] at hz
          rw [h1,count_zero.mp hz.symm,zero_mul,zero_mul]
        by_cases h2 : F (p ++ t :: r) = 0
        · have hz := data (p ++ t :: r) (by simp; omega)
          rw [h2,count_zero.mpr rfl] at hz
          rw [h2,count_zero.mp hz.symm,map_zero,mul_zero,mul_zero]
        obtain ⟨a,ha⟩ := hf p l
        obtain ⟨b,hb⟩ := hf p r
        rw [ha] at h1
        rw [hb] at h2
        obtain ⟨u,hu,ju⟩ := common_tag h1 h2
        rw [← ha] at hu
        rw [← hb] at ju
        have m := ih (p ++ [u]) r he (by simp; omega)
        simp only [List.append_assoc,List.singleton_append] at m
        have e1 := edge hf hg data p l s u hn
        have e2 := edge hf hg data p r u t (by omega)
        exact join_pair (join_pair e1 m hu (data _ (by simpa using hn)))
          e2 ju (data _ (by simp; omega))

variable {E M : Type*} [AddCommGroup E] [Module ℂ E] [AddCommGroup M] [Module ℂ M]

def plate (v : E) (ℓ : E →ₗ[ℂ] ℂ) (s : Tag) : E →ₗ[ℂ] E :=
  LinearMap.id + (phase s - 1) • (ℓ.smulRight v)

def run (U : E →ₗ[ℂ] E) (v : E) (ℓ : E →ₗ[ℂ] ℂ) : List Tag → E →ₗ[ℂ] E
  | [] => U
  | s :: q => (run U v ℓ q).comp ((plate v ℓ s).comp U)

def reading (U : E →ₗ[ℂ] E) (v : E) (ℓ : E →ₗ[ℂ] ℂ) (p : List Tag) :=
  ℓ (run U v ℓ p v)

theorem split (U : E →ₗ[ℂ] E) (v : E) (ℓ : E →ₗ[ℂ] ℂ)
    (p q : List Tag) (s : Tag) (x : E) :
    run U v ℓ (p ++ s :: q) x = run U v ℓ q (plate v ℓ s (run U v ℓ p x)) := by
  induction p generalizing x with
  | nil => rfl
  | cons t p ih => exact ih _

theorem cuts_reading (U : E →ₗ[ℂ] E) (v : E) (ℓ : E →ₗ[ℂ] ℂ) :
    cuts (reading U v ℓ) := by
  intro p q
  refine ⟨ℓ (run U v ℓ q (run U v ℓ p v)) - reading U v ℓ p * reading U v ℓ q, ?_⟩
  intro s
  unfold reading amp
  rw [split]
  simp only [plate, LinearMap.add_apply, LinearMap.id_apply, LinearMap.smul_apply,
    LinearMap.smulRight_apply, map_add, map_smul, smul_eq_mul]
  ring

theorem counts_determine_overlaps (U : E →ₗ[ℂ] E) (v : E) (ℓ : E →ₗ[ℂ] ℂ)
    (V : M →ₗ[ℂ] M) (w : M) (m : M →ₗ[ℂ] ℂ)
    (data : same (reading U v ℓ) (reading V w m) n)
    (p q : List Tag) (he : p.length = q.length) (hn : p.length ≤ n) :
    reading U v ℓ p * conj (reading U v ℓ q) =
    reading V w m p * conj (reading V w m q) :=
  connected (cuts_reading U v ℓ) (cuts_reading V w m) data [] p q he (by simpa using hn)

end
end Counts349
#print axioms Counts349.count_zero
#print axioms Counts349.count_mul
#print axioms Counts349.recover
#print axioms Counts349.line_pair
#print axioms Counts349.common_tag
#print axioms Counts349.join_pair
#print axioms Counts349.edge
#print axioms Counts349.connected
#print axioms Counts349.split
#print axioms Counts349.cuts_reading
#print axioms Counts349.counts_determine_overlaps
