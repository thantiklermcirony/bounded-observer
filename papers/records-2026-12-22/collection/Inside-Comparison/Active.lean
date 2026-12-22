import Flow
noncomputable section
open Flow
namespace Active

def product (a b c d : ℝ) := (a*c + b*d)/2
def branch (x y : ℝ) (w : List Bool) := weight x y w / (x+y)^w.length
def sham (x y : ℝ) (u v : List Bool) :=
  product (branch x y u) (branch y x u) (branch x y v) (branch y x v)
def swap (x y : ℝ) (u v : List Bool) :=
  product (branch x y u) (branch y x u) (branch y x v) (branch x y v)

theorem pair (a b c d : ℝ) :
    product a b c d - product a b d c = (a-b)*(c-d)/2 := by
  unfold product
  ring

theorem unswitched (x y : ℝ) (u v : List Bool) :
    path x y (u ++ v) = sham x y u v := by
  simp only [path,sham,branch,product,weight,List.count_append,List.length_append,
    pow_add,add_comm y x,div_eq_mul_inv,mul_inv_rev]
  ring

theorem contrast {x y : ℝ} (hx : 0 < x) (hy : 0 < y) (w : List Bool) :
    branch x y w - branch y x w = 2*path x y w*(2*post x y w - 1) := by
  obtain ⟨a,b⟩ := positive hx hy w
  unfold branch path post
  rw [add_comm y x]
  field_simp
  ring

theorem reversal {x y : ℝ} (hx : 0 < x) (hy : 0 < y)
    (u v : List Bool) :
    path x y (u ++ v) - swap x y u v =
      2 * path x y u * path x y v * (2*post x y u-1) * (2*post x y v-1) := by
  rw [unswitched,sham,swap,pair,contrast hx hy,contrast hx hy]
  ring

def tv {I : Type*} [Fintype I] (a b : I → ℝ) := (∑ i, |a i - b i|) / 2

theorem advantage {I J : Type*} [Fintype I] [Fintype J] (a b : I → ℝ) (c d : J → ℝ) :
    (∑ i, ∑ j, |product (a i) (b i) (c j) (d j) - product (a i) (b i) (d j) (c j)|) / 2
      = tv a b * tv c d := by
  simp only [pair,abs_div,abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 2),
    ← Finset.sum_div,← Finset.mul_sum,← Finset.sum_mul,tv]
  ring

/-- Numerator of the signed majority advantage at 16/25. -/
def score (k : ℕ) : ℤ :=
  ∑ j ∈ Finset.range (k+1),
    (if k < 2*j then 1 else if 2*j < k then -1 else 0 : ℤ) *
    k.choose j * 16^j * 9^(k-j)

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2000000 in
theorem twelve :
    (∀ j : ℕ, 1 ≤ j → j < 12 → score j * score (12-j) ≤ score 5 * score 7) ∧
    (25:ℤ)^12 + score 5 * score 7 = 10 * 7643290444985837 := by
  constructor
  · intro j hj hk
    interval_cases j <;> decide
  · decide

end Active

#print axioms Active.pair
#print axioms Active.unswitched
#print axioms Active.contrast
#print axioms Active.reversal
#print axioms Active.advantage
#print axioms Active.twelve
