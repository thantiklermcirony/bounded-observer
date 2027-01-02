import Mathlib
/- Rounded outward at 10^32. The hypotheses about the ODE enclosures are external. -/
namespace Intervals
set_option maxHeartbeats 2500000
set_option maxRecDepth 12000

def phase : Fin 6 → ℕ × ℕ :=
  ![(3382138836422250369144038739208, 3382138836422250370835846026228),
    (3382215656781937830718112916446, 3382215656781937832310580513253),
    (3382241449298508824211436527382, 3382241449298508825770845439980),
    (3382293313283188719321740779431, 3382293313283188720815083967586),
    (3382371807542097629891299656540, 3382371807542097631285647653914),
    (3382451141203024473857848313709, 3382451141203024475153314210059)]

def adjusted : Fin 6 → ℕ × ℕ :=
  ![(7160915272321427610765455789947, 7161015853210780964346634375315),
    (7177532789265840934524210665300, 7177631479810038374548675741812),
    (7183076479368711984060299971321, 7183174539216920701341705210465),
    (7194170529640262085829667674995, 7194267327256627549372478520436),
    (7210828016129535058950137994954, 7210922918376022979950946272208),
    (7227504777288810825400444112899, 7227597781861620571731466952822)]

def binary : Fin 6 → ℕ × ℕ :=
  ![(49823122660072360865846455442298, 49824220504749069581162286927720),
    (49875212463850005307681147967788, 49876300712806037314425042059486),
    (49892565292217101371141810341332, 49893650348099519771844014819548),
    (49927254930100539756595095183236, 49928333608210985097199244492698),
    (49979248455265704471081505647940, 49980317587960611875365785414614),
    (50031191469721345773441421326446, 50032251082969157945660197764627)]

abbrev Table := Fin 6 → ℕ × ℕ

def sep (b : Table) (e : ℕ) (i j : Fin 6) : Prop :=
  (b i).2+2*e < (b j).1 ∨ (b j).2+2*e < (b i).1

instance (b : Table) (e : ℕ) (i j : Fin 6) : Decidable (sep b e i j) := by
  unfold sep
  infer_instance

theorem durations : ∀ i j : Fin 6, i ≠ j → sep phase (1289*10^22) i j := by decide
theorem precision : ∀ i : Fin 6, (phase i).2 < (phase i).1+17*10^11 := by decide
theorem nearest : (phase 2).2 < (phase 1).1+258*10^23 := by decide
theorem normalized : ∀ i j : Fin 6, i ≠ j → sep adjusted (27*10^26) i j := by decide
theorem physical : ∀ i j : Fin 6, i ≠ j → sep binary (81*10^26) i j := by decide

def fits (b : Table) (e : ℕ) (i : Fin 6) (x : ℝ) : Prop :=
   (↑(b i).1:ℝ) - e ≤ x ∧ x ≤ (↑(b i).2:ℝ) + e

theorem unique {b : Table} {e : ℕ} {i j : Fin 6} {x : ℝ}
    (h : ∀ k l : Fin 6, k ≠ l → sep b e k l) (u : fits b e i x) (v : fits b e j x) :
    i=j := by
  by_contra hn
  rcases h i j hn with a | a
  · have t : (↑(b i).2 : ℝ)+2*↑e < ↑(b j).1 := by exact_mod_cast a
    linarith [u.2,v.1]
  · have t : (↑(b j).2 : ℝ)+2*↑e < ↑(b i).1 := by exact_mod_cast a
    linarith [v.2,u.1]

theorem dephased {I : Type*} [Fintype I]
    (p : I → ℝ) (m : I → Fin 6 → ℝ)
    (closed : ∀ i, ∑ j, m i j=1) (norm : ∑ i, p i=1) :
    (∑ j, ∑ i, p i*m i j)/6=(1:ℝ)/6 := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.mul_sum,closed,mul_one,norm]

theorem variance (w d : ℝ) (positive : 0 < d) (short : d < 258/10^9)
    (limit : Real.pi / 2 ≤ w*d) : 6000000 < w := by
  by_contra! bad
  have h := mul_le_mul_of_nonneg_right bad positive.le
  linarith [Real.pi_gt_d2]

end Intervals
#print axioms Intervals.durations
#print axioms Intervals.precision
#print axioms Intervals.nearest
#print axioms Intervals.normalized
#print axioms Intervals.physical
#print axioms Intervals.unique
#print axioms Intervals.dephased
#print axioms Intervals.variance
