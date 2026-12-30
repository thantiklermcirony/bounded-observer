import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Prod
import Mathlib.LinearAlgebra.Span.Basic

/-!
Stationary records and predictive uniqueness. A list is chronological,
with earliest letter first. Each letter acts by the same linear map
whenever it occurs. The idle letter fixes the start vector. No other
isometry or inversion hypothesis is needed. Gram equality is exact.
-/

namespace Stop347
noncomputable section

variable {σ : Type*}

section Forward

variable {A : Type*} [AddCommGroup A] [Module ℂ A]
  (V : σ → A →ₗ[ℂ] A) (v : A)

def word (l : List σ) : A := l.foldl (fun z s => V s z) v

def reach (n : ℕ) : Submodule ℂ A :=
  Submodule.span ℂ {x | ∃ l : List σ, l.length = n ∧ word V v l = x}

theorem append (l : List σ) (s : σ) : word V v (l ++ [s]) = V s (word V v l) := by
  simp only [word, List.foldl_append, List.foldl_cons, List.foldl_nil]

theorem occurs (l : List σ) : word V v l ∈ reach V v l.length :=
  Submodule.subset_span ⟨l,rfl,rfl⟩

theorem advance (s : σ) (n : ℕ) {x : A} (hx : x ∈ reach V v n) :
    V s x ∈ reach V v (n+1) := by
  have h : reach V v n ≤ (reach V v (n+1)).comap (V s) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨l,rfl,rfl⟩
    exact Submodule.subset_span ⟨l ++ [s], by simp, append V v l s⟩
  exact h hx

variable {idle : σ} (hi : V idle v = v)
include hi

theorem padding (l : List σ) : word V v (idle :: l) = word V v l := by
  simp only [word, List.foldl_cons, hi]

theorem nested : Monotone (reach V v) := by
  apply monotone_nat_of_le_succ
  intro n
  apply Submodule.span_le.mpr
  rintro _ ⟨l,rfl,rfl⟩
  exact Submodule.subset_span ⟨idle :: l, rfl, padding V v hi l⟩

theorem through (n : ℕ) :
    reach V v n = Submodule.span ℂ {x | ∃ l : List σ, l.length ≤ n ∧ word V v l = x} := by
  apply le_antisymm
  · apply Submodule.span_mono
    rintro _ ⟨l,rfl,rfl⟩
    exact ⟨l,le_rfl,rfl⟩
  · apply Submodule.span_le.mpr
    rintro _ ⟨l,hl,rfl⟩
    exact nested V v hi hl (occurs V v l)

theorem all_words {n : ℕ} (flat : reach V v n = reach V v (n+1))
    (l : List σ) : word V v l ∈ reach V v n := by
  induction l using List.reverseRecOn with
  | nil => exact nested V v hi (Nat.zero_le n) (occurs V v [])
  | append_singleton l s ih =>
    rw [append, flat]
    exact advance V v s n ih

theorem stable {n : ℕ} (flat : reach V v n = reach V v (n+1))
    {m : ℕ} (hm : n ≤ m) : reach V v n = reach V v m := by
  apply le_antisymm (nested V v hi hm)
  apply Submodule.span_le.mpr
  rintro _ ⟨l,_,rfl⟩
  exact all_words V v hi flat l

theorem plateau [FiniteDimensional ℂ A] {n : ℕ}
    (hd : Module.finrank ℂ (reach V v n) = Module.finrank ℂ (reach V v (n+1))) :
    reach V v n = reach V v (n+1) :=
  Submodule.eq_of_le_of_finrank_eq (nested V v hi (Nat.le_succ n)) hd

end Forward

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F]
  (V : σ → E →ₗ[ℂ] E) (v : E) (W : σ → F →ₗ[ℂ] F) (w : F)

def sameGram (n : ℕ) : Prop :=
  ∀ l r : List σ, l.length = n → r.length = n →
  inner ℂ (word V v l) (word V v r) = inner ℂ (word W w l) (word W w r)

def both (s : σ) : E × F →ₗ[ℂ] E × F := (V s).prodMap (W s)

abbrev joint (n : ℕ) := reach (both V W) (v,w) n

theorem coupled (l : List σ) :
    word (both V W) (v,w) l = (word V v l, word W w l) := by
  induction l using List.reverseRecOn with
  | nil => rfl
  | append_singleton l s ih => rw [append, append, append, ih]; rfl

theorem first_image (n : ℕ) :
    (joint V v W w n).map (LinearMap.fst ℂ E F) = reach V v n := by
  unfold joint reach
  rw [Submodule.map_span]
  congr 1
  ext x
  constructor
  · rintro ⟨_,⟨l,hl,rfl⟩,rfl⟩
    exact ⟨l,hl, by rw [coupled]; rfl⟩
  · rintro ⟨l,hl,rfl⟩
    exact ⟨_,⟨l,hl,rfl⟩,by rw [coupled]; rfl⟩

theorem gram_span {n : ℕ} (hg : sameGram V v W w n)
    {x y : E × F} (hx : x ∈ joint V v W w n) (hy : y ∈ joint V v W w n) :
    inner ℂ x.1 y.1 = inner ℂ x.2 y.2 := by
  unfold joint reach at hx hy
  induction hx, hy using Submodule.span_induction₂ with
  | mem_mem x y hx hy =>
    obtain ⟨l,hl,rfl⟩ := hx
    obtain ⟨r,hr,rfl⟩ := hy
    rw [coupled, coupled]
    exact hg l r hl hr
  | zero_left => simp
  | zero_right => simp
  | add_left x y z _ _ _ ix iy => simp only [Prod.fst_add, Prod.snd_add, inner_add_left, ix, iy]
  | add_right x y z _ _ _ iy iz => simp only [Prod.fst_add, Prod.snd_add, inner_add_right, iy, iz]
  | smul_left a x y _ _ ih => simp only [Prod.smul_fst, Prod.smul_snd, inner_smul_left, ih]
  | smul_right a x y _ _ ih => simp only [Prod.smul_fst, Prod.smul_snd, inner_smul_right, ih]

theorem unique_pair {n : ℕ} (hg : sameGram V v W w n)
    {x y : E × F} (hx : x ∈ joint V v W w n) (hy : y ∈ joint V v W w n)
    (he : x.1 = y.1) : x = y := by
  have sub := (joint V v W w n).sub_mem hx hy
  have g := gram_span V v W w hg sub sub
  rw [Prod.fst_sub, he, sub_self, inner_zero_left] at g
  exact Prod.ext he (sub_eq_zero.mp (inner_self_eq_zero.mp g.symm))

variable {idle : σ} (hi : V idle v = v) (hj : W idle w = w)
include hi hj

theorem jointly_idle : both V W idle (v,w) = (v,w) := by
  change (V idle v, W idle w) = (v,w)
  rw [hi,hj]

/-- If the first span is stationary across this step, a second model
matching this one Gram matrix cannot gain a new direction there. -/
theorem joint_plateau {n : ℕ} (flat : reach V v n = reach V v (n+1))
    (hg : sameGram V v W w (n+1)) : joint V v W w n = joint V v W w (n+1) := by
  have le : joint V v W w n ≤ joint V v W w (n+1) :=
    nested _ _ (jointly_idle V v W w hi hj) (Nat.le_succ n)
  apply le_antisymm le
  intro x hx
  have image : x.1 ∈ (joint V v W w n).map (LinearMap.fst ℂ E F) := by
    rw [first_image, flat, ← first_image V v W w]
    exact ⟨x,hx,rfl⟩
  obtain ⟨y,hy,he⟩ := image
  rw [← unique_pair V v W w hg (le hy) hx he]
  exact hy

/-- Exact equality of a single finite Gram suffices for all overlaps,
including comparisons of words of different lengths. -/
theorem predictive {n : ℕ} (flat : reach V v n = reach V v (n+1))
    (hg : sameGram V v W w (n+1)) (l r : List σ) :
    inner ℂ (word V v l) (word V v r) = inner ℂ (word W w l) (word W w r) := by
  have hidle := jointly_idle V v W w hi hj
  have hflat := joint_plateau V v W w hi hj flat hg
  have hs (x : List σ) : (word V v x, word W w x) ∈ joint V v W w (n+1) := by
    rw [← hflat, ← coupled]
    exact all_words _ _ hidle hflat x
  exact gram_span V v W w hg (hs l) (hs r)

theorem stopping_rule [FiniteDimensional ℂ E] {n : ℕ}
    (hd : Module.finrank ℂ (reach V v n) = Module.finrank ℂ (reach V v (n+1)))
    (hg : sameGram V v W w (n+1)) (l r : List σ) :
    inner ℂ (word V v l) (word V v r) = inner ℂ (word W w l) (word W w r) :=
  predictive V v W w hi hj (plateau V v hi hd) hg l r

/-- The joint span is the graph of a linear isometry into the other
model. It transports every word and intertwines all allowed actions.
No fixed choice of coordinates in either model is assumed. -/
theorem intertwiner {n : ℕ} (flat : reach V v n = reach V v (n+1))
    (hg : sameGram V v W w (n+1)) :
    ∃ T : reach V v n →ₗ[ℂ] F,
      (∀ x y, inner ℂ (T x) (T y) = inner ℂ x.val y.val) ∧
      (∀ l, T ⟨word V v l, all_words V v hi flat l⟩ = word W w l) ∧
      ∀ s (x : reach V v n) (h : V s x.val ∈ reach V v n),
        T ⟨V s x.val,h⟩ = W s (T x) := by
  have hflat := joint_plateau V v W w hi hj flat hg
  have ex (x : reach V v n) : ∃ y : F, (x.val,y) ∈ joint V v W w n := by
    have hm : x.val ∈ (joint V v W w n).map (LinearMap.fst ℂ E F) := by
      rw [first_image]
      exact x.property
    obtain ⟨⟨a,b⟩,hab,h⟩ := hm
    change a = x.val at h
    subst a
    exact ⟨b,hab⟩
  choose f hf using ex
  have eq (x : reach V v n) (y : F) (hy : (x.val,y) ∈ joint V v W w n) :
      f x = y := by
    exact congrArg Prod.snd (unique_pair V v W w hg (hflat.le (hf x)) (hflat.le hy) rfl)
  let T : reach V v n →ₗ[ℂ] F :=
    { toFun := f
      map_add' := fun x y => eq (x+y) _ ((joint V v W w n).add_mem (hf x) (hf y))
      map_smul' := fun c x => eq (c • x) _ ((joint V v W w n).smul_mem c (hf x)) }
  refine ⟨T,?_,?_,?_⟩
  · intro x y
    exact (gram_span V v W w hg (hflat.le (hf x)) (hflat.le (hf y))).symm
  · intro l
    apply eq
    change (word V v l,word W w l) ∈ joint V v W w n
    rw [← coupled]
    exact all_words _ _ (jointly_idle V v W w hi hj) hflat l
  · intro s x hx
    apply eq
    exact hflat.ge (advance _ _ s n (hf x))

end
end Stop347

#print axioms Stop347.append
#print axioms Stop347.occurs
#print axioms Stop347.advance
#print axioms Stop347.padding
#print axioms Stop347.nested
#print axioms Stop347.through
#print axioms Stop347.all_words
#print axioms Stop347.stable
#print axioms Stop347.plateau
#print axioms Stop347.coupled
#print axioms Stop347.first_image
#print axioms Stop347.gram_span
#print axioms Stop347.unique_pair
#print axioms Stop347.jointly_idle
#print axioms Stop347.joint_plateau
#print axioms Stop347.predictive
#print axioms Stop347.stopping_rule
#print axioms Stop347.intertwiner
