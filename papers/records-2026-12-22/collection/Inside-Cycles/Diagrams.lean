import Rigidity
noncomputable section
open Polynomial InsideKernel.Reconstruction
namespace Oracle
variable {M : Type*} [Monoid M] {W : M → ℂ} {n k : ℕ}

open Classical in
def diagram (σ : Equiv.Perm (Fin k)) : ℝ[X] :=
  ∏ i, if Top σ i then 1 else X

def stay (W : M → ℂ) (σ : Equiv.Perm (Fin k)) : ℂ :=
  side W σ (fun _ => 1) / W 1 ^ k

theorem loops (hn : 0 < n) (e : W 1 = (n : ℂ)) (σ : Equiv.Perm (Fin k)) :
    stay W σ = (↑(eval (1/(n : ℝ)) (diagram σ)) : ℂ) := by
  classical
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [stay,side,e,diagram,← coe_evalRingHom,map_prod,Complex.ofReal_prod]
  rw [show (n : ℂ)^k = ∏ _ : Fin k, (n : ℂ) by simp, ← Finset.prod_div_distrib]
  refine Finset.prod_congr rfl fun i _ => ?_
  have t : tour (fun _ => (1 : M)) σ i = 1 := by simp [tour]
  by_cases h : Top σ i <;> simp [h,t,e,nz,coe_evalRingHom]

/-- Finite return diagrams in real coordinates. Normalized local
reconnections multiply by 1/n. Linear combinations include both
outcomes, fixed complex circuitry in real form and deferred records. -/
inductive Thread where
  | cycle {k : ℕ} (σ : Equiv.Perm (Fin k))
  | reconnect (prior : Thread)
  | add (r s : Thread)
  | scale (c : ℝ) (r : Thread)

def response (W : M → ℂ) : Thread → ℂ
  | .cycle σ => stay W σ
  | .reconnect r => response W r / W 1
  | .add r s => response W r + response W s
  | .scale c r => c * response W r

def poly : Thread → ℝ[X]
  | .cycle σ => diagram σ
  | .reconnect r => poly r * X
  | .add r s => poly r + poly s
  | .scale c r => C c * poly r

theorem amplitude (hn : 0 < n) (e : W 1 = (n : ℂ)) (r : Thread) :
    response W r = (↑(eval (1/(n : ℝ)) (poly r)) : ℂ) := by
  induction r with
  | cycle σ => exact loops hn e σ
  | reconnect r ih => simp [response,poly,ih,e,div_eq_mul_inv]
  | add r s hr hs => simp [response,poly,hr,hs]
  | scale c r hr => simp [response,poly,hr]

variable {I : Type*} [Fintype I]

def returns (r : I → Thread) (t : ℝ) : Prop :=
  ∑ i, (eval t (poly (r i)))^2 = 1

theorem same (r : I → Thread) (h : Set.Infinite {x | returns r x})
    (hn : 0 < n) (e : W 1 = (n : ℂ)) (i : I) :
    response W (r i) = (↑((poly (r i)).coeff 0) : ℂ) := by
  have u := ClosedRun.constant (fun j => poly (r j)) h i
  rw [amplitude hn e,u,eval_C,coeff_C_zero]

theorem finite (r : I → Thread) (x y : ℝ) (i : I)
    (d : eval x (poly (r i)) ≠ eval y (poly (r i))) :
    Set.Finite {z | returns r z} := by
  by_contra h
  have u := ClosedRun.constant (fun j => poly (r j)) h i
  exact d (by rw [u,eval_C,eval_C])

end Oracle

#print axioms Oracle.loops
#print axioms Oracle.amplitude
#print axioms Oracle.same
#print axioms Oracle.finite
