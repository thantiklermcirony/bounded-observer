import Fork
noncomputable section
open Matrix Fork
namespace Questions

def wire (v : ℝ) := v*rho v
def reset (v : ℝ) := gain v ((1-v)/2)
def cell (v : ℝ) (q bit : Bool) : ℝ :=
  if q then reset v else if bit then wire v else v
def dual (v : ℝ) (bit q : Bool) : ℝ :=
  (if bit then (if q then v else -reset v)
    else (if q then -wire v else reset v))/(reset v*(v-wire v))

theorem available {v : ℝ} (h : 0 < v) (k : v < 1) :
    0 < reset v ∧ wire v < v := by
  have a : 0 < rho v := by
    unfold rho
    exact div_pos (by nlinarith) (by positivity)
  have b : rho v < 1 := by
    unfold rho
    rw [div_lt_one (by positivity : 0 < 1+3*v^2)]
    nlinarith
  constructor
  · unfold reset gain
    have r : 0 < (1-v)/2 := by linarith
    exact mul_pos h (add_pos (by linarith) (mul_pos a r))
  · unfold wire
    exact (mul_lt_of_lt_one_right h b)

theorem invert {v : ℝ} (h : 0 < v) (k : v < 1) (q r : Bool) :
    ∑ b : Bool, cell v q b * dual v b r = if q = r then 1 else 0 := by
  obtain ⟨a,l⟩ := available h k
  have j := sub_pos.mpr l
  cases q <;> cases r <;> norm_num [Fintype.sum_bool,cell,dual] <;> field_simp <;> ring

abbrev Word (d : ℕ) := Fin d → Bool
def rows (v : ℝ) (d : ℕ) : Matrix (Word d) (Word d) ℝ :=
  fun q b => ∏ i, cell v (q i) (b i)
def recover (v : ℝ) (d : ℕ) : Matrix (Word d) (Word d) ℝ :=
  fun b r => ∏ i, dual v (b i) (r i)

theorem full {v : ℝ} (h : 0 < v) (k : v < 1) (d : ℕ) :
    rows v d * recover v d = 1 := by
  ext q r
  rw [Matrix.mul_apply,Matrix.one_apply]
  simp only [rows,recover,← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : Fin d => Bool)
    (fun i b => cell v (q i) b * dual v b (r i))]
  simp only [invert h k]
  by_cases e : q = r
  · subst r; simp
  · rw [ite_eq_right e]
    obtain ⟨i,u⟩ := Function.ne_iff.mp e
    exact Finset.prod_eq_zero (Finset.mem_univ i) (ite_eq_right u)

theorem many {v : ℝ} (h : 0 < v) (k : v < 1) (d : ℕ) :
    LinearIndependent ℝ (rows v d).row ∧ Fintype.card (Word d) = 2^d := by
  constructor
  · apply Matrix.linearIndependent_rows_of_det_ne_zero
    have a := congrArg Matrix.det (full h k d)
    rw [Matrix.det_mul,Matrix.det_one] at a
    intro t
    rw [t,zero_mul] at a
    norm_num at a
  · simp [Word]
end Questions

#print axioms Questions.available
#print axioms Questions.invert
#print axioms Questions.full
#print axioms Questions.many
