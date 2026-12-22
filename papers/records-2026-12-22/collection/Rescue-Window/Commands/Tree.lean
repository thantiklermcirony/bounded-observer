import FilterGeometry

namespace TreeRecord
open Matrix TwoQuestions
noncomputable section

def D (x y : ℝ) := 1+x^2+y^2
def raw (x y : ℝ) : Op 2 := !![↑(x^2+y^2),(x : ℂ); (x : ℂ),1]
def M (b : ℝ) : Op 2 := !![1,(b : ℂ); 0,3]
def lost : Op 2 := !![1,0;0,0]

theorem probability (x y : ℝ) :
    trace (raw x y) = (D x y : ℂ) ∧ (raw x y).det = (y^2 : ℂ) := by
  constructor <;> simp [D,raw,trace_fin_two,det_fin_two_of] <;> ring

theorem branch (b x y : ℝ) :
    M b * raw x y * (M b)ᴴ =
      (9:ℂ) • raw ((x+b)/3) (y/3) := by
  ext i j : 1
  fin_cases i <;> fin_cases j <;>
    simp only [Matrix.mul_apply,Fin.sum_univ_two,conjTranspose_apply,
      Matrix.smul_apply,smul_eq_mul] <;> simp [M,raw] <;> ring

theorem complete :
    (M 1)ᴴ*M 1 + (M (-1))ᴴ*M (-1) + (18:ℂ) • (lostᴴ*lost) =
    (20:ℂ) • (1 : Op 2) := by
  ext i j : 1
  fin_cases i <;> fin_cases j <;>
    simp only [Matrix.add_apply,Matrix.smul_apply,Matrix.mul_apply,Fin.sum_univ_two,conjTranspose_apply] <;>
    norm_num [M,lost]

def excess (x y u v : ℝ) := ((x-u)^2+(y-v)^2)/(2*y*v)
def confidence (x y u v : ℝ) :=
  ((x^2+y^2)*(u^2+v^2)+2*x*u+1+2*y*v)/(D x y * D u v)

theorem invariant (b x y u v : ℝ) (hy : 0 < y) (hv : 0 < v) :
    excess ((x+b)/3) (y/3) ((u+b)/3) (v/3) = excess x y u v := by
  unfold excess
  field_simp
  ring

theorem cost (x y u v : ℝ) (hy : 0 < y) (hv : 0 < v) :
    1-confidence x y u v = 2*(y/D x y)*(v/D u v)*excess x y u v := by
  have a : 0 < D x y := by unfold D; positivity
  have b : 0 < D u v := by unfold D; positivity
  unfold confidence excess
  field_simp
  unfold D
  ring

theorem siblings {x u y : ℝ} (h : x-u=2*y) (hy : 0 < y) :
    excess x y u y = 2 ∧ 1-confidence x y u y ≤ 4*y^2 := by
  have e : excess x y u y = 2 := by
    unfold excess
    rw [h,sub_self]
    field_simp
    ring
  refine ⟨e,?_⟩
  rw [cost x y u y hy hy,e]
  have dx : 1 ≤ D x y := by unfold D; nlinarith [sq_nonneg x,sq_nonneg y]
  have du : 1 ≤ D u y := by unfold D; nlinarith [sq_nonneg u,sq_nonneg y]
  have px : 0 < D x y := by linarith
  have pu : 0 < D u y := by linarith
  calc
    _ = 4*y^2/(D x y * D u y) := by ring
    _ ≤ _ := div_le_self (by positivity) (one_le_mul_of_one_le_of_one_le dx du)

theorem survival (n : ℕ) (x y : ℝ) (h : y = 1 / 3^n) :
    D x y = 1+x^2+(1/9)^n := by
  rw [D,h,div_pow,div_pow,one_pow,one_pow,←pow_mul,mul_comm n 2,pow_mul]
  norm_num

theorem product_deficit {f : ℝ} (hf : 0 ≤ f) (hle : f ≤ 1) (N : ℕ) :
    1-f^N ≤ N*(1-f) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,Nat.cast_succ]
    have hn : f^n ≤ 1 := pow_le_one₀ hf hle
    nlinarith [mul_nonneg (sub_nonneg.mpr hn) (sub_nonneg.mpr hle)]

/-- The two-last-leaf estimate after the packing and fidelity inputs. -/
theorem copies {f h l k : ℝ} {N : ℕ} (hf : 0 ≤ f) (hle : f ≤ 1)
    (hpos : 0 < h) (lpos : 0 < l)
    (close : (1-f)*h ≤ l) (test : k ≤ 1-f^N) :
    k*h/l ≤ N := by
  apply (div_le_iff₀ lpos).mpr
  calc
    k*h ≤ (N*(1-f))*h := mul_le_mul_of_nonneg_right
      (test.trans (product_deficit hf hle N)) hpos.le
    _ = (N:ℝ)*((1-f)*h) := by ring
    _ ≤ N*l := mul_le_mul_of_nonneg_left close (by positivity)

#print axioms copies
#print axioms probability
#print axioms branch
#print axioms complete
#print axioms invariant
#print axioms cost
#print axioms siblings
end
end TreeRecord
