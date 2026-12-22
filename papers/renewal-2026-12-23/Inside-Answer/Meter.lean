import Access
noncomputable section
open Access
namespace Meter

variable {I Ω : Type*} (z : I → Ω → ℝ) (W : I → Prop)

def lit (l : List I) (ω : Ω) := (1+word z l ω)/2
def response (l : List I) := fun ω => lit z l ω

theorem signWord (binary : ∀ i ω, (z i ω)^2=1) (l : List I) (ω : Ω) :
    (word z l ω)^2=1 := by
  induction l with
  | nil => simp [word]
  | cons i l ih =>
    change (z i ω * word z l ω)^2 = 1
    rw [mul_pow,binary,ih,one_mul]

theorem binaryHit (binary : ∀ i ω, (z i ω)^2=1) (l : List I) (ω : Ω) :
    ((1+word z l ω)/2)^2 = lit z l ω := by
  unfold lit
  linear_combination (signWord z binary l ω)/4

/-- A simultaneous routing of two signs costs one contact. -/
theorem relative (x y u v : ℝ) (hx : x^2=1) :
    (x*u)*(y*v) = (x*y)*(u*v) ∧
    (x*u)^2 = u^2 := by
  constructor
  · ring
  · rw [mul_pow,hx,one_mul]

theorem range {Q B k : ℤ} : (∃ b : ℤ, 0 ≤ b ∧ b ≤ B ∧ k+b=Q) ↔ Q-B ≤ k ∧ k ≤ Q := by
  constructor
  · rintro ⟨b,t,r,e⟩; omega
  · intro a; exact ⟨Q-k,by omega,by omega,by omega⟩

theorem width (l : List ℤ) (B : ℤ) (nonempty : l ≠ []) :
    (∃ Q : ℤ, ∀ i ∈ l, ∃ b : ℤ, 0 ≤ b ∧ b ≤ B ∧ i+b=Q) ↔
      ∀ i ∈ l, ∀ j ∈ l, i-j ≤ B := by
  constructor
  · rintro ⟨Q,h⟩ i hi j hj
    have x := range.mp (h i hi)
    have y := range.mp (h j hj)
    omega
  · intro h
    have nt : l.toFinset.Nonempty := by
      cases l with
      | nil => contradiction
      | cons x xs => exact ⟨x,by simp⟩
    refine ⟨l.toFinset.max' nt,?_⟩
    intro i hi
    apply range.mpr
    have u := h _ (List.mem_toFinset.mp (l.toFinset.max'_mem nt)) i hi
    exact ⟨by omega,Finset.le_max' _ _ (List.mem_toFinset.mpr hi)⟩

/-- Arbitrary finite sums of Born terms. Real and imaginary parts are
two separate real coordinates in this description. -/
def Invisible (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (t : ℕ) :=
  ∀ n : ℕ, ∀ a : Fin n → Ω → ℝ, (∀ k, a k ∈ band z W t) →
    D (∑ k, a k * a k) = 0

theorem born (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (t : ℕ) :
    Invisible z W D t ↔ Silent z W D t := by
  constructor
  · intro h f hf
    simpa using h 1 (fun _ => f) (fun _ => hf)
  · intro h n a ha
    rw [map_sum]
    exact Finset.sum_eq_zero fun k _ => h (a k) (ha k)

theorem statistics (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (h : D 1=0) (l : List I) :
    D (response z l) = D (word z l)/2 := by
  have e : response z l = (1/2:ℝ) • (1 + word z l) := by
    ext ω
    simp only [response,lit,Pi.smul_apply,Pi.add_apply,Pi.one_apply,smul_eq_mul]
    ring
  rw [e,map_smul,map_add,h,zero_add,smul_eq_mul]
  ring

/-- Each allowed character can be queried through its two-arm hit.
The linear functional D compares two ensembles. -/
theorem one {J : Type*} (windows : J → I → Prop)
    (D : (Ω → ℝ) →ₗ[ℝ] ℝ) (h : D 1=0) (t : ℕ) :
    (∀ q, Invisible z (windows q) D t) ↔
      ∀ l : List I, l.length ≤ 2*t → (∃ q, ∀ i ∈ l, windows q i) →
        D (response z l)=0 := by
  simp_rw [born,statistics z D h]
  rw [family]
  simp

end Meter

#print axioms Meter.signWord
#print axioms Meter.binaryHit
#print axioms Meter.relative
#print axioms Meter.range
#print axioms Meter.width
#print axioms Meter.born
#print axioms Meter.statistics
#print axioms Meter.one
