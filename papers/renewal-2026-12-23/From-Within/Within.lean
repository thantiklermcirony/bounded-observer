import Ports
import Response
import Masks

open InsideKernel.Reconstruction OneContact CountMotion Response Ports Masks
noncomputable section
namespace Within

abbrev Word (m : ℕ) := Fin m → Fin 3

def middle (m : ℕ) : Word m := fun _ => 1

def defect {m : ℕ} (e : Route.Routes m) : Word m :=
  fun i => if i = e.val.1 then 0 else if i = e.val.2 then 2 else 1

variable {m N : ℕ}

def block (U : Word m → Word m → Mat N) (H : Mat N) (e : Route.Routes m) :=
  U (middle m) (middle m) * H * U (defect e) (middle m)

def overlap (U : Word m → Word m → Mat N) (d : ℕ) (H : Mat N)
    (e f : Route.Routes m) : ℂ :=
  ((block U H e).conjTranspose * block U H f).trace / d

/-- The assumptions below are the interface from quantum dynamics.
Frequency, erasure and phase readings have to pass on the same model. -/
def Forecast (G : Route.Routes m → Route.Routes m → ℂ) : Prop :=
  ∀ {ι κ σ α π : Type} [Fintype ι] [Fintype κ] [Fintype σ] [Fintype α]
    (T : TraceData ι) (b : ℝ), 0 < b → Clean T b →
    ∀ (w : σ → ℝ) (s : σ → ℕ), (∀ i, 0 ≤ w i) → (∀ i, w i ≠ 0 → 2 ≤ s i) →
    0 < (m : ℝ) → gap m (total w) (retained m w s) = 0 →
    ∀ (A : π → Route.Routes m → Route.Routes m), (∀ i j, ∃ p, A p i = j) →
    ∀ (u : α → Route.Routes m → ℝ), Frame u →
    ∀ g : ℝ, ((∀ i, w i ≠ 0 → s i = 2) → Matches A G g u) →
    ∀ (f h : ℝ → ℝ), f 0 = 0 →
    ∀ (P p : κ → ℝ) (z : κ → ℤ), (∀ k, 0 ≤ P k) →
    (∀ k, p k ≠ 0 → P k ≠ 0) → (∑ k, p k = 1) →
    ∀ (c : ι → ℝ), (∀ i, T.w i = 0 → c i = 0) →
    ((∀ i, w i ≠ 0 → s i = 2) → ∑ i, c i * T.x i = 0) →
    (∑ k, P k * escape (2*(z k:ℝ)) = ∑ i, c i * f (T.x i)) →
    ∀ (R S : Route.Routes m → Route.Routes m → ℂ) (j a l q : ℝ),
    a+l+j=m → a-l=q → (∑ i, R i i).re = a*l → (∑ i, S i i).re = j*(j-1) →
    Change T f h (∑ k, p k * (2*(z k:ℝ))) (4*(strength G R-strength G S)) →
    Change T f h (∑ k, p k * (2*(z k:ℝ))^2) (8*(strength G R+strength G S)) →
    ∀ F : ℝ → ℝ,
    ∑ k, p k * F (j+2*(z k:ℝ)) = F j + (2*g*f b/b) *
        (((((m:ℝ)-j)^2-q^2)/4)*(F (j+2)-F j) + j*(j-1)*(F (j-2)-F j))

theorem recover (G : Route.Routes m → Route.Routes m → ℂ) : Forecast G := by
  intro ι κ σ α π _ _ _ _ T b hb clean w s pos lo hm er A reach u frame g test
    f h hf P p z nn cover norm c seen coeff jump R S j a l q size charge up down first second F
  have active := (certify m hm w s pos lo).mp er
  have full := probed A reach G g u frame (test active)
  exact OneContact.one T hb clean f h hf P p z nn cover norm c seen (coeff active)
    jump G R S g full m j a l q size charge up down first second F

theorem one {M : Type*} [Monoid M] [StarMul M] {f : M → ℂ}
    (law : Law f) {p : Word m → M} {q : M} (device : Kit f p q) :
    ∃ N, ∃ Q : QuantumWeb M N, ∃ U : Word m → Word m → Mat N, ∃ d : ℕ,
      (∀ x, (Q.act x).trace = f x) ∧ Units U ∧ (∀ i, U i i = Q.act (p i)) ∧
      (∀ i, f (p i) = d) ∧ N = 3^m * d ∧ ∀ H, Forecast (overlap U d H) := by
  obtain ⟨N,Q,U,d,t,u,e,all,size⟩ := Ports.one law device
  have h : Fintype.card (Word m) = 3^m := by simp [Word]
  rw [h] at size
  exact ⟨N,Q,U,d,t,u,e,all,size,fun H => recover _⟩

end Within

#print axioms Within.recover
#print axioms Within.one
