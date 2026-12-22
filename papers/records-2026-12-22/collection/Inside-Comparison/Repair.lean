import Fringe
noncomputable section
open Matrix Real Evidence
namespace Repair

def up (v : ℝ) := (1-v)^2 / (2*(1+v^2))
def down (v : ℝ) := (1+v)^2 / (2*(1+v^2))
def jump (v : ℝ) := (1-v)*(1+v) / (2*(1+v^2))
def align (v : ℝ) := 2*v / (1+v^2)

def penalty (v : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![up v,0,0,-jump v; 0,1/2,-1/2,0; 0,-1/2,1/2,0; -jump v,0,0,down v]

def loss (v : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![up v,0,0,-up v; 0,1/2,-1/2,0; 0,-1/2,1/2,0; -down v,0,0,down v]

def root (v d : ℝ) := ![1+v,d,d,1-v]

theorem rates (v : ℝ) : up v + down v = 1 ∧
    down v - up v = align v ∧ up v * down v = jump v ^ 2 ∧
    (1+v)^2 * up v = (1-v)^2 * down v := by
  unfold up down jump align
  refine ⟨?_,?_,?_,?_⟩ <;> field_simp <;> ring

theorem projector (v : ℝ) : (penalty v)ᵀ = penalty v ∧ penalty v * penalty v = penalty v := by
  obtain ⟨l,_,s,_⟩ := rates v
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;> rfl
  · ext i j
    fin_cases i <;> fin_cases j <;> norm_num [penalty,Matrix.mul_apply,Fin.sum_univ_succ]
    all_goals nlinarith [congrArg (fun x => x*up v) l,congrArg (fun x => x*down v) l,
      congrArg (fun x => x*jump v) l]

theorem conjugate (v d : ℝ) :
    penalty v * diagonal (root v d) = diagonal (root v d) * loss v := by
  ext i j
  rw [Matrix.mul_diagonal, Matrix.diagonal_mul]
  fin_cases i <;> fin_cases j <;> norm_num [penalty,loss,root,up,down,jump] <;> ring

theorem killed (v d : ℝ) : penalty v *ᵥ root v d = 0 := by
  funext i
  fin_cases i <;> norm_num [penalty,root,mulVec,dotProduct,Fin.sum_univ_succ,up,down,jump] <;> ring

theorem walls {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    Fringe.darkRate n m = ((m:ℝ)-n)^2/(2*((n:ℝ)^2+(m:ℝ)^2)) ∧
    (1-overlap n m)/(1+overlap n m) = (((m:ℝ)-n)/(m+n))^2 := by
  unfold Fringe.darkRate overlap
  constructor
  · field_simp
    ring
  · have k : 0 < (n:ℝ)^2 + (m:ℝ)^2 + 2*n*m := by positivity
    field_simp
    ring

theorem adjacent (n : ℕ) (hn : 0 < n) :
    let k : ℝ := (n:ℝ)*(n+1)
    let v := overlap n (n+1)
    v = 2*k/(2*k+1) ∧ Fringe.darkRate n (n+1) = 1/(4*k+2) ∧
      (1-v)/(1+v) = 1/(4*k+1) ∧ 1-align v = 1/(8*k^2+4*k+1) := by
  dsimp only
  have e : overlap n (n+1) = 2*((n:ℝ)*(n+1))/(2*((n:ℝ)*(n+1))+1) := by
    unfold overlap
    push_cast
    field_simp
    ring
  refine ⟨e,?_⟩
  unfold Fringe.darkRate align
  rw [e]
  refine ⟨?_,?_,?_⟩ <;> field_simp <;> ring

end Repair

#print axioms Repair.rates
#print axioms Repair.projector
#print axioms Repair.conjugate
#print axioms Repair.killed
#print axioms Repair.walls
#print axioms Repair.adjacent
