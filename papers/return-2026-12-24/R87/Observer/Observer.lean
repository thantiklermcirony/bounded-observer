import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Choose

/- A finite private-state bound for an embedded predictor.
Physical feasibility of the encoder and the supply of test choices are extra hypotheses. -/
namespace Observer
variable {H I X O M : Type}

structure Lab (H I X O : Type) where
  outside : H → X
  answer : H → O
  step : H → I → H

variable (L : Lab H I X O)
def future (h : H) : List I → X × O
  | [] => (L.outside h, L.answer h)
  | i :: w => future (L.step h i) w

abbrev Family (x : X) := {f : List I → X × O // ∃ h : H, L.outside h = x ∧ future L h = f}

structure Model (M : Type) where
  memory : H → M
  read : X × M → O
  update : X × M → I → X × M
  correct : ∀ h, read (L.outside h, memory h) = L.answer h
  next : ∀ h i, update (L.outside h, memory h) i =
    (L.outside (L.step h i), memory (L.step h i))

theorem enough (D : Model L M) {h k : H} (e : (L.outside h, D.memory h) =
    (L.outside k, D.memory k)) : future L h = future L k := by
  funext w
  induction w generalizing h k with
  | nil =>
    simp only [future]
    exact Prod.ext (congrArg (fun p : X × M => p.1) e) ((D.correct h).symm.trans
      ((congrArg D.read e).trans (D.correct k)))
  | cons i w ih =>
    simp only [future]
    apply ih
    rw [← D.next,← D.next,e]

theorem necessity (D : Model L M) (x : X) : Nonempty (Family L x ↪ M) := by
  choose rep hr hf using fun f : Family L x => f.property
  refine ⟨⟨fun f => D.memory (rep f), ?_⟩⟩
  intro f g eq
  apply Subtype.ext
  rw [← hf f, ← hf g]
  exact enough L D (Prod.ext ((hr f).trans (hr g).symm) eq)

theorem distinction {h k : H} (e : future L h = future L k) (i : I) :
    future L (L.step h i) = future L (L.step k i) := by
  funext w
  simpa only [future] using congrFun e (i::w)

theorem sufficient [Nonempty H] (fits : ∀ x, Nonempty (Family L x ↪ M)) :
    Nonempty (Model L M) := by
  classical
  let enc := fun x => Classical.choice (fits x)
  let h₀ := Classical.choice (inferInstance : Nonempty H)
  let defaultLabel := enc (L.outside h₀) ⟨future L h₀,h₀,rfl,rfl⟩
  let code := fun (x : X) (f : List I → X × O) =>
    if p : ∃ h : H, L.outside h = x ∧ future L h = f then enc x ⟨f,p⟩ else defaultLabel
  let mem := fun h => code (L.outside h) (future L h)
  let loc := fun h => (L.outside h, mem h)
  have back : ∀ h k, loc h = loc k → future L h = future L k := by
    intro h k he
    have a : L.outside h = L.outside k := congrArg Prod.fst he
    have b : mem h = mem k := congrArg Prod.snd he
    dsimp only [mem] at b
    rw [a] at b
    dsimp only [code] at b
    rw [dite_eq_left ⟨h,a,rfl⟩,dite_eq_left ⟨k,rfl,rfl⟩] at b
    exact congrArg Subtype.val ((enc _).injective b)
  have forward : ∀ h k, future L h = future L k → loc h = loc k := by
    intro h k he
    have a : L.outside h = L.outside k := congrArg Prod.fst (congrFun he [])
    dsimp only [loc,mem]
    simp only [a,he]
  let rep := Function.invFun loc
  have prior (h : H) : future L (rep (loc h)) = future L h :=
    back _ _ (Function.invFun_eq ⟨h,rfl⟩)
  refine ⟨⟨mem,fun m => L.answer (rep m),fun m i => loc (L.step (rep m) i),?_,?_⟩⟩
  · intro h
    exact congrArg Prod.snd (congrFun (prior h) [])
  · intro h i
    exact forward _ _ (distinction L (prior h) i)

theorem memory_iff [Nonempty H] :
    Nonempty (Model L M) ↔ ∀ x, Nonempty (Family L x ↪ M) :=
  ⟨fun ⟨d⟩ => necessity L d,sufficient L⟩


theorem count_iff [Nonempty H] [Fintype M] [∀ x, Fintype (Family L x)] :
    Nonempty (Model L M) ↔ ∀ x, Fintype.card (Family L x) ≤ Fintype.card M := by
  rw [memory_iff]
  exact ⟨fun h x => by
    obtain ⟨e⟩ := h x
    exact Fintype.card_le_of_injective e e.injective,
    fun h x => Function.Embedding.nonempty_of_card_le (h x)⟩

theorem identified [Nonempty H] {V : Type} (q : H → V) :
    (∃ g : (List I → X × O) → V, ∀ h, q h = g (future L h)) ↔
    ∀ h k, future L h = future L k → q h = q k := by
  constructor
  · rintro ⟨g,e⟩ h k r
    rw [e h,e k,r]
  · intro f
    refine ⟨fun t => q (Function.invFun (future L) t), fun h => ?_⟩
    exact f _ _ (Function.invFun_eq ⟨h,rfl⟩).symm

theorem choiceNeedsMemory (D : Model L M) {h k : H}
    (obs : L.outside h = L.outside k) (w : List I)
    (diff : future L h w ≠ future L k w) : D.memory h ≠ D.memory k := by
  intro e
  exact diff (congrFun (enough L D (Prod.ext obs e)) w)

theorem exposedContrary (say : Bool → Bool)
    (respond : ∀ p, say p = !p) : ¬ ∃ p, say p = p := by
  rintro ⟨p,h⟩
  rw [respond] at h
  cases p <;> contradiction

end Observer
#print axioms Observer.enough
#print axioms Observer.necessity
#print axioms Observer.distinction
#print axioms Observer.sufficient
#print axioms Observer.memory_iff
#print axioms Observer.count_iff
#print axioms Observer.identified
#print axioms Observer.choiceNeedsMemory
#print axioms Observer.exposedContrary
