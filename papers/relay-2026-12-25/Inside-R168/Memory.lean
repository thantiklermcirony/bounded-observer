import Tilt

open scoped RealInnerProductSpace
namespace Memory
open Tilt
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (P T : Op E)

theorem hidden (ps : sym P) (ts : sym T) (idem : ∀ x, P (P x) = P x)
    (v : E) :
    ⟪v,T (T v)⟫ - ⟪v,T (P (T v))⟫ = ‖T v - P (T v)‖^2 := by
  rw [ts v (T v),ts v (P (T v)),norm_sub_sq_real,real_inner_self_eq_norm_sq,
    real_inner_comm (P (T v))]
  have h := ps (T v) (P (T v))
  rw [idem,real_inner_self_eq_norm_sq] at h
  linarith [real_inner_comm (P (T v)) (T v)]

theorem iff_closed (ps : sym P) (ts : sym T) (idem : ∀ x, P (P x) = P x)
    (v : E) :
    ⟪v,T (T v)⟫ = ⟪v,T (P (T v))⟫ ↔ P (T v)=T v := by
  rw [← sub_eq_zero, hidden P T ps ts idem, sq_eq_zero_iff, norm_eq_zero, sub_eq_zero,eq_comm]

def scan (L : Op E) (v : E) : List (Op E) → E
  | [] => v
  | A :: m => scan L (L (A v)) m

theorem noHistory (ps : sym P) (idem : ∀ x, P (P x) = P x)
    (menus : List (Op E))
    (controls : ∀ A ∈ menus, sym A ∧ ∀ v, P v = v →
      ⟪v,A (A v)⟫ = ⟪v,A (P (A v))⟫)
    (v : E) (seen : P v = v) :
    scan P v menus = scan LinearMap.id v menus ∧ P (scan P v menus) = scan P v menus := by
  induction menus generalizing v with
  | nil => exact ⟨rfl,seen⟩
  | cons A m ih =>
    obtain ⟨s,h⟩ := controls A (by simp)
    have hv := (iff_closed P A ps s idem v).mp (h v seen)
    simp only [scan, hv, LinearMap.id_apply]
    exact ih (fun a ha => controls a (List.mem_cons_of_mem A ha)) (A v) hv

/-- A switch-dependent accumulated error bound. -/
theorem total (miss hidden cost : ℕ → ℝ)
    (first : miss 0 = 0) (start : hidden 0 = 0)
    (pos : ∀ n, 0 ≤ cost n)
    (forward : ∀ n, hidden (n+1) ≤ hidden n+cost n)
    (returning : ∀ n, miss (n+1) ≤ miss n+cost n*hidden n)
    (m : ℕ) :
    hidden m ≤ ∑ i ∈ Finset.range m, cost i ∧
    2*miss m + (∑ i ∈ Finset.range m, (cost i)^2) ≤
      (∑ i ∈ Finset.range m, cost i)^2 := by
  induction m with
  | zero => simp [first,start]
  | succ n ih =>
    rw [Finset.sum_range_succ,Finset.sum_range_succ]
    exact ⟨by linarith [ih.1,forward n],by
      nlinarith [ih.2,returning n,mul_le_mul_of_nonneg_left ih.1 (pos n)]⟩

end Memory
#print axioms Memory.hidden
#print axioms Memory.iff_closed
#print axioms Memory.noHistory
#print axioms Memory.total
