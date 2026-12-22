import Contact
noncomputable section
open Contact Matrix Evidence
namespace Coupler

def localMap (v : ℝ) : Matrix (Fin 3) (Fin 4) ℝ :=
  !![b v,0,0,-a v; 0,1/2,-1/2,0; 0,v/2,-v/2,0]

def bare (x y : ℝ) : Matrix (Fin 3) (Fin 4) ℝ :=
  !![(x-y)^2,0,0,-(x+y)^2; 0,x^2+y^2,-(x^2+y^2),0; 0,2*x*y,-(2*x*y),0]
def amp (x y : ℝ) := 2*(x^2+y^2)

theorem source {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    bare (n:ℝ)⁻¹ (m:ℝ)⁻¹ =
      amp (n:ℝ)⁻¹ (m:ℝ)⁻¹ • localMap (overlap n m) := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [bare,localMap,amp,a,b,overlap] <;>
    field_simp <;> ring

theorem gram (v : ℝ) :
    (localMap v)ᵀ * localMap v = speed v • Repair.penalty v := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [localMap,Matrix.mul_apply,Fin.sum_univ_succ,Repair.penalty,Repair.jump,
      Repair.up,Repair.down,speed,a,b] <;> field_simp <;> ring

theorem fixed (v d : ℝ) :
    localMap v *ᵥ Repair.root v d = 0 := by
  funext i
  fin_cases i <;> norm_num [localMap,Repair.root,Matrix.mulVec,dotProduct,Fin.sum_univ_succ,a,b] <;> ring

theorem identity (v d : ℝ) :
    (localMap v)ᵀ * localMap v * diagonal (Repair.root v d) =
      diagonal (Repair.root v d) * (speed v • Repair.loss v) := by
  rw [gram,Matrix.smul_mul,Repair.conjugate,Matrix.mul_smul]

theorem sourceGram {n m : ℕ} (hn : 0 < n) (hm : 0 < m) :
    let U := bare (n:ℝ)⁻¹ (m:ℝ)⁻¹
    let v := overlap n m
    Uᵀ * U = (amp (n:ℝ)⁻¹ (m:ℝ)⁻¹ ^ 2 * speed v) • Repair.penalty v := by
  dsimp only
  rw [source hn hm,transpose_smul,Matrix.smul_mul,Matrix.mul_smul,gram,
    smul_smul,smul_smul,pow_two]

theorem gramUnique {K : Type*} [Fintype K] (a b : ℂ) (ha : a ≠ 0)
    (u v : K → ℂ)
    (eq : a • u + b • v = 0) (d : star v ⬝ᵥ v = a^2)
    (realA : star a = a) (realB : star b = b) :
    star u ⬝ᵥ v = -(a*b) ∧ star u ⬝ᵥ u = b^2 := by
  have l : star (a • u + b • v) ⬝ᵥ v = 0 := by rw [eq,star_zero,zero_dotProduct]
  rw [star_add,star_smul,star_smul,realA,realB,add_dotProduct,smul_dotProduct,
    smul_dotProduct,smul_eq_mul,smul_eq_mul,d] at l
  have z : star u ⬝ᵥ v = -(a*b) := by
    apply mul_left_cancel₀ ha
    linear_combination l
  refine ⟨z,?_⟩
  have r : star u ⬝ᵥ (a • u + b • v) = 0 := by rw [eq,dotProduct_zero]
  rw [dotProduct_add,dotProduct_smul,dotProduct_smul,smul_eq_mul,smul_eq_mul,z] at r
  apply mul_left_cancel₀ ha
  linear_combination r
end Coupler

#print axioms Coupler.source
#print axioms Coupler.gram
#print axioms Coupler.fixed
#print axioms Coupler.identity
#print axioms Coupler.sourceGram
#print axioms Coupler.gramUnique
