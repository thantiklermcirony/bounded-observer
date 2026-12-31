import Bell

namespace Inside525.Lab

open Finset

def triple (a b r c τ : ℝ) : Prop :=
  r + c = 1 ∧ ∃ x y z : ℝ, x+y+z=1 ∧
    |x-a| ≤ τ ∧ |y-b| ≤ τ ∧ |z-c| ≤ τ

def losses (r c τ : ℝ) (l : Fin 4 → ℝ) : Prop :=
  r + c = 1 ∧ ∀ i, ∃ x y : ℝ, x+y=1 ∧ |x-l i| ≤ τ ∧ |y-c| ≤ τ

noncomputable def mean (l : Fin 4 → ℝ) := (∑ i, l i)/4

theorem three (a b r c τ : ℝ) (h : triple a b r c τ) :
    |a+b-r| ≤ 3*τ := by
  obtain ⟨pair,x,y,z,s,t,u,v⟩ := h
  exact Bell.threeShifts a b c r x y z τ t u v pair s

theorem four (r c τ : ℝ) (l : Fin 4 → ℝ) (h : losses r c τ l) :
    |mean l - r| ≤ 2*τ := by
  have f (i : Fin 4) : |l i - r| ≤ 2*τ := by
    obtain ⟨x,y,s,t,u⟩ := h.2 i
    exact Bell.twoShifts (l i) r c x y τ t u h.1 s
  have lo := sum_le_sum (s := univ) (fun i _ => (abs_le.mp (f i)).1)
  have hi := sum_le_sum (s := univ) (fun i _ => (abs_le.mp (f i)).2)
  simp only [sum_sub_distrib,sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] at lo hi
  norm_num at lo hi
  unfold mean
  rw [abs_le]
  constructor <;> linarith

theorem experiment (r c : ℕ → ℝ) (τ : ℝ) (l u : Fin 4 → ℝ)
    (herald : 0 < r 20)
    (a : triple (r 1) (r 1) (r 2) (c 2) τ)
    (b : triple (r 2) (r 2) (r 4) (c 4) τ)
    (d : triple (r 4) (r 4) (r 8) (c 8) τ)
    (e : triple (r 8) (r 8) (r 16) (c 16) τ)
    (g : triple (r 16) (r 4) (r 20) (c 20) τ)
    (low : losses (r 1) (c 1) τ l) (high : losses (r 2) (c 2) τ u)
    (small : 191*τ < 2*r 20) :
    (3:ℝ)/4 < 1 - (mean l + mean u)/r 20 := by
  have h := Bell.operational r (mean l) (mean u) τ
    (three _ _ _ _ _ a) (three _ _ _ _ _ b) (three _ _ _ _ _ d)
    (three _ _ _ _ _ e) (three _ _ _ _ _ g)
    (four _ _ _ _ low) (four _ _ _ _ high) herald
  by_contra! h'
  exact not_le.mpr small (Bell.threshold _ _ _ herald h' h)

end Inside525.Lab

#print axioms Inside525.Lab.three
#print axioms Inside525.Lab.four
#print axioms Inside525.Lab.experiment
