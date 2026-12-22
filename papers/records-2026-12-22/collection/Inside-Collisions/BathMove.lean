import Contact
noncomputable section
open Contact
namespace BathMove

abbrev Pair := Bool × Bool
def even (x : Pair) : Bool := x.1 == x.2
def turn (x : Pair) : Pair := (x.2,x.1)

def collide (x y : Pair) (c : Bool) : Pair × Pair :=
  if even y then
    if even x then (y,x)
    else if c then (turn x,y) else (x,y)
  else (x,y)

def energy (x : Pair) : ℕ := x.1.toNat + x.2.toNat

theorem reversible (x y : Pair) (c : Bool) :
    let z := collide x y c
    collide z.1 z.2 c = (x,y) ∧
    energy z.1 + energy z.2 = energy x + energy y ∧
    even z.1 = even x ∧ even z.2 = even y := by
  rcases x with ⟨i,j⟩
  rcases y with ⟨k,l⟩
  cases i <;> cases j <;> cases k <;> cases l <;> cases c <;> decide

def weight (v : ℝ) (i : Bool) := if i then b v else a v

def prob (v : ℝ) (x : Pair) :=
  ∑ i : Bool, ∑ j : Bool, ∑ c : Bool,
    if (collide x (i,j) c).1 = x then (0:ℝ) else weight v i * weight v j / 2

theorem physical (v : ℝ) :
    prob v (false,false) = b v^2 ∧ prob v (true,true) = a v^2 ∧
    prob v (false,true) = speed v/2 ∧ prob v (true,false) = speed v/2 := by
  refine ⟨?_,?_,?_,?_⟩ <;> norm_num [prob,Fintype.sum_bool,collide,even,turn,weight,a,b,speed] <;> ring

theorem fresh (v : ℝ) :
    (∑ i : Bool, ∑ j : Bool, if even (i,j) then weight v i * weight v j else 0) = speed v ∧
    one (prob v (false,false)) (prob v (true,true)) (prob v (false,true)) := by
  obtain ⟨u,d,h,_⟩ := physical v
  constructor
  · norm_num [Fintype.sum_bool,even,weight,a,b,speed]; ring
  · rw [u,d,h,closure]
    unfold a b speed
    ring

/-- In a reversible population contact on two bath bits, self transitions on the
nondegenerate sectors fix the up/down budget. -/
theorem ceiling {v u d : ℝ} (hu : u ≤ b v ^ 2) (hd : d ≤ a v ^ 2) :
    u+d ≤ speed v ∧ (u+d = speed v ↔ u = b v ^ 2 ∧ d = a v ^ 2) := by
  have l := (scales v).2.2.1
  refine ⟨by linarith,?_⟩
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨r,s⟩; linarith
end BathMove

#print axioms BathMove.reversible
#print axioms BathMove.physical
#print axioms BathMove.fresh
#print axioms BathMove.ceiling
