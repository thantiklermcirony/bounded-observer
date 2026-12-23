import Mathlib

/- Exact core for a source-blind four-mode experiment.
   A phase exponent d denotes exp(-i π d/4). -/
namespace R46.Free

def m : Fin 4 → ℕ := ![52,16,8,4]
def n : Fin 4 → ℕ := ![53,19,13,11]
def levels (x : Bool) := if x then n else m

theorem spectrum (i : Fin 4) :
    n i ^ 2 = 105 + m i ^ 2 ∧ n i = m i + 2*i.val+1 ∧ m i % 4 = 0 := by
  decide +revert

def phase (t z : ℕ) (i : Fin 4) : ℕ := t*m i + 2*z*i.val

theorem propagate (t z : ℕ) (x : Bool) (i : Fin 4) :
    phase t z i + levels x i = phase (t+1) (z+x.toNat) i + x.toNat := by
  have h := (spectrum i).2.1
  cases x <;> simp [phase,levels,h] <;> ring

theorem sameReader (z : ℕ) (i : Fin 4) :
    phase 3 z i % 8 = phase 1 z i % 8 := by
  have h := (spectrum i).2.2
  unfold phase
  omega

-- At equal times the common phase cancels. The unnormalized overlap
-- is the sum of four characters. Use exact fourth roots of unity.
def root (n : ℕ) : ℂ :=
  match n%4 with
  | 0 => 1
  | 1 => -Complex.I
  | 2 => -1
  | _ => Complex.I

theorem orthogonal (a b : Fin 4) :
    (∑ j : Fin 4, root ((4+a.val-b.val)*j.val)) =
      if a=b then (4 : ℂ) else 0 := by
  fin_cases a <;> fin_cases b <;>
    norm_num [Fin.sum_univ_four,root]

theorem collision {E : Type*} (U V : E → E) (comm : Function.Commute U V)
    (start : E) : U (V start) = V (U start) := comm start

theorem noSecondReader {E : Type*} (U V : E → E) (comm : Function.Commute U V)
    (start : E) (read : E → Bool) :
    ¬(read (U (V start)) = false ∧ read (V (U start)) = true) := by
  rw [comm start]
  simp

theorem record (x fault : Bool) :
    let y := (x != fault).toNat
    let middle := y + x.toNat
    let last := middle + x.toNat
    middle % 2 = fault.toNat ∧
    last < 4 ∧ last / 2 = x.toNat ∧ last % 2 = y := by
  decide +revert

theorem whole (x fault : Bool) (i : Fin 4) :
    let y := (x != fault).toNat
    let z := y + 2*x.toNat
    phase 0 0 i + levels x i = phase 1 x.toNat i + x.toNat ∧
    (phase 1 y i + 2*levels x i)%8 = (phase 1 z i + 2*x.toNat)%8 ∧
    z / 2 = x.toNat ∧ z % 2 = y := by
  decide +revert

#print axioms spectrum
#print axioms propagate
#print axioms sameReader
#print axioms orthogonal
#print axioms collision
#print axioms noSecondReader
#print axioms record
#print axioms whole
end R46.Free
