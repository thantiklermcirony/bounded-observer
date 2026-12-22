import Convergence
noncomputable section
namespace Contact

def a (v : ℝ) := (1+v)/2
def b (v : ℝ) := (1-v)/2
def speed (v : ℝ) := (1+v^2)/2
def slow (v : ℝ) := (1-v^2)/2

theorem scales (v : ℝ) :
    a v + b v = 1 ∧ a v - b v = v ∧
    a v ^ 2 + b v ^ 2 = speed v ∧ 2 * a v * b v = slow v ∧
    speed v * Repair.up v = b v ^ 2 ∧ speed v * Repair.down v = a v ^ 2 ∧
    speed v * Repair.jump v = a v * b v ∧ speed v * Repair.align v = v := by
  unfold a b speed slow Repair.up Repair.down Repair.jump Repair.align
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> field_simp <;> ring

def drift (u d h l x r : ℝ) :=
  (d-u)/2*(l+r) - (u+d+2*h)/2*x - (u+d-2*h)/2*l*x*r

theorem table (u d h : ℝ) :
    drift u d h 1 1 1 = -2*u ∧ drift u d h 1 (-1) 1 = 2*d ∧
    drift u d h 1 1 (-1) = -2*h ∧ drift u d h 1 (-1) (-1) = 2*h ∧
    (∀ l x r, drift u d h (-l) (-x) (-r) = - drift u d h l x r) ∧
    ∀ l x r, drift u d h l x r = drift u d h r x l := by
  unfold drift
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> intros <;> ring

def one (u d h : ℝ) : Prop :=
  ∀ (I : Type) [Fintype I] (p l x r : I → ℝ),
    (∀ i, 0 ≤ p i) → ∑ i, p i = 1 →
    (∀ i, l i^2 = 1 ∧ x i^2 = 1 ∧ r i^2 = 1) →
    ∑ i, p i*l i = 0 → ∑ i, p i*x i = 0 → ∑ i, p i*r i = 0 →
    ∑ i, p i*drift u d h (l i) (x i) (r i) = 0

theorem linear (u d h : ℝ) (e : u+d = 2*h) (l x r : ℝ) :
    drift u d h l x r = (d-u)/2*(l+r) - (u+d)*x := by
  unfold drift
  rw [← e]
  ring

theorem witness (u d h : ℝ) :
    let l : Fin 4 → ℝ := ![1,1,-1,-1]
    let x : Fin 4 → ℝ := ![1,-1,1,-1]
    let r : Fin 4 → ℝ := ![1,-1,-1,1]
    (∑ i, (1/4:ℝ)*drift u d h (l i) (x i) (r i)) = -(u+d-2*h)/2 := by
  norm_num [drift,Fin.sum_univ_succ]
  ring

theorem closure (u d h : ℝ) : one u d h ↔ u+d = 2*h := by
  constructor
  · intro m
    have g := m (Fin 4) (fun _ => 1/4) ![1,1,-1,-1] ![1,-1,1,-1] ![1,-1,-1,1]
      (by intros; norm_num) (by norm_num)
      (by intro i; fin_cases i <;> norm_num)
      (by norm_num [Fin.sum_univ_succ]) (by norm_num [Fin.sum_univ_succ])
      (by norm_num [Fin.sum_univ_succ])
    rw [witness] at g
    linarith
  · intro e I _ p l x r _ _ _ L X R
    simp only [linear u d h e]
    have term (i : I) : p i*((d-u)/2*(l i+r i)-(u+d)*x i) =
        (d-u)/2*(p i*l i+p i*r i)-(u+d)*(p i*x i) := by ring
    simp only [term,Finset.sum_sub_distrib,← Finset.mul_sum,Finset.sum_add_distrib,L,R,X]
    ring

theorem unique (v t h : ℝ) :
    one (t * b v ^ 2) (t * a v ^ 2) h ↔ h = t * speed v / 2 := by
  rw [closure]
  unfold speed a b
  constructor <;> intro e <;> linarith

theorem selected (v t l x r : ℝ) :
    drift (t*b v^2) (t*a v^2) (t*speed v/2) l x r =
      t * (v/2*(l+r) - speed v*x) := by
  unfold drift a b speed
  ring

theorem rival (v : ℝ) :
    one (b v^2) (a v^2) (a v*b v) ↔ v = 0 := by
  rw [closure]
  unfold a b
  constructor
  · intro e; nlinarith
  · intro e; rw [e]; ring
end Contact

#print axioms Contact.scales
#print axioms Contact.table
#print axioms Contact.linear
#print axioms Contact.witness
#print axioms Contact.closure
#print axioms Contact.unique
#print axioms Contact.selected
#print axioms Contact.rival
