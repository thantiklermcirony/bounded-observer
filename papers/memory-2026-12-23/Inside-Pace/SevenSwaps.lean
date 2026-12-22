import EchoGuard
noncomputable section
open Real
namespace SevenSwaps

abbrev Label := Fin 3
abbrev Room := Label × Label × Label

def swap (x : Room) : Room := match x with
  | (0,1,1) => (0,0,2)
  | (0,0,2) => (0,1,1)
  | (1,0,1) => (0,2,0)
  | (0,2,0) => (1,0,1)
  | (1,1,0) => (2,0,0)
  | (2,0,0) => (1,1,0)
  | (1,1,1) => (0,1,2)
  | (0,1,2) => (1,1,1)
  | (1,1,2) => (0,2,2)
  | (0,2,2) => (1,1,2)
  | (1,2,1) => (2,0,2)
  | (2,0,2) => (1,2,1)
  | (2,1,1) => (2,2,0)
  | (2,2,0) => (2,1,1)
  | r => r

def weight (i : Label) : ℕ := if i = 0 then 25 else if i = 1 then 20 else 16
def mass (r : Room) : ℕ := weight r.1 * weight r.2.1 * weight r.2.2
def level (x : ℝ) (i : Label) := if i = 0 then (0:ℝ) else if i = 1 then 1 else x
def energy (x : ℝ) (r : Room) := level x r.1 + level x r.2.1 + level x r.2.2

theorem involution : Function.Involutive swap := by
  unfold Function.Involutive
  decide

theorem preserves : ∀ r : Room, mass (swap r) = mass r := by decide

theorem norm : ∑ r : Room, mass r = 61^3 := by
  simp only [Fintype.sum_prod_type,Fin.sum_univ_succ,Finset.univ_eq_empty,Finset.sum_empty,
    Nat.add_zero]
  decide

theorem weightMoved : ∑ r : Room, (if swap r = r then 0 else mass r) = 114400 := by
  simp only [Fintype.sum_prod_type,Fin.sum_univ_succ,Finset.univ_eq_empty,Finset.sum_empty,
    Nat.add_zero]
  decide

theorem response (x t : ℝ) (r : Room) :
    (mass r:ℝ) * sin (t*(energy x (swap r)-energy x r)/2)^2 =
    ((if swap r = r then 0 else mass r : ℕ):ℝ) * sin (t*(x-2)/2)^2 := by
  by_cases eq : swap r = r
  · simp [eq]
  simp only [eq, ↓reduceIte]
  have gap : energy x (swap r)-energy x r = x-2 ∨ energy x (swap r)-energy x r = -(x-2) := by
    rcases r with ⟨i,j,k⟩
    fin_cases i <;> fin_cases j <;> fin_cases k <;>
      first | exact (eq rfl).elim | norm_num [swap,energy,level]
    all_goals first | left; ring1 | right; ring1
  rcases gap with hp | hm
  · rw [hp]
  · rw [hm,mul_neg,neg_div,sin_neg,neg_sq]

def probability (x t : ℝ) :=
   (∑ r : Room, (mass r:ℝ)*sin (t*(energy x (swap r)-energy x r)/2)^2) / 61^3

theorem curve (x t : ℝ) :
    probability x t = (114400/226981)*sin (t*(x-2)/2)^2 := by
  simp only [probability,response]
  rw [← Finset.sum_mul,← Nat.cast_sum,weightMoved]
  push_cast
  ring

theorem contrast : probability 2 π = 0 ∧ probability 3 π = 114400/226981 ∧
    1/2 < probability 3 π := by
  norm_num [curve,sin_pi_div_two]

end SevenSwaps

#print axioms SevenSwaps.involution
#print axioms SevenSwaps.preserves
#print axioms SevenSwaps.norm
#print axioms SevenSwaps.weightMoved
#print axioms SevenSwaps.response
#print axioms SevenSwaps.curve
#print axioms SevenSwaps.contrast
