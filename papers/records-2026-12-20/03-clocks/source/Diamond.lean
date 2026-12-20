import Mathlib

/-!
Two local updates may both add to the momentum of a shared neighbour.
Each reads only its own momentum, and changes only its own phase. This
proves the commutation step independently of the numerical method for
finding the increments. It assumes a deterministic local update function.
-/

namespace LocalCircuit

@[ext] structure State (V : Type*) where
  phase : V → ℝ
  momentum : V → ℝ

structure Gate (V : Type*) where
  centre : V
  window : Finset V
  inside : centre ∈ window
  increments : (ℝ × (↥window → ℝ)) → (ℝ × (V → ℝ))

variable {V : Type*} [DecidableEq V]

def read (g : Gate V) (z : State V) : ℝ × (↥g.window → ℝ) :=
  (z.momentum g.centre, fun i => z.phase i.val)

noncomputable def update (g : Gate V) (z : State V) : State V where
  phase i := z.phase i + if i = g.centre then (g.increments (read g z)).1 else 0
  momentum i := z.momentum i + if i ∈ g.window then (g.increments (read g z)).2 i else 0

theorem reads_unchanged {a b : Gate V} (ha : a.centre ∉ b.window)
    (hb : b.centre ∉ a.window) (z : State V) : read a (update b z) = read a z := by
  apply Prod.ext
  · simp [read, update, ha]
  · funext i
    have hi : i.val ≠ b.centre := fun h => hb (h ▸ i.property)
    simp [read, update, hi]

private theorem phase_step (g : Gate V) (z : State V) (i : V) :
    (update g z).phase i = z.phase i +
      if i = g.centre then (g.increments (read g z)).1 else 0 := rfl

private theorem momentum_step (g : Gate V) (z : State V) (i : V) :
    (update g z).momentum i = z.momentum i +
      if i ∈ g.window then (g.increments (read g z)).2 i else 0 := rfl

/-- Windows may overlap. Neither centre belongs to the other window. -/
theorem diamond {a b : Gate V} (ha : a.centre ∉ b.window)
    (hb : b.centre ∉ a.window) (z : State V) :
    update a (update b z) = update b (update a z) := by
  ext i <;> simp only [phase_step, momentum_step, reads_unchanged ha hb, reads_unchanged hb ha] <;> ring

noncomputable def execute (z : State V) (events : List (Gate V)) : State V :=
  events.foldl (fun s g => update g s) z

/-- Swapping adjacent independent events is safe in any larger schedule. -/
theorem schedule_swap {a b : Gate V} (ha : a.centre ∉ b.window)
    (hb : b.centre ∉ a.window) (z : State V) (before after : List (Gate V)) :
    execute z (before ++ a :: b :: after) = execute z (before ++ b :: a :: after) := by
  simp only [execute, List.foldl_append, List.foldl_cons]
  rw [diamond ha hb]

#print axioms reads_unchanged
#print axioms diamond
#print axioms schedule_swap
end LocalCircuit
