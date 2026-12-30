import Return

open InsideKernel.Reconstruction Return348 Matrix

namespace Extension412
noncomputable section

variable {σ M E : Type*} [Monoid M] [StarMul M]
  [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def path (C : σ → M) (l : List σ) : M := l.foldl (fun a s => C s * a) 1

def gram (G : M → ℂ) (C : σ → M) (l r : List σ) :=
  G (star (path C l) * path C r)

variable {N : ℕ}

def left (Q : QuantumWeb M N) (C : σ → M) (s : σ) : HS N →ₗ[ℂ] HS N where
  toFun x := vector (Q.act (C s) * vector.symm x)
  map_add' a b := by simp only [map_add, mul_add]
  map_smul' z x := by simp only [map_smul, mul_smul_comm]; rfl

theorem imageLeft (Q : QuantumWeb M N) (C : σ → M) (l : List σ) :
    Stop347.word (left Q C) (seed N) l = vector (Q.act (path C l)) := by
  induction l using List.reverseRecOn with
  | nil => simp [Stop347.word,seed,path]
  | append_singleton l s ih =>
    rw [Stop347.append,ih]
    simp only [path, List.foldl_append, List.foldl_cons, List.foldl_nil,
      left, LinearMap.coe_mk, AddHom.coe_mk, LinearEquiv.symm_apply_apply, map_mul]

/-- The competing Gram realization has no dimension bound. -/
theorem propagate (Q : QuantumWeb M N) (G : M → ℂ) (pos : N ≠ 0)
    (C : σ → M) (e : σ) (he : C e = 1)
    (covers : ∀ g : M, ∃ l : List σ, path C l = g)
    (T : σ → E →ₗ[ℂ] E) (v : E) (idle : T e v = v)
    (model : ∀ l r, inner ℂ (Stop347.word T v l) (Stop347.word T v r) = gram G C l r)
    (agree : ∀ l r : List σ, l.length = r.length → l.length ≤ N*N →
      gram (fun g => (Q.act g).trace) C l r = gram G C l r) :
    ∀ g, (Q.act g).trace = G g := by
  let _ : NeZero N := ⟨pos⟩
  have vi : left Q C e (seed N) = seed N := by
    simp only [left,seed,LinearMap.coe_mk,AddHom.coe_mk,LinearEquiv.symm_apply_apply,
      he,map_one,mul_one]
  have ne : seed N ≠ 0 := by
    intro hz
    exact one_ne_zero (vector.injective (show vector (1 : Mat N) = vector 0 from
      hz.trans (map_zero vector).symm))
  obtain ⟨n,hn,flat⟩ := time_bound (left Q C) (seed N) vi ne
  have hn' : n ≤ N*N-1 := by
    simpa only [HS,finrank_euclideanSpace,Fintype.card_prod,Fintype.card_fin] using hn
  have square : 0 < N*N := Nat.mul_pos (Nat.pos_of_ne_zero pos) (Nat.pos_of_ne_zero pos)
  have bound : n+1 ≤ N*N := by omega
  have vh (l r : List σ) :
      inner ℂ (Stop347.word (left Q C) (seed N) l) (Stop347.word (left Q C) (seed N) r) =
        gram (fun g => (Q.act g).trace) C l r := by
    rw [imageLeft,imageLeft,pairing,gram,map_mul,Q.echo]
  have hg : Stop347.sameGram (left Q C) (seed N) T v (n+1) := by
    intro a b ha hb
    rw [vh, model]
    exact agree a b (ha.trans hb.symm) (ha.le.trans bound)
  intro g
  obtain ⟨w,rfl⟩ := covers g
  have h := Stop347.predictive (left Q C) (seed N) T v vi idle flat hg [] w
  rw [vh, model] at h
  simpa only [gram, show path C [] = 1 from rfl, star_one, one_mul] using h

theorem lawFromGram (G : M → ℂ) (C : σ → M) (e : σ) (he : C e = 1)
    (covers : ∀ g : M, ∃ l : List σ, path C l = g)
    (T : σ → E →ₗ[ℂ] E) (v : E) (idle : T e v = v)
    (model : ∀ l r, inner ℂ (Stop347.word T v l) (Stop347.word T v r) = gram G C l r)
    (N : ℕ) (count : G 1 = N) (nz : G 1 ≠ 0) :
    Law G ↔ ∃ Q : QuantumWeb M N, ∀ l r : List σ,
      l.length = r.length → l.length ≤ N*N →
      gram (fun g => (Q.act g).trace) C l r = gram G C l r := by
  constructor
  · intro law
    obtain ⟨d,Q,h⟩ := (one_law_iff_quantum G).mp law
    have eq : (d : ℂ) = N := by simpa using (h 1).trans count
    have e' : d = N := Nat.cast_injective (R := ℂ) eq
    subst d
    refine ⟨Q, ?_⟩
    rw [funext h]
    intros
    rfl
  · rintro ⟨Q,h⟩
    have pos : N ≠ 0 := by
      intro h0
      apply nz
      rw [count,h0,Nat.cast_zero]
    exact (one_law_iff_quantum G).mpr ⟨N,Q,propagate Q G pos C e he covers T v idle model h⟩

end

end Extension412

#print axioms Extension412.imageLeft
#print axioms Extension412.propagate
#print axioms Extension412.lawFromGram
