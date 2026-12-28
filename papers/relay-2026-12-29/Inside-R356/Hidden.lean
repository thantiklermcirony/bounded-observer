import Mathlib.Basic.Real.Basic

/-!
R356. Taylor words for a real skew nearest-neighbour path generator.
Sites are 0 through d, with real hop a k from k to k+1 and reverse hop -a k.
The only diagonal term in the generator is -i b at d. The initial matrix is
the projector at 0. Each derivative is followed by an arbitrary real mask.
Products of site signs form a subclass. No matrix exponential is used here.
-/

namespace Hidden356
noncomputable section

abbrev Plane := ℕ → ℕ → ℝ

structure Entry where
  re : Plane
  im : Plane

def launch : Entry :=
  ⟨fun x y => if x = 0 ∧ y = 0 then 1 else 0, fun _ _ => 0⟩

def hop (d : ℕ) (a : ℕ → ℝ) (f : Plane) (x y : ℕ) : ℝ :=
  (if 0 < x then a (x - 1) * f (x - 1) y else 0) -
  (if x < d then a x * f (x + 1) y else 0) +
  (if 0 < y then a (y - 1) * f x (y - 1) else 0) -
  (if y < d then a y * f x (y + 1) else 0)

def tag (d : ℕ) (b : ℝ) (x y : ℕ) : ℝ :=
  b * ((if y = d then 1 else 0) - (if x = d then 1 else 0))

def mask (d : ℕ) (s : Plane) (x y : ℕ) : ℝ :=
  if x ≤ d ∧ y ≤ d then s x y else 0

def step (d : ℕ) (a : ℕ → ℝ) (b : ℝ) (s : Plane) (f : Entry) : Entry where
  re x y := mask d s x y * (hop d a f.re x y - tag d b x y * f.im x y)
  im x y := mask d s x y * (hop d a f.im x y + tag d b x y * f.re x y)

/-- The head is the last mask applied. One list entry per derivative. -/
def run (d : ℕ) (a : ℕ → ℝ) (b : ℝ) : List Plane → Entry
  | [] => launch
  | s :: ss => step d a b s (run d a b ss)

variable (d : ℕ) (a : ℕ → ℝ) (b : ℝ)

theorem hop_eq (f g : Plane) (x y : ℕ)
    (h : ∀ u v, x+y ≤ u+v+1 → u+v ≤ x+y+1 → f u v = g u v) :
    hop d a f x y = hop d a g x y := by
  unfold hop
  rw [h (x-1) y (by omega) (by omega), h (x+1) y (by omega) (by omega),
      h x (y-1) (by omega) (by omega), h x (y+1) (by omega) (by omega)]

theorem hop_zero (f : Plane) (x y : ℕ)
    (h : ∀ u v, x+y ≤ u+v+1 → u+v ≤ x+y+1 → f u v = 0) :
    hop d a f x y = 0 := by
  rw [hop_eq d a f (fun _ _ => 0) x y h]
  simp [hop]

theorem support (ss : List Plane) (x y : ℕ) (h : ss.length < x+y) :
    (run d a b ss).re x y = 0 ∧ (run d a b ss).im x y = 0 := by
  induction ss generalizing x y with
  | nil =>
    have hn : ¬ (x = 0 ∧ y = 0) := by simp only [List.length_nil] at h; omega
    simp [run, launch, hn]
  | cons s ss ih =>
    rw [List.length_cons] at h
    have z := ih x y (by omega)
    have zr := hop_zero d a (run d a b ss).re x y
      (fun u v p _ => (ih u v (by omega)).1)
    have zi := hop_zero d a (run d a b ss).im x y
      (fun u v p _ => (ih u v (by omega)).2)
    simp only [run, step, zr, zi, z.1, z.2, mul_zero, sub_zero, add_zero, and_self]

theorem im_early (ss : List Plane) (x y : ℕ) (h : ss.length+x+y < 2*d+1) :
    (run d a b ss).im x y = 0 := by
  induction ss generalizing x y with
  | nil => rfl
  | cons s ss ih =>
    rw [List.length_cons] at h
    have zi := hop_zero d a (run d a b ss).im x y
      (fun u v _ q => ih u v (by omega))
    have zt : tag d b x y * (run d a b ss).re x y = 0 := by
      by_cases touches : x = d ∨ y = d
      · rw [(support d a b ss x y (by omega)).1, mul_zero]
      · have hx : x ≠ d := by omega
        have hy : y ≠ d := by omega
        simp [tag, hx, hy]
    simp only [run, step, zi, zt, add_zero, mul_zero]

theorem re_early (ss : List Plane) (x y : ℕ) (h : ss.length+x+y < 2*d+2) :
    (run d a b ss).re x y = (run d a 0 ss).re x y := by
  induction ss generalizing x y with
  | nil => rfl
  | cons s ss ih =>
    rw [List.length_cons] at h
    have same := hop_eq d a (run d a b ss).re (run d a 0 ss).re x y
      (fun u v _ q => ih u v (by omega))
    have zi := im_early d a b ss x y (by omega)
    simp only [run, step, same, zi, tag, zero_mul, mul_zero]

theorem invisible (c : ℝ) (ss : List Plane) (h : ss.length ≤ 2*d+1) :
    (run d a b ss).re 0 0 = (run d a c ss).re 0 0 := by
  exact (re_early d a b ss 0 0 (by omega)).trans
    (re_early d a c ss 0 0 (by omega)).symm

/-- Chronological site sign masks. Identity masks cover repeated derivatives
within one flight. Arbitrary real site factors suffice for the lower bound. -/
def record (d : ℕ) (a : ℕ → ℝ) (b : ℝ) (ls : List (ℕ → ℝ)) : ℝ :=
  (run d a b (ls.reverse.map (fun s x y => s x * s y))).re 0 0

theorem path_invisible (c : ℝ) (ls : List (ℕ → ℝ)) (h : ls.length < 2*(d+1)) :
    record d a b ls = record d a c ls := by
  apply invisible
  rw [List.length_map, List.length_reverse]
  omega

end
end Hidden356

#print axioms Hidden356.hop_eq
#print axioms Hidden356.hop_zero
#print axioms Hidden356.support
#print axioms Hidden356.im_early
#print axioms Hidden356.re_early
#print axioms Hidden356.invisible
#print axioms Hidden356.path_invisible
