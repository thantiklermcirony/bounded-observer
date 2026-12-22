import Prepare
noncomputable section
open Prepare
namespace Room

/-- r = 1/n. The two moment conditions come from stationarity of the
number of middle sites and its square on each conserved shell. -/
structure Shell (r d x v pair : ℝ) : Prop where
  total : |d| ≤ 1
  mean : 0 ≤ x ∧ x ≤ 1
  variance : 0 ≤ v
  pairs : pair ≤ 1/4
  first : imbalance d x = r*x-3*v/4
  second : (1/2-r)*v ≤ 2*r*pair

theorem gap {d x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    |x-y|/2 ≤ |imbalance d x-imbalance d y| := by
  have e : imbalance d x-imbalance d y = (x-y)*(1/2+3*(x+y)/4) := by
    unfold imbalance
    ring
  rw [e,abs_mul,div_eq_mul_one_div]
  exact mul_le_mul_of_nonneg_left (le_trans (by linarith) (le_abs_self _)) (abs_nonneg _)

theorem finite {r d x v pair : ℝ} (hr : 0 ≤ r) (hn : r ≤ 1/8)
    (h : Shell r d x v pair) : |x-target d| ≤ 2*r := by
  obtain ⟨eq,y,_⟩ := root h.total
  have a := gap (d := d) h.mean.1 y
  rw [eq,sub_zero,h.first] at a
  have b : 3*v/4 ≤ r := by
    nlinarith [h.second,mul_le_mul_of_nonneg_right hn h.variance,
      mul_le_mul_of_nonneg_left h.pairs hr]
  have c : |r*x-3*v/4| ≤ r := by
    rw [abs_le]
    constructor <;> nlinarith [h.variance,h.mean.1,h.mean.2]
  linarith

theorem lipschitz {d m : ℝ} (hd : |d| ≤ 1) (hm : |m| ≤ 1) :
    |target d-target m| ≤ |d-m| := by
  obtain ⟨a,b,_⟩ := root hd
  obtain ⟨c,e,_⟩ := root hm
  have g := gap (d := d) b e
  have t : imbalance d (target d)-imbalance d (target m) = (m-d)*(m+d)/4 := by
    unfold imbalance at *
    linarith
  rw [t,abs_div,abs_mul,abs_of_pos (by norm_num : (0:ℝ) < 4),abs_sub_comm m d] at g
  have z : |m+d| ≤ 2 := by linarith [abs_add_le m d]
  linarith [mul_le_mul_of_nonneg_left z (abs_nonneg (d-m))]

def slope (m : ℝ) := 1/2 + 3*target m/2

theorem tangent {d m r x : ℝ} (hd : |d| ≤ 1) (hm : |m| ≤ 1)
    (h : |x-target d| ≤ 2*r) :
    (d-m)^2/4 - 2*r*slope m ≤ slope m*(target m-x)-m*(d-m)/2 ∧
    slope m*(target m-x)-m*(d-m)/2 ≤ (d-m)^2+2*r*slope m := by
  obtain ⟨a,_,_⟩ := root hd
  obtain ⟨b,y,z⟩ := root hm
  have e : slope m*(target m-target d)-m*(d-m)/2 =
      3*(target d-target m)^2/4 + (d-m)^2/4 := by
    unfold imbalance at a b
    unfold slope
    linarith
  have s : 0 ≤ slope m ∧ slope m ≤ 1 := by unfold slope; constructor <;> linarith
  have l : |slope m*(x-target d)| ≤ 2*r*slope m := by
    rw [abs_mul,abs_of_nonneg s.1]
    rw [mul_comm (2*r)]
    exact mul_le_mul_of_nonneg_left h s.1
  have k := pow_le_pow_left₀ (abs_nonneg _) (lipschitz hd hm) 2
  rw [sq_abs,sq_abs] at k
  obtain ⟨u,w⟩ := abs_le.mp l
  constructor <;> linarith [sq_nonneg (target d-target m)]


/-- For random conserved shells, the only persistent obstruction to
the mean prediction in this model is variance of the conserved density. -/
theorem pooled {ι : Type*} [Fintype ι] (p d x v b : ι → ℝ) {m r : ℝ}
    (hp : ∀ i, 0 ≤ p i) (hw : ∑ i, p i = 1)
    (hm : |m| ≤ 1) (hc : ∑ i, p i*(d i-m) = 0)
    (hr : 0 ≤ r) (hn : r ≤ 1/8) (h : ∀ i, Shell r (d i) (x i) (v i) (b i)) :
    let V := ∑ i, p i*(d i-m)^2
    let E := target m - ∑ i, p i*x i
    V/4-2*r ≤ E ∧ E ≤ 2*V+2*r := by
  intro V E
  let F := fun i => slope m*(target m-x i)-m*(d i-m)/2
  have t (i : ι) := tangent (h i).total hm (finite hr hn (h i))
  have q : ∑ i, p i*F i = slope m * E := by
    calc
      _ = ∑ i, (slope m*target m*p i - slope m*(p i*x i) - (m/2)*(p i*(d i-m))) :=
        Finset.sum_congr rfl fun _ _ => by unfold F; ring
      _ = _ := by
        rw [Finset.sum_sub_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
            ← Finset.mul_sum,← Finset.mul_sum,hw,hc]
        unfold E
        ring
  have l : V/4-2*r*slope m ≤ slope m*E := by
    rw [← q]
    calc
      _ = ∑ i, (p i*(d i-m)^2/4 - p i*(2*r*slope m)) := by
        rw [Finset.sum_sub_distrib,← Finset.sum_div,← Finset.sum_mul,hw,one_mul]
      _ ≤ _ := Finset.sum_le_sum fun i _ => by
        unfold F
        linarith [mul_le_mul_of_nonneg_left (t i).1 (hp i)]
  have u : slope m*E ≤ V+2*r*slope m := by
    rw [← q]
    calc
      _ ≤ ∑ i, (p i*(d i-m)^2+p i*(2*r*slope m)) := Finset.sum_le_sum fun i _ => by
        unfold F
        linarith [mul_le_mul_of_nonneg_left (t i).2 (hp i)]
      _ = _ := by rw [Finset.sum_add_distrib,← Finset.sum_mul,hw,one_mul]
  obtain ⟨_,a,c⟩ := root hm
  have low : 1/2 ≤ slope m := by unfold slope; linarith
  have high : slope m ≤ 1 := by unfold slope; linarith
  have var : 0 ≤ V := Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  constructor
  · apply le_of_mul_le_mul_left _ (show 0 < slope m by linarith)
    nlinarith [mul_le_mul_of_nonneg_left high var]
  · apply le_of_mul_le_mul_left _ (show 0 < slope m by linarith)
    nlinarith [mul_le_mul_of_nonneg_left low var]


def up (d t : ℝ) := ((1-t)^2-d^2)/4
def down (r t : ℝ) := t*(t-r)
def flow (r d t : ℝ) (f : ℝ → ℝ) :=
  up d t * (f (t+2*r)-f t) + down r t * (f (t-2*r)-f t)

/-- Stationarity in weak form. No independent draws within a group. -/
theorem stationarity {ι : Type*} [Fintype ι] (p t : ι → ℝ) {r d x : ℝ}
    (hp : ∀ i, 0 ≤ p i) (hw : ∑ i, p i = 1) (h : ∀ i, 0 ≤ t i ∧ t i ≤ 1)
    (hx : ∑ i, p i*(t i-x) = 0) (rangeX : 0 ≤ x ∧ x ≤ 1)
    (hr : 0 < r) (hd : |d| ≤ 1)
    (stat : ∀ f, ∑ i, p i * flow r d (t i) f = 0) :
    Shell r d x (∑ i, p i*(t i-x)^2) (∑ i, p i*up d (t i)) := by
  refine ⟨hd,rangeX,Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _),?_,?_,?_⟩
  · calc
      _ ≤ ∑ i, p i*(1/4) := Finset.sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (by unfold up; nlinarith [(h i).1,(h i).2,sq_nonneg d]) (hp i)
      _ = _ := by rw [← Finset.sum_mul,hw,one_mul]
  · let a := 1/2 + 3*x/2-r
    have eq : 0 = ∑ i, ((imbalance d x-r*x)*p i + a*(p i*(t i-x)) +
        (3/4)*(p i*(t i-x)^2)) := by
      rw [← stat (fun u => -u/(2*r))]
      apply Finset.sum_congr rfl
      intro i _
      unfold flow up down imbalance a
      field_simp
      ring
    rw [Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,
      ← Finset.mul_sum,hw,hx] at eq
    linarith
  · let a := imbalance d x - r*x
    have z : ∑ i, ((1/2-r)*(p i*(t i-x)^2) + a*(p i*(t i-x)) -
        (2*r)*(p i*up d (t i))) ≤ 0 := by
      rw [← stat (fun u => -(u-x)^2/(4*r)-(u-x)/2)]
      apply Finset.sum_le_sum
      intro i _
      have eq : p i * flow r d (t i) (fun u => -(u-x)^2/(4*r)-(u-x)/2) =
          ((1/2-r)*(p i*(t i-x)^2)+a*(p i*(t i-x))-(2*r)*(p i*up d (t i))) +
          3/4*p i*(t i+x)*(t i-x)^2 := by
        unfold flow up down a imbalance
        field_simp
        ring
      rw [eq]
      exact le_add_of_nonneg_right (mul_nonneg
        (mul_nonneg (mul_nonneg (by norm_num) (hp i)) (add_nonneg (h i).1 rangeX.1)) (sq_nonneg _))
    rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,
      ← Finset.mul_sum,hx,mul_zero,add_zero] at z
    exact sub_nonpos.mp z

end Room

#print axioms Room.gap
#print axioms Room.finite
#print axioms Room.lipschitz
#print axioms Room.tangent
#print axioms Room.pooled
#print axioms Room.stationarity
