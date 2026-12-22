import OrbitRack
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge Rack NodeAverage RefTable OrbitRack
namespace FullPrice

variable {ι Y : Type*} [Fintype ι] [Fintype Y] [DecidableEq ι] [DecidableEq Y]
  {K h R n : ℕ} (e : (ι × Y × Fin K) ≃ Fin n) (y : Y) (t W : ℝ)

theorem row (hk : 0 < K) (i : ι) :
    average (bath e y t W) (frame e y) i = shift K (Fintype.card Y) (Fintype.card ι) t W := by
  unfold average mean
  rw [sumBy]
  simp only [logged,active,← Finset.mul_sum,Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,
    Fintype.card_fin,nsmul_eq_mul,← Finset.sum_div,Coefficients.centered hk,zero_div,add_zero]
  have kp : 0 < (K:ℝ) := by exact_mod_cast hk
  field_simp

variable [Nonempty ι]

theorem pays (hk : 0 < K) :
    bill (fair ι) (average (bath e y t W) (frame e y)) =
      minimum K (waste K (Fintype.card Y)) t W := by
  have ip : 0 < (Fintype.card ι:ℝ) := by exact_mod_cast Fintype.card_pos
  simp only [bill,fair,row e y t W hk,shift,log_div one_ne_zero ip.ne',log_one,Finset.sum_const,
    Finset.card_univ,nsmul_eq_mul]
  field_simp
  ring

variable (d : (ι × Y × Fin (h*R)) ≃ Fin n)

theorem fits (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) (w : 2*half (h*R) t ≤ W) :
    Room (bath d y t W) (frame d y) (fair ι) h R (waste (h*R) (Fintype.card Y)) t
      (shift (h*R) (Fintype.card Y) (Fintype.card ι) t W - half (h*R) t) W := by
  refine ⟨OrbitRack.clock y t W d hh hr ht,(OrbitRack.size d y).le,?_⟩
  intro j
  rw [logged]
  have z := spread d y t W ht w j
  constructor <;> linarith

end FullPrice

#print axioms FullPrice.row
#print axioms FullPrice.pays
#print axioms FullPrice.fits
