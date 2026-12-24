import Bridge

namespace BO99.Minimum
open Matrix InsideKernel.Reconstruction
noncomputable section
abbrev Vec := Fin 5 → ℝ
abbrev Five := Matrix (Fin 5) (Fin 5) ℝ

def measured : Five := !![1910,-8,-8,-6,-78;
                          25,-1914,28,-13,58;
                          40,-1,-1905,-32,-60;
                          891,-272,-180,961,1136;
                          1546,-403,-130,-1618,-935]

def cost (x : Vec) := 6*(x 0^2+x 1^2+x 2^2+x 3^2)+x 4^2
def allowance (v : Vec) := 98304*(2*(v 0^2+v 1^2+v 2^2+v 3^2)+4*v 4^2)

set_option maxHeartbeats 2400000 in
theorem measured_gap (v : Vec) (hv : v ≠ 0) :
    allowance v < cost (measured *ᵥ v) := by
  let a := v 0 + (-53395/627364)*(v 1) + (-426985/7214686)*(v 2) +
    (319711/3607343)*(v 3) + (1863983/14429372)*(v 4)
  let b := v 1 + (-11391979722/2319304708549)*(v 2) +
    (-57387177784/2319304708549)*(v 3) + (-190491499715/2319304708549)*(v 4)
  let c := v 2 + (-2800567344711343968/192859165292215554047)*(v 3) +
    (-1727982824159931529/192859165292215554047)*(v 4)
  let d := v 3 + (7728939661948860078490940/7759547193557197601621083)*(v 4)
  have ident : cost (measured *ᵥ v) - allowance v =
      28858744*a^2 + 6957914125647/313682*b^2 + 1157154991753293324282/53344008296627*c^2 +
      1489833061162981939511247936/192859165292215554047*d^2 +
      40073685424395667178468258520/7759547193557197601621083*(v 4)^2 := by
    simp [cost,allowance,measured,Matrix.mulVec,dotProduct,Fin.sum_univ_succ,a,b,c,d]
    ring
  rw [← sub_pos, ident]
  by_contra! h
  have z4 : v 4 = 0 := by
    by_contra ne
    have hp := sq_pos_of_ne_zero ne
    exact (not_lt.mpr h) (by positivity)
  have zd : d = 0 := by
    by_contra ne
    have hp := sq_pos_of_ne_zero ne
    exact (not_lt.mpr h) (by positivity)
  have zc : c = 0 := by
    by_contra ne
    have hp := sq_pos_of_ne_zero ne
    exact (not_lt.mpr h) (by positivity)
  have zb : b = 0 := by
    by_contra ne
    have hp := sq_pos_of_ne_zero ne
    exact (not_lt.mpr h) (by positivity)
  have za : a = 0 := by
    by_contra ne
    have hp := sq_pos_of_ne_zero ne
    exact (not_lt.mpr h) (by positivity)
  simp [d,z4] at zd
  simp [c,z4,zd] at zc
  simp [b,z4,zd,zc] at zb
  simp [a,z4,zd,zc,zb] at za
  apply hv
  funext i
  fin_cases i <;> simp [za,zb,zc,zd,z4]

theorem positive (x : Vec) (h : x ≠ 0) : 0 < cost x ∧ 0 < allowance x := by
  by_cases h0 : x 0 ≠ 0
  · have h2 := sq_pos_of_ne_zero h0
    unfold cost allowance
    constructor <;> positivity
  by_cases h1 : x 1 ≠ 0
  · have h2 := sq_pos_of_ne_zero h1
    unfold cost allowance
    constructor <;> positivity
  by_cases h2 : x 2 ≠ 0
  · have hx := sq_pos_of_ne_zero h2
    unfold cost allowance
    constructor <;> positivity
  by_cases h3 : x 3 ≠ 0
  · have hx := sq_pos_of_ne_zero h3
    unfold cost allowance
    constructor <;> positivity
  have h4 : x 4 ≠ 0 := by
    intro he
    push Not at h0 h1 h2 h3
    apply h
    funext i
    fin_cases i <;> simp [h0,h1,h2,h3,he]
  have hx := sq_pos_of_ne_zero h4
  unfold cost allowance
  constructor <;> positivity

def admissible (M : Five) : Prop :=
  ∃ v : Vec, v ≠ 0 ∧
    (∀ w : Vec, cost (M *ᵥ v) * allowance w ≤ cost (M *ᵥ w) * allowance v) ∧
    cost ((measured - M) *ᵥ v) ≤ allowance v

theorem rank_floor {M : Five} (ok : admissible M) : M.det ≠ 0 := by
  intro zero
  obtain ⟨w,hw,hm⟩ := exists_mulVec_eq_zero_iff.mpr zero
  obtain ⟨v,hv,lo,h⟩ := ok
  have hm' : M *ᵥ v = 0 := by
    by_contra ne
    have small := lo w
    have c0 : cost 0 = 0 := by simp [cost]
    rw [hm,c0,zero_mul] at small
    exact (mul_pos (positive _ ne).1 (positive _ hw).2).not_ge small
  rw [sub_mulVec,hm',sub_zero] at h
  exact (measured_gap v hv).not_ge h

theorem rules_out_five {M : Five} (ok : admissible M) :
    ¬ Through 4 (fun i j => M i j) := by
  intro small
  exact rank_floor ok (through_iff_windows.mp small id id)

variable {I J S T : Type*} [Fintype I] [Fintype J] [Fintype S] [Fintype T]

theorem affine_limit (u : I → Fin 4 → ℝ) (z : J → ℝ) (w : J → Fin 4 → ℝ)
    (r : Fin 5 → I → ℝ) (c : Fin 5 → J → ℝ) (hr : ∀ i, ∑ a, r i a=0)
    (M : Five) (h : ∀ i j, M i j = ∑ a, ∑ b,
       r i a * (c j b * (z b + ∑ k, u a k * w b k))) : ¬ admissible M := by
  intro ok
  apply rules_out_five ok
  refine ⟨fun i k => ∑ a, r i a * u a k,fun k j => ∑ b, c j b * w b k, ?_⟩
  intro i j
  change M i j = ∑ k, (∑ a, r i a * u a k) * ∑ b, c j b * w b k
  rw [h]
  simp only [mul_add,Finset.sum_add_distrib]
  have hz : (∑ a, ∑ b, r i a * (c j b * z b)) = 0 := by
    simp_rw [← Finset.mul_sum]
    rw [← Finset.sum_mul,hr,zero_mul]
  rw [hz,zero_add]
  simp_rw [Finset.mul_sum,Finset.sum_mul]
  rw [Finset.sum_comm (s:=Finset.univ (α:=Fin 4)) (t:=Finset.univ (α:=J))]
  simp_rw [Finset.sum_comm (s:=Finset.univ (α:=Fin 4)) (t:=Finset.univ (α:=I))]
  rw [Finset.sum_comm (s:=Finset.univ (α:=J)) (t:=Finset.univ (α:=I))]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ =>
      Finset.sum_congr rfl fun k _ => ?_
  ring

open BO98.Certificate
theorem augmented (A B : Fin 5 → Two) (h : ∀ i, (A i).trace=0)
    (x y : Fin 5 → ℂ) :
    Through 4 (fun i j => trace (A i * B j) + x i * y j) := by
  refine ⟨fun i => ![A i 0 0,A i 0 1,A i 1 0,x i],
    fun k j => ![B j 0 0-B j 1 1,B j 1 0,B j 0 1,y j] k, ?_⟩
  intro i j
  have e := h i
  simp [Matrix.trace, Fin.sum_univ_succ] at e
  simp [Matrix.trace,Matrix.mul_apply,Fin.sum_univ_succ]
  linear_combination B j 1 1 * e

variable {D : Type*} [Monoid D] [StarMul D] {W : D → ℂ}
theorem original_with_one_extra (hw : Law W) (hd : W 1=2) (s : I → S → D) (m : J → T → D)
    (hn : ∀ i, ∑ a, W (star (s i a)*s i a)=1)
    (r : Fin 5 → I → ℂ) (c : Fin 5 → J → ℂ) (hr : ∀ i, ∑ a, r i a=0)
    (x y : Fin 5 → ℂ) (M : Five)
    (fit : ∀ i j, (M i j : ℂ) = (∑ a, ∑ b, r i a * (c j b *
       ∑ u, ∑ v, W (star (m b v*s a u)*(m b v*s a u)))) + x i * y j) :
    ¬ admissible M := by
  obtain ⟨P,E,hp,he⟩ := BO98.Bridge.table hw hd s m hn
  let A := fun i => ∑ a, r i a • P a
  let B := fun j => ∑ b, c j b • E b
  have ha : ∀ i, trace (A i)=0 := by
    intro i
    simp only [A,trace_sum,trace_smul,hp,smul_eq_mul,mul_one,hr]
  have eq : Complex.ofRealHom.mapMatrix M =
      Matrix.of (fun i j => trace (A i * B j) + x i * y j) := by
    ext i j : 1
    change (M i j : ℂ) = trace (A i * B j) + x i * y j
    unfold A B
    rw [Finset.sum_mul,trace_sum]
    simp_rw [Finset.mul_sum, trace_sum, Matrix.smul_mul, Matrix.mul_smul, trace_smul, smul_eq_mul, he]
    exact fit i j
  intro ok
  apply rank_floor ok
  apply Complex.ofReal_injective
  change Complex.ofRealHom M.det = Complex.ofRealHom 0
  rw [RingHom.map_det,map_zero,eq]
  exact through_iff_windows.mp (augmented A B ha x y) id id

#print axioms measured_gap
#print axioms positive
#print axioms rank_floor
#print axioms rules_out_five
#print axioms affine_limit
#print axioms augmented
#print axioms original_with_one_extra
end
end BO99.Minimum
