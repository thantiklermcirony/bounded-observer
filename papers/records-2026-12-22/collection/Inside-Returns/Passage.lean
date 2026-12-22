import ReadBack
noncomputable section
open Function Finset
namespace Passage
abbrev State (V : Type*) := V → Bool
abbrev Pay (V : Type*) := State V → ℝ
variable {V : Type*} [DecidableEq V]

def bit (j : V) (x : State V) : ℝ := if x j then 1 else -1
def flat (i : V) (f : Pay V) : Prop := ∀ x, f (update x i false) = f (update x i true)
def rise (i : V) (f : Pay V) : Prop := ∀ x, f (update x i false) < f (update x i true)
def draw (p : V → Pay V) (i : V) (f : Pay V) (x : State V) :=
  (1-p i x)*f (update x i false) + p i x*f (update x i true)
def mix (p a b : ℝ) := (1-p)*a + p*b

omit [DecidableEq V] in
theorem between {p q a b c d : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1)
    (u : a ≤ c) (w : b ≤ d) (l : p ≤ q) (z : c ≤ d) :
    mix p a b ≤ mix q c d := by
  calc
    _ ≤ mix p c d := add_le_add (mul_le_mul_of_nonneg_left u (sub_nonneg.mpr hq))
      (mul_le_mul_of_nonneg_left w hp)
    _ ≤ _ := by unfold mix; nlinarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr z)]

omit [DecidableEq V] in
theorem better {p q a b c d : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1)
    (u : a ≤ c) (w : b ≤ d) (l : p < q) (z : c < d) :
    mix p a b < mix q c d := by
  have m := between hp hq u w (le_refl p) z.le
  unfold mix at *
  nlinarith [mul_pos (sub_pos.mpr l) (sub_pos.mpr z)]

theorem upd {x y : State V} (h : x ≤ y) (i : V) {a b : Bool} (e : a ≤ b) :
    update x i a ≤ update y i b := by
  intro j
  by_cases u : j = i
  · subst j; simpa using e
  · simpa [Function.update_of_ne u] using h j

variable [Fintype V]
structure Rule (G : SimpleGraph V) where
  p : V → Pay V
  w : V → ℝ
  a : ℝ
  prob : ∀ i x, 0 < p i x ∧ p i x < 1
  mono : ∀ i, Monotone (p i)
  near : ∀ i j, G.Adj i j → rise i (p j)
  far : ∀ i j, ¬ G.Adj i j → flat i (p j)
  pos : ∀ i, 0 < w i
  idle : 0 ≤ a
  total : a + ∑ i, w i = 1

variable {G : SimpleGraph V} (t : Rule G)

def move (f : Pay V) (x : State V) :=
  t.a * f x + ∑ i, t.w i * draw t.p i f x

def run (j : V) : ℕ → Pay V
| 0 => bit j
| k+1 => move t (run j k)

theorem monotone_draw {f : Pay V} (h : Monotone f) (i : V) :
    Monotone (draw t.p i f) := by
  intro x y hxy
  exact between (t.prob i x).1.le (t.prob i x).2.le
    (h (upd hxy i le_rfl)) (h (upd hxy i le_rfl)) (t.mono i hxy)
    (h (upd (le_refl y) i (by decide)))

theorem monotone_run (j : V) (n : ℕ) : Monotone (run t j n) := by
  induction n with
  | zero =>
    intro x y h
    have r := h j
    simp only [run,bit]
    cases ex : x j <;> cases ey : y j <;> norm_num
    rw [ex,ey] at r
    exact (by decide : ¬ (true ≤ false)) r
  | succ n ih =>
    intro x y h
    exact add_le_add (mul_le_mul_of_nonneg_left (ih h) t.idle)
      (sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (monotone_draw t ih i h) (t.pos i).le)

theorem travel {i j : V} (p : G.Walk i j) :
    rise i (run t j p.length) := by
  induction p with
  | nil => intro x; simp [run,bit]
  | @cons i u j h p ih =>
    intro x
    have xy : update x i false ≤ update x i true := upd le_rfl i (by decide)
    have m := monotone_run t j p.length
    rw [SimpleGraph.Walk.length_cons,run,move,move]
    apply add_lt_add_of_le_of_lt (mul_le_mul_of_nonneg_left (m xy) t.idle)
    apply Finset.sum_lt_sum (fun l _ =>
      mul_le_mul_of_nonneg_left (monotone_draw t m l xy) (t.pos l).le)
    refine ⟨u,mem_univ u,mul_lt_mul_of_pos_left ?_ (t.pos u)⟩
    exact better (t.prob u _).1.le (t.prob u _).2.le
      (m (upd xy u le_rfl)) (m (upd xy u le_rfl)) (t.near i u h x) (ih _)

theorem early (j : V) (n : ℕ) (i : V) (h : ∀ p : G.Walk i j, n < p.length) :
    flat i (run t j n) := by
  induction n generalizing i with
  | zero =>
    have e : j ≠ i := by
      rintro rfl
      simpa using h .nil
    intro x
    simp [run,bit,e]
  | succ n ih =>
    have d := ih i (fun p => lt_trans (Nat.lt_succ_self n) (h p))
    intro x
    rw [run,move,move,d]
    congr 1
    apply Finset.sum_congr rfl
    intro u _
    by_cases a : G.Adj i u
    · have f := ih u (fun p => by
        have v := h (.cons a p)
        simpa using v)
      have uv : u ≠ i := a.ne.symm
      unfold draw
      rw [f,f,Function.update_comm uv.symm,Function.update_comm uv.symm,d]
      ring
    · unfold draw
      rw [t.far _ _ a x]
      by_cases ueq : u = i
      · subst u; simp
      · simp only [Function.update_comm (Ne.symm ueq)]
        rw [d,d]

end Passage

#print axioms Passage.between
#print axioms Passage.better
#print axioms Passage.upd
#print axioms Passage.monotone_draw
#print axioms Passage.monotone_run
#print axioms Passage.travel
#print axioms Passage.early
