import Mathlib.Order.Monotone.Basic

namespace Pack389
variable {X : Type*} [LinearOrder X]

/-- Record an ordered list of detectable pairs. The next pair may start
at the previous endpoint. -/
inductive Fits (E : X → X → Prop) : X → X → ℕ → Prop
  | nil {a b} (h : a ≤ b) : Fits E a b 0
  | step {a x y b n} (lo : a ≤ x) (gap : x < y) (hit : E x y)
      (rest : Fits E y b n) : Fits E a b (n+1)

variable {E : X → X → Prop} {a b c d : X} {m n : ℕ}

theorem endpoints (f : Fits E a b n) : a ≤ b := by
  induction f with
  | nil h => exact h
  | step l g _ _ ih => exact l.trans (g.le.trans ih)

theorem earlier (f : Fits E b c n) (ab : a ≤ b) : Fits E a c n := by
  cases f with
  | nil h => exact .nil (ab.trans h)
  | step l g k e => exact .step (ab.trans l) g k e

theorem join (f : Fits E a b m) (h : Fits E b c n) : Fits E a c (m+n) := by
  induction f with
  | nil l => rw [Nat.zero_add]; exact earlier h l
  | step l g k _ ih =>
    rw [Nat.succ_add]
    exact .step l g k (ih h)

theorem divide (f : Fits E a c n) (ab : a ≤ b) (bc : b ≤ c) :
    ∃ s t, Fits E a b s ∧ Fits E b c t ∧ n ≤ s+t+1 := by
  induction f with
  | nil h => exact ⟨0,0,.nil ab,.nil bc,by omega⟩
  | @step a x y c k l g hit rest ih =>
    by_cases h : y ≤ b
    · obtain ⟨s,t,v,w,u⟩ := ih h bc
      exact ⟨s+1,t,.step l g hit v,w,by omega⟩
    · exact ⟨0,k,.nil ab,earlier rest (le_of_not_ge h),by omega⟩

theorem transport (f : Fits E a b n) (r : X → X) (ord : StrictMono r)
    (keep : ∀ x y, E x y → E (r x) (r y)) :
    Fits E (r a) (r b) n := by
  induction f with
  | nil h => exact .nil (ord.monotone h)
  | step l g hit _ ih => exact .step (ord.monotone l) (ord g) (keep _ _ hit) ih

def Best (E : X → X → Prop) (a b : X) (n : ℕ) : Prop :=
  Fits E a b n ∧ ∀ k, Fits E a b k → k ≤ n

theorem pull (r : X → X) (ord : StrictMono r)
    (onto : ∀ x y, r x ≤ y → ∃ z, r z = y)
    (keep : ∀ x y, E (r x) (r y) → E x y)
    (f : Fits E a b n) (ac : r c = a) (bd : r d = b) :
    Fits E c d n := by
  induction f generalizing c d with
  | nil h =>
    apply Fits.nil
    apply ord.le_iff_le.mp
    rwa [ac,bd]
  | @step a x y b n lo g k rest ih =>
    obtain ⟨u,rfl⟩ := onto c x (ac.symm ▸ lo)
    obtain ⟨v,rfl⟩ := onto u y g.le
    exact .step (ord.le_iff_le.mp (by rw [ac]; exact lo)) (ord.lt_iff_lt.mp g)
      (keep u v k) (ih rfl bd)

theorem move (r : X → X) (ord : StrictMono r)
    (onto : ∀ x y, r x ≤ y → ∃ z, r z = y)
    (keep : ∀ x y, E (r x) (r y) ↔ E x y) (h : Best E a b n) :
    Best E (r a) (r b) n := by
  exact ⟨transport h.1 r ord (fun _ _ => (keep _ _).mpr),
    fun k f => h.2 k (pull r ord onto (fun _ _ => (keep _ _).mp) f rfl rfl)⟩

theorem crossing {k : ℕ} (l : Best E a b m) (r : Best E b c n) (t : Best E a c k) :
    m+n ≤ k ∧ k ≤ m+n+1 := by
  obtain ⟨s,u,v,w,q⟩ := divide t.1 (endpoints l.1) (endpoints r.1)
  have i := l.2 s v
  have j := r.2 u w
  exact ⟨t.2 _ (join l.1 r.1),by omega⟩

theorem reflects {k : ℕ} (x : Best E a b m) (y : Best E a c n)
    (z : Best E b c (k+1)) : m < n := by
  have h := (crossing x z y).1
  omega

end Pack389
#print axioms Pack389.endpoints
#print axioms Pack389.earlier
#print axioms Pack389.join
#print axioms Pack389.divide
#print axioms Pack389.transport
#print axioms Pack389.pull
#print axioms Pack389.move
#print axioms Pack389.crossing
#print axioms Pack389.reflects
