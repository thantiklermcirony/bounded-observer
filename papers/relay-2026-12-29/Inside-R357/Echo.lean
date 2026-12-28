import Gram
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Echo357
open Gram357
noncomputable section

def centre (a : ℝ) (b : ℂ) :=
  (a:ℂ)*((a:ℂ)^2*(L a:ℂ)+2*(L a:ℂ)*B a b-(B a b)^2)

def budget (p q e : ℝ) := (1-p)^2+p^2-(q+e)/2
def defect (p q s : ℝ) := (1-p)*(1-s)-(p-q)^2

theorem polar (a : ℝ) (b : ℂ) :
    budget (a^2) (‖b‖^2) (‖b-2*(a:ℂ)^2‖^2) = δ a b := by
  simp only [budget,δ,L,B,←Complex.normSq_eq_norm_sq]
  simp only [Complex.normSq_apply,
    pow_two,Complex.sub_re,Complex.sub_im,Complex.mul_re,Complex.mul_im,
    Complex.ofReal_re,Complex.ofReal_im,Complex.re_ofNat,Complex.im_ofNat]
  ring

theorem balance (a : ℝ) (b : ℂ) :
    ‖centre a b‖^2 + L a * (a^2-‖b‖^2)^2 = (L a-δ a b)^2 := by
  simp only [centre,δ,L,B,←Complex.normSq_eq_norm_sq]
  simp only [Complex.normSq_apply,
    pow_two,Complex.sub_re,Complex.sub_im,Complex.add_re,Complex.add_im,
    Complex.mul_re,Complex.mul_im, Complex.ofReal_re,Complex.ofReal_im,
    Complex.re_ofNat,Complex.im_ofNat,
    zero_mul,mul_zero,sub_zero,add_zero,zero_add]
  ring

theorem sandwich {X Y l d t : ℝ} (hx : 0 ≤ X) (hy : 0 ≤ Y)
    (hl : 0 < l) (hd : 0 ≤ d) (hld : d ≤ l)
    (h : X^2+l*t^2=(l-d)^2) (lo : Y - X ≤ d) (hi : X - Y ≤ d) :
    0 ≤ l^2-Y^2-l*t^2 ∧ l^2-Y^2-l*t^2 ≤ 4*l*d-2*d^2 := by
  have hX : X ≤ l-d := by
    nlinarith [mul_nonneg hl.le (sq_nonneg t)]
  have sum : X+Y ≤ 2*l-d := by linarith
  have prod := mul_le_mul_of_nonneg_right sum hd
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right lo (add_nonneg hx hy)]
  · nlinarith [mul_le_mul_of_nonneg_right hi (add_nonneg hx hy)]

theorem test {a : ℝ} {b c : ℂ} (hl : 0 < L a) (feasible : disk a b c) :
    0 ≤ defect (a^2) (‖b‖^2) (‖c‖^2) ∧
    defect (a^2) (‖b‖^2) (‖c‖^2) ≤ 4*budget (a^2) (‖b‖^2) (‖b-2*(a:ℂ)^2‖^2) := by
  rcases feasible with ⟨hd,dist⟩
  change ‖(L a : ℂ)*c-centre a b‖ ≤ δ a b at dist
  have low := (norm_sub_norm_le _ _).trans dist
  rw [norm_sub_rev] at dist
  have high := (norm_sub_norm_le _ _).trans dist
  have hld : δ a b ≤ L a := by
    have u : L a ≤ 1 := by unfold L; nlinarith
    unfold δ
    nlinarith [sq_nonneg ‖B a b‖]
  obtain ⟨one,two⟩ := sandwich (norm_nonneg _) (norm_nonneg _) hl hd hld
    (balance a b) low high
  have equiv : L a * defect (a^2) (‖b‖^2) (‖c‖^2) =
      L a ^ 2 - ‖(L a:ℂ)*c‖^2 - L a * (a^2-‖b‖^2)^2 := by
    rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hl]
    unfold L defect
    ring
  rw [←equiv] at one two
  rw [polar]
  constructor
  · exact nonneg_of_mul_nonneg_right one hl
  · apply le_of_mul_le_mul_left _ hl
    nlinarith [sq_nonneg (δ a b)]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def flip (v u : E) : E := u - (2*inner ℂ v u) • v

theorem intervene (U : E →ₗᵢ[ℂ] E) (v : E) :
    inner ℂ v (U (flip v (U v))) =
      inner ℂ v (U (U v)) - 2*(inner ℂ v (U v))^2 := by
  rw [flip,map_sub,map_smul,inner_sub_right,inner_smul_right]
  ring

theorem four_readings (U : E →ₗᵢ[ℂ] E) {v : E} {a : ℝ}
    (hv : ‖v‖=1) (h : inner ℂ v (U v) = a) (pos : 0 < L a) :
    let p := ‖inner ℂ v (U v)‖^2
    let q := ‖inner ℂ v (U (U v))‖^2
    let s := ‖inner ℂ v (U (U (U v)))‖^2
    let e := ‖inner ℂ v (U (flip v (U v)))‖^2
    0 ≤ defect p q s ∧ defect p q s ≤ 4*budget p q e := by
  dsimp only
  rw [intervene,h,Complex.norm_real,Real.norm_eq_abs,sq_abs]
  exact test pos (orbit U hv h pos)


/-- D is positive for every contracted two-phase mode with nonzero launch weight. -/
theorem contraction (h a t : ℝ) :
    defect (1-h*(1-a)) (1-h*(1-a^2+t^2)) (1-h*(1-a^3+3*a*t^2)) =
    h^2*(1-a^2-t^2)*(1-a+t^2) := by
  unfold defect
  ring

theorem separation {h a t e : ℝ} (hh : 0 < h) (ha : a < 1)
    (loss : a^2+t^2 < 1)
    (echo : budget (1-h*(1-a)) (1-h*(1-a^2+t^2)) e = 0) :
    ¬ (defect (1-h*(1-a)) (1-h*(1-a^2+t^2)) (1-h*(1-a^3+3*a*t^2)) ≤
        4*budget (1-h*(1-a)) (1-h*(1-a^2+t^2)) e) := by
  rw [echo,contraction,mul_zero,not_le]
  exact mul_pos (mul_pos (sq_pos_of_pos hh) (by linarith)) (by nlinarith)

theorem excluded : ¬ (defect (47/200) (773/1250) (460621/1000000) ≤
    4*budget (47/200) (773/1250) (53/80)) := by
  norm_num [defect,budget]

end
end Echo357

#print axioms Echo357.polar
#print axioms Echo357.balance
#print axioms Echo357.sandwich
#print axioms Echo357.test
#print axioms Echo357.intervene
#print axioms Echo357.four_readings
#print axioms Echo357.contraction
#print axioms Echo357.separation
#print axioms Echo357.excluded
