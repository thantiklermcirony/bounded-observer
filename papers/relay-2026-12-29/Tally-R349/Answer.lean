import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! A promise of zero or 81/256. One matched phase reads the promise.
    Use two copies of the signal space to represent bit-zero and bit-one amplitudes.
    The reverse circuit is specified by a left inverse at the input. -/
namespace Answer349
noncomputable section
open Complex
open scoped ComplexConjugate

def z : ℂ := (-(47:ℂ) + 16 * (Real.sqrt 17 : ℂ) * I)/81

theorem square : ((Real.sqrt 17 : ℂ) * I)^2 = -17 := by
  rw [mul_pow, I_sq,← Complex.ofReal_pow, Real.sq_sqrt (by norm_num)]
  norm_num

theorem unit : z * conj z = 1 := by
  simp only [z,map_div₀,map_neg,map_mul,map_add,conj_ofReal,conj_I,map_ofNat]
  linear_combination -(256/6561 : ℂ) * square

theorem tuned : z + (z-1)^2 * (81/256) = 0 := by
  unfold z
  linear_combination (1/81 : ℂ) * square

variable {E : Type*} [AddCommGroup E] [Module ℂ E]
  (W B : E →ₗ[ℂ] E) (v : E) (l : E →ₗ[ℂ] ℂ)

def plate (q : ℂ) (x : E) := x + ((q-1)*l x) • v
def test (q : ℂ) := W (plate v l q (B (plate v l q (W v))))

theorem expand (undo : W (B v) = v) (back : B (W v) = v)
    (norm : l v = 1) (q : ℂ) :
    test W B v l q =
      (q+(q-1)^2*(l (W v)*l (B v))) • W v + ((q-1)*l (W v)) • v := by
  unfold test plate
  rw [map_add B,map_smul B, map_add l, map_smul l, back,norm,smul_eq_mul]
  rw [map_add W, map_add W, map_smul W, map_smul W]
  have h : q + (q-1)^2 * (l (W v) * l (B v)) =
      1 + (q-1) * (1+(q-1)*l (W v)*l (B v)) := by ring
  rw [undo,add_right_comm,h,add_smul,one_smul]

def writeBit (x : E) : E × E := (x - (l x) • v, (l x) • v)

def output (R : E →ₗ[ℂ] E) : E × E :=
  Prod.map R R (writeBit v l (test W B v l z))

theorem star_case (undo : W (B v) = v) (back : B (W v) = v) (norm : l v = 1)
    (R : E →ₗ[ℂ] E) (rev : R (test W B v l z) = v) (dark : l (W v) = 0) :
    output W B v l R = (v,0) := by
  have h : l (test W B v l z) = 0 := by
    rw [expand W B v l undo back norm]
    simp [dark]
  simp [output,writeBit,h,rev]

theorem triangle_case (undo : W (B v) = v) (back : B (W v) = v) (norm : l v = 1)
    (R : E →ₗ[ℂ] E) (rev : R (test W B v l z) = v)
    (p : l (W v)*l (B v) = 81/256) : output W B v l R = (0,v) := by
  have h : (l (test W B v l z)) • v = test W B v l z := by
    rw [expand W B v l undo back norm,p,tuned,zero_smul,zero_add]
    simp [norm]
  simp [output,writeBit,h,rev]

end
end Answer349
#print axioms Answer349.square
#print axioms Answer349.unit
#print axioms Answer349.tuned
#print axioms Answer349.expand
#print axioms Answer349.star_case
#print axioms Answer349.triangle_case
