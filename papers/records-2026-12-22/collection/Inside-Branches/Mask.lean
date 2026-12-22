import Fork
noncomputable section
namespace Mask

abbrev Query := List (Bool × Bool)

def cost : Query → ℕ
| [] => 0
| (x,y)::w => x.toNat+y.toNat+cost w

def pair (p : ℝ) (x y : Bool) :=
  if x then (if y then 2*p-1 else 0) else (if y then 0 else 1 : ℝ)

def tested (p : ℝ) : Query → ℝ
| [] => 1
| (x,y)::w => pair p x y * tested p w

def spin (x : Bool) (s : ℝ) : ℝ := if x then s else 1

theorem average (p : ℝ) (x y : Bool) :
    pair p x y =
      (p/2)*(spin x 1*spin y 1+spin x (-1)*spin y (-1))+
      ((1-p)/2)*(spin x 1*spin y (-1)+spin x (-1)*spin y 1) := by
  cases x <;> cases y <;> norm_num [pair,spin]
  ring

theorem shape (w : Query) :
    (∀ p, tested p w = 0) ∨
      ∃ j, cost w = 2*j ∧ ∀ p, tested p w = (2*p-1)^j := by
  induction w with
  | nil => exact Or.inr ⟨0,rfl,fun _ => by simp [tested]⟩
  | cons xy w ih =>
    obtain ⟨x,y⟩ := xy
    rcases ih with h|⟨j,e,f⟩
    · left; intro p; rw [tested,h,mul_zero]
    cases x <;> cases y
    · exact Or.inr ⟨j,by simp [cost,e],fun p => by simp [tested,pair,f]⟩
    · left; intro p; simp [tested,pair]
    · left; intro p; simp [tested,pair]
    · refine Or.inr ⟨j+1,by simp [cost,e]; omega,?_⟩
      intro p; simp [tested,pair,f,pow_succ,mul_comm]

variable {I : Type*} [Fintype I]
def matching (p w : I → ℝ) (r : ℕ) : Prop :=
  ∀ j : ℕ, j ≤ r → ∑ i, w i*(2*p i-1)^j = 0

def moment (p w : I → ℝ) (orientation : ℝ) (endpoint : Bool) (q : Query) :=
  ∑ i, (if endpoint then orientation*w i else |w i|) * tested (p i) q

theorem hidden (p w : I → ℝ) {r : ℕ} (h : matching p w r)
    (endpoint : Bool) (q : Query) (limit : endpoint.toNat + cost q ≤ 2*r+2) :
    moment p w 1 endpoint q = moment p w (-1) endpoint q := by
  cases endpoint
  · rfl
  · rcases shape q with a|⟨j,e,f⟩
    · simp [moment,a]
    · have eq := h j (by simp only [Bool.toNat_true] at limit; omega)
      simp [moment,f,neg_mul,eq]

def output (p w : I → ℝ) (orientation v : ℝ) (d : ℕ) :=
  ∑ i, Fork.sweep v (p i) (orientation*w i) d

theorem effect (p w : I → ℝ) (v : ℝ) (d : ℕ) :
    output p w 1 v d - output p w (-1) v d =
      2 * ∑ i, w i*(Fork.gain v (p i))^d := by
  unfold output
  rw [← Finset.sum_sub_distrib,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [Fork.passage,Fork.passage]
  ring

end Mask

#print axioms Mask.average
#print axioms Mask.shape
#print axioms Mask.hidden
#print axioms Mask.effect
