import Mathlib
noncomputable section
namespace Access

variable {I Ω : Type*} (z : I → Ω → ℝ) (W : I → Prop)

def word (l : List I) : Ω → ℝ := (l.map z).prod

theorem append (l k : List I) : word z (l++k) = word z l * word z k := by
  simp [word]

def basis (t : ℕ) : Set (Ω → ℝ) :=
  {v | ∃ l : List I, l.length ≤ t ∧ (∀ i ∈ l, W i) ∧ word z l = v}

def band (t : ℕ) := Submodule.span ℝ (basis z W t)

theorem mono {t u : ℕ} (h : t ≤ u) : band z W t ≤ band z W u := by
  apply Submodule.span_mono
  rintro v ⟨l,a,b,rfl⟩
  exact ⟨l,a.trans h,b,rfl⟩

theorem term {t : ℕ} (l : List I) (a : l.length ≤ t) (f : ∀ i ∈ l, W i) :
    word z l ∈ band z W t :=
  Submodule.subset_span (show word z l ∈ basis z W t from ⟨l,a,f,rfl⟩)

theorem product {t u : ℕ} {f g : Ω → ℝ} (a : f ∈ band z W t) (b : g ∈ band z W u) :
    f*g ∈ band z W (t+u) := by
  unfold band at a b
  induction a using Submodule.span_induction with
  | mem x hx =>
      rcases hx with ⟨l,h1,h2,rfl⟩
      induction b using Submodule.span_induction with
      | mem y hy =>
          rcases hy with ⟨k,r1,r2,rfl⟩
          rw [← append]
          exact term z W _ (by rw [List.length_append]; omega)
            (fun i h => (List.mem_append.mp h).elim (h2 i) (r2 i))
      | zero => simp
      | add x y _ _ ih jk => rw [mul_add]; exact Submodule.add_mem _ ih jk
      | smul c x _ ih => rw [mul_smul_comm]; exact Submodule.smul_mem _ c ih
  | zero => simp
  | add x y _ _ ih jk => rw [add_mul]; exact Submodule.add_mem _ ih jk
  | smul c x _ ih => rw [smul_mul_assoc]; exact Submodule.smul_mem _ c ih

theorem read {t : ℕ} {f : Ω → ℝ} (a : f ∈ band z W t) (i : I) (hi : W i) :
    f * z i ∈ band z W (t+1) := by
  have e := term z W (t:=1) [i] (by simp) (by simpa)
  simp [word] at e
  exact product z W a e

def Silent (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (t : ℕ) :=
  ∀ f ∈ band z W t, D (f*f) = 0

def Agree (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (n : ℕ) :=
  ∀ l : List I, l.length ≤ n → (∀ i ∈ l, W i) → D (word z l) = 0

theorem criterion (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (t : ℕ) :
    Silent z W D t ↔ Agree z W D (2*t) := by
  constructor
  · intro none l h allowed
    let a := l.take t
    let b := l.drop t
    have x := term z W (t:=t) a (by simp [a])
      (fun i hi => allowed i (List.mem_of_mem_take hi))
    have y := term z W (t:=t) b (by simp [b]; omega)
      (fun i hi => allowed i (List.mem_of_mem_drop hi))
    have u := none _ (Submodule.add_mem _ x y)
    rw [add_mul,mul_add,mul_add,mul_comm (word z b) (word z a),map_add,map_add,map_add,
        none _ x,none _ y,← append,show a++b=l by simp [a,b]] at u
    linarith
  · intro agree f hf
    have hn : band z W (2*t) ≤ D.ker := by
      apply Submodule.span_le.mpr
      rintro v ⟨l,a,b,rfl⟩
      exact agree l a b
    exact hn (by rw [two_mul]; exact product z W hf hf)

theorem family {J : Type*} (windows : J → I → Prop)
    (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (t : ℕ) :
    (∀ q, Silent z (windows q) D t) ↔
      ∀ l : List I, l.length ≤ 2*t → (∃ q, ∀ i ∈ l, windows q i) → D (word z l)=0 := by
  simp_rw [criterion]
  constructor
  · rintro h l le ⟨q,ok⟩; exact h q l le ok
  · intro h q l le ok; exact h l le ⟨q,ok⟩

end Access

#print axioms Access.append
#print axioms Access.mono
#print axioms Access.term
#print axioms Access.product
#print axioms Access.read
#print axioms Access.criterion
#print axioms Access.family
