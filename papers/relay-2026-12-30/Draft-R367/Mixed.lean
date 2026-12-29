import Return

/-!
R367. One finite certificate for a variable waiting schedule.
This adapts R348 to distinct waits per letter. Lists are latest first.
The final comparison lemma shows how to obtain the rotating table by
forward padding branches to a common total wait.
-/
namespace Mixed367
noncomputable section
open Matrix InsideKernel.Reconstruction
open Return348
variable {σ : Type*} {M : Type*} [Monoid M] [StarMul M]

def history (u : σ → M) (C : σ → M) (l : List σ) : M :=
  l.foldl (fun x s => star (u s) * x * u s * C s) 1

def returns (F : M → ℂ) (u : σ → M) (C : σ → M) (l r : List σ) : ℂ :=
  F (star (history u C l) * history u C r)

def step (Q : QuantumWeb M d) (u : σ → M) (C : σ → M) (s : σ) : HS d →ₗ[ℂ] HS d where
  toFun x := vector ((Q.act (u s))ᴴ * vector.symm x * Q.act (u s) * Q.act (C s))
  map_add' a b := by simp only [map_add, mul_add, add_mul]
  map_smul' z x := by simp only [map_smul, mul_smul_comm, smul_mul_assoc]; rfl

theorem image (Q : QuantumWeb M d) (u : σ → M) (C : σ → M) (l : List σ) :
    Stop347.word (step Q u C) (seed d) l = vector (Q.act (history u C l)) := by
  induction l using List.reverseRecOn with
  | nil => simp [Stop347.word,seed,history]
  | append_singleton l s ih =>
    rw [Stop347.append,ih]
    simp only [history, List.foldl_append, List.foldl_cons, List.foldl_nil,
      step, LinearMap.coe_mk, AddHom.coe_mk, LinearEquiv.symm_apply_apply,
      map_mul,Q.echo]

theorem law_data {F : M → ℂ} (h : Law F)
    {u : σ → M} (hu : ∀ s, star (u s) * u s = 1) (C : σ → M) {e : σ} (he : C e = 1) :
    ∃ d : ℕ, ∃ V : σ → HS d →ₗ[ℂ] HS d,
      F 1 = d ∧ V e (seed d) = seed d ∧
      ∀ l w, inner ℂ (Stop347.word V (seed d) l) (Stop347.word V (seed d) w) =
        returns F u C l w := by
  obtain ⟨d,Q,hQ⟩ := (one_law_iff_quantum F).mp h
  refine ⟨d,step Q u C,?_,?_,?_⟩
  · rw [← hQ,map_one,trace_one,Fintype.card_fin]
  · have a : (Q.act (u e))ᴴ * Q.act (u e) = 1 := by rw [← Q.echo,← map_mul,hu e,map_one]
    simp only [step,seed,LinearMap.coe_mk,AddHom.coe_mk,LinearEquiv.symm_apply_apply,
      he,map_one,mul_one,a]
  · intro l w
    rw [image,image,pairing,returns,← hQ,map_mul,Q.echo]

/-- Two systems obeying the one law agree on every rotating-frame comparison
    if a single finite table agrees and its final-idle columns span. -/
theorem one_law_forecast {N : Type*} [Monoid N] [StarMul N]
    {F : M → ℂ} {G : N → ℂ} (hF : Law F) (hG : Law G)
    {u : σ → M} {z : σ → N} (hu : ∀ s, star (u s) * u s = 1) (hz : ∀ s, star (z s) * z s = 1)
    (C : σ → M) (D : σ → N) {e : σ} (he : C e = 1) (hd : D e = 1)
    {n : ℕ} (yes : ready (returns F u C) e n)
    (data : ∀ l r : List σ, l.length = n+1 → r.length = n+1 →
      returns F u C l r = returns G z D l r) (l r : List σ) :
    returns F u C l r = returns G z D l r := by
  obtain ⟨i,V,_,vi,vh⟩ := law_data hF hu C he
  obtain ⟨j,W,_,wi,wh⟩ := law_data hG hz D hd
  have flat := measured_plateau V (seed i) vi vh yes
  have hg : Stop347.sameGram V (seed i) W (seed j) (n+1) := by
    intro a b ha hb
    rw [vh,wh,data a b ha hb]
  rw [← vh,← wh]
  exact Stop347.predictive V (seed i) W (seed j) vi wi flat hg l r


theorem deadline {F : M → ℂ} (h : Law F) (nz : F 1 ≠ 0)
    {u : σ → M} (hu : ∀ s, star (u s) * u s = 1)
    (C : σ → M) {e : σ} (he : C e = 1) :
    ∃ d : ℕ, F 1 = d ∧ ∃ n ≤ d*d-1, ready (returns F u C) e n := by
  obtain ⟨d,V,hd,vi,vh⟩ := law_data h hu C he
  have dv : d ≠ 0 := by intro a; apply nz; rw [hd,a,Nat.cast_zero]
  let _ : NeZero d := ⟨dv⟩
  have ne : seed d ≠ 0 := by
    intro hz
    exact one_ne_zero (vector.injective (show vector (1 : Mat d) = vector 0 from
      hz.trans (map_zero vector).symm))
  obtain ⟨n,hn,eq⟩ := time_bound V (seed d) vi ne
  refine ⟨d,hd,n,?_,?_⟩
  · simpa only [HS,finrank_euclideanSpace,Fintype.card_prod,Fintype.card_fin] using hn
  · exact plateau_measured V (seed d) vi vh eq

/-- The only timing restriction in the rotating-table result is
a left inverse per letter. Physical waiting uses unitary steps. -/
theorem finite_schedule {F : M → ℂ} (h : Law F) (nz : F 1 ≠ 0)
    {u : σ → M} (hu : ∀ s, star (u s) * u s = 1)
    (C : σ → M) {e : σ} (he : C e = 1) :
    ∃ d : ℕ, F 1 = d ∧ ∃ n ≤ d*d-1, ready (returns F u C) e n ∧
      ∀ {N : Type*} [Monoid N] [StarMul N] (G : N → ℂ), Law G →
        ∀ z : σ → N, (∀ s, star (z s) * z s = 1) →
        ∀ D : σ → N, D e = 1 →
        (∀ l r : List σ, l.length = n+1 → r.length = n+1 →
          returns F u C l r = returns G z D l r) →
        ∀ l r : List σ, returns F u C l r = returns G z D l r := by
  obtain ⟨d,hd,n,hn,yes⟩ := deadline h nz hu C he
  refine ⟨d,hd,n,hn,yes,?_⟩
  intro N _ _ G hG z hz D hd' data
  exact one_law_forecast h hG hu hz C D he hd' yes data

def elapsed (u : σ → M) (l : List σ) : M :=
  l.foldl (fun x s => x * u s) 1

def path (u C : σ → M) (l : List σ) : M :=
  l.foldl (fun x s => x * u s * C s) 1

theorem separate_clock {u : σ → M} (h : ∀ s, u s * star (u s) = 1)
    (C : σ → M) (l : List σ) :
    path u C l = elapsed u l * history u C l := by
  induction l using List.reverseRecOn with
  | nil => simp [path,elapsed,history]
  | append_singleton l s ih =>
    have h1 : path u C (l ++ [s]) = path u C l * u s * C s := by simp [path]
    have h2 : history u C (l ++ [s]) =
        star (u s) * history u C l * u s * C s := by simp [history]
    have h3 : elapsed u (l ++ [s]) = elapsed u l * u s := by simp [elapsed]
    rw [h1,h2,h3,ih]
    simp only [mul_assoc]
    rw [← mul_assoc (u s) (star (u s)),h s,one_mul]

theorem padded {u : σ → M} (h : ∀ s, u s * star (u s) = 1)
    (F : M → ℂ) (C : σ → M) (l r : List σ) (a b T : M)
    (left : a * elapsed u l = T) (right : b * elapsed u r = T)
    (unitary : star T * T = 1) :
    F (star (a * path u C l) * (b * path u C r)) = returns F u C l r := by
  rw [separate_clock h, separate_clock h, ← mul_assoc a, ← mul_assoc b,
      left,right,star_mul,mul_assoc,← mul_assoc (star T),unitary,one_mul,returns]

end
end Mixed367
#print axioms Mixed367.image
#print axioms Mixed367.law_data
#print axioms Mixed367.one_law_forecast
#print axioms Mixed367.deadline
#print axioms Mixed367.finite_schedule
#print axioms Mixed367.separate_clock
#print axioms Mixed367.padded
