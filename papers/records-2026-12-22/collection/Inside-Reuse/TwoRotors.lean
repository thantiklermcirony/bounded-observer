import RemoteRead
noncomputable section
open Matrix QuietLift PortMoment PairMotion LocalMeter TwoLabs RemoteRead ReadBack ReturnTest
open scoped Kronecker
namespace TwoRotors

variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {J : Matrix F X ℂ} {U : Sq F}

theorem reflect (s : Jᴴ*J=1) (u : Uᴴ=U) (v : U*U=1) :
    Returns J (step J U) ∧ block J (step J U) = block J U := by
  have r := ready s
  have h : (mirror J)ᴴ = mirror J := by simp [mirror]
  have l : (step J U)ᴴ * (step J U) = 1 := by
    rw [step,conjTranspose_mul,u,h,← Matrix.mul_assoc,Matrix.mul_assoc U,r.2.2,Matrix.mul_one,v]
  have a : (step J U) * (step J U)ᴴ = 1 := by
    rw [step,conjTranspose_mul,u,h,← Matrix.mul_assoc,Matrix.mul_assoc _ U U,v,Matrix.mul_one,r.2.2]
  have b : block J (step J U) = block J U := by
    rw [block,step,← Matrix.mul_assoc Jᴴ,← Matrix.mul_assoc Jᴴ,r.2.1,Matrix.mul_assoc,block]
  have c : (block J U)ᴴ = block J U := by
    simp only [block,conjTranspose_mul,conjTranspose_conjTranspose,u,Matrix.mul_assoc]
  refine ⟨⟨s,l,a,by rw [b,c],?_⟩,b⟩
  rw [zero s l a,b,two,two,c,Matrix.add_mul,step,conjTranspose_mul,u,h,
    Matrix.mul_assoc U,r.1]
  simp only [mirror,block,Matrix.sub_mul,Matrix.add_mul,Matrix.one_mul,Matrix.mul_add,Matrix.mul_assoc]
  abel

def port : Matrix Space Bool ℂ := fun i j => if i=(j,false) then 1 else 0
def side (a : ℝ) (i : Bool) : ℂ := if i then (Real.sqrt (1-a^2) : ℂ) else 0
def blade (a : ℝ) : Sq Space := fun i j =>
  if i.1 = j.1 then
    if i.2 = j.2 then (if i.2 then -level a i.1 else level a i.1)
    else side a i.1
  else 0

theorem embed : portᴴ * port = 1 := by
  ext i j
  cases i <;> cases j <;> norm_num [port,Matrix.mul_apply,Fintype.sum_prod_type]

theorem reflectable (a : ℝ) : (blade a)ᴴ = blade a := by
  ext ⟨i,j⟩ ⟨k,l⟩
  cases i <;> cases j <;> cases k <;> cases l <;> simp [blade,level,side]

theorem selfInverse {a : ℝ} (ha : a^2 ≤ 1) : blade a * blade a = 1 := by
  have h : (Real.sqrt (1-a^2):ℂ)^2 = (1:ℂ) - (a:ℂ)^2 := by
    rw [← Complex.ofReal_pow,Real.sq_sqrt (sub_nonneg.mpr ha)]
    push_cast
    rfl
  ext ⟨i,j⟩ ⟨k,l⟩
  cases i <;> cases j <;> cases k <;> cases l <;>
    norm_num [Matrix.mul_apply,Fintype.sum_prod_type,blade,level,side] <;> first | ring1 | linear_combination h

theorem first (a : ℝ) : block port (blade a) = modes a := by
  ext i j
  cases i <;> cases j <;>
    norm_num [block,port,Matrix.mul_apply,Fintype.sum_prod_type,blade,modes,level]

def pair := port ⊗ₖ port
def localStep (a : ℝ) := step port (blade a)
def combined (a b : ℝ) := step pair (blade a ⊗ₖ blade b)

theorem existence {a b : ℝ} (ha : a^2 ≤ 1) (hb : b^2 ≤ 1) :
    Returns pair (combined a b) ∧ block pair (combined a b) = chart a b := by
  have e : pairᴴ * pair = 1 := by
    rw [pair,conjTranspose_kronecker,← mul_kronecker_mul,embed,one_kronecker_one]
  have u : (blade a ⊗ₖ blade b)ᴴ = blade a ⊗ₖ blade b := by
    rw [conjTranspose_kronecker,reflectable,reflectable]
  have v : (blade a ⊗ₖ blade b) * (blade a ⊗ₖ blade b) = 1 := by
    rw [← mul_kronecker_mul,selfInverse ha,selfInverse hb,one_kronecker_one]
  obtain ⟨g,h⟩ := reflect e u v
  refine ⟨g,h.trans ?_⟩
  rw [pair,← once,parallel,once,once,first,first,chart]

end TwoRotors
#print axioms TwoRotors.reflect
#print axioms TwoRotors.embed
#print axioms TwoRotors.reflectable
#print axioms TwoRotors.selfInverse
#print axioms TwoRotors.first
#print axioms TwoRotors.existence
