import BoundedObserver.Flow

/-! A delayed binary observation. The state space S has no imposed
coordinates or dimension. Mixing below concerns observable expectations. -/
namespace Delayed
open Real
noncomputable section
variable {S : Type*}

structure Test (z y : S → ℝ) : Prop where
  bounded : ∀ s, -1 ≤ z s ∧ z s ≤ 1
  high : ∃ s, z s = 1
  low : ∃ s, z s = -1
  output : ∀ s, -1 ≤ y s ∧ y s ≤ 1
  entire : (∃ s, y s = 1) ∧ (∃ s, y s = -1)
  sufficient : ∀ s t, z s = z t → y s = y t
  mix : ∀ s t (p : ℝ), 0 ≤ p → p ≤ 1 → ∃ r,
    z r = p*z s + (1-p)*z t ∧ y r = p*y s + (1-p)*y t

theorem either_sign {z y : S → ℝ} (h : Test z y) :
    (∀ s, y s = z s) ∨ (∀ s, y s = -z s) := by
  obtain ⟨a,ha⟩ := h.high
  obtain ⟨b,hb⟩ := h.low
  have line : ∀ s, 2*y s = (1+z s)*y a + (1-z s)*y b := by
    intro s
    obtain ⟨r,u,v⟩ := h.mix a b ((1+z s)/2) (by linarith [(h.bounded s).1])
      (by linarith [(h.bounded s).2])
    have sa : z r = z s := by rw [u,ha,hb]; ring
    rw [← h.sufficient r s sa,v]
    ring
  have extreme (w : S → ℝ) (hw : ∀ s, -1 ≤ w s ∧ w s ≤ 1)
      (hl : ∀ s, 2*w s = (1+z s)*w a + (1-z s)*w b)
      (reach : ∃ s, w s = 1) : w a = 1 ∨ w b = 1 := by
    obtain ⟨s,hs⟩ := reach
    by_contra! ne
    have ua := lt_of_le_of_ne (hw a).2 ne.1
    have ub := lt_of_le_of_ne (hw b).2 ne.2
    have ps : 0 ≤ 1+z s := by linarith [(h.bounded s).1]
    have ms : 0 ≤ 1-z s := by linarith [(h.bounded s).2]
    rcases ps.eq_or_lt with eq | lt
    · nlinarith [hl s]
    · nlinarith [hl s,mul_pos lt (sub_pos.mpr ua),mul_nonneg ms (sub_pos.mpr ub).le]
  have top := extreme y h.output line h.entire.1
  have bot := extreme (fun s => -y s) (fun s => ⟨by linarith [(h.output s).2],
    by linarith [(h.output s).1]⟩)
    (fun s => by linarith [line s])
    (by obtain ⟨s,hs⟩ := h.entire.2; exact ⟨s,by simp [hs]⟩)
  rcases top with t|t <;> rcases bot with l|l
  · linarith
  · left
    intro s
    have e := line s
    rw [t,show y b = -1 by linarith] at e
    linarith
  · right
    intro s
    have e := line s
    rw [t,show y a = -1 by linarith] at e
    linarith
  · linarith

def Action (u z : S → ℝ) (R P : S → S) : Prop :=
  ∀ s, z (R s) = u s ∧ z (P s) = u s ∧ u (R s) = z s ∧ u (P s) = -z s

theorem forced {z : S → ℝ} {A B : S → S}
    (delay : ∀ s, z (A s) = z (B s))
    (a : Test z (fun s => z (A (A s))))
    (b : Test z (fun s => z (A (B s))))
    (diff : ∃ s, z (A (A s)) ≠ z (A (B s))) :
    Action (z ∘ A) z A B ∨ Action (z ∘ A) z B A := by
  obtain ⟨s,hs⟩ := diff
  rcases either_sign a with ha|ha <;> rcases either_sign b with hb|hb
  · exact (hs ((ha s).trans (hb s).symm)).elim
  · exact Or.inl fun x => ⟨rfl,(delay x).symm,ha x,hb x⟩
  · exact Or.inr fun x => ⟨(delay x).symm,rfl,hb x,ha x⟩
  · exact (hs ((ha s).trans (hb s).symm)).elim

def mix (R P : S → S) (f : ℝ) (y : S → ℝ) (s : S) :=
  (1+f)/2*y (R s) + (1-f)/2*y (P s)

variable {u z : S → ℝ} {R P : S → S}

theorem paired (h : Action u z R P) (f : ℝ) (s : S) :
    mix R P f u s = f*z s ∧ mix R P f z s = u s := by
  obtain ⟨a,b,c,d⟩ := h s
  unfold mix
  rw [a,b,c,d]
  constructor <;> ring

/-- The common rate multiplies the difference of the one-event average
    and the present expectation. This is the clock premise. -/
def Clock (R P : S → S) (M f : ℝ) (x : ℝ → S) (t : ℝ) (y : S → ℝ) :=
  HasDerivAt (fun s => y (x s)) (M * (mix R P f y (x t) - y (x t))) t

def ratio (u z : S → ℝ) (x : ℝ → S) (t : ℝ) := u (x t)/z (x t)

theorem drift (h : Action u z R P) {M f t : ℝ} {x : ℝ → S}
    (a : Clock R P M f x t u) (b : Clock R P M f x t z) (nz : z (x t) ≠ 0) :
    HasDerivAt (ratio u z x) (M*(f-ratio u z x t ^2)) t := by
  unfold Clock at a b
  unfold ratio
  obtain ⟨j,k⟩ := paired h f (x t)
  rw [j] at a
  rw [k] at b
  refine (a.div b nz).congr_deriv ?_
  field_simp
  ring

theorem rapidity (h : Action u z R P) {M c t : ℝ} {x : ℝ → S}
    (a : Clock R P M (c^2) x t u) (b : Clock R P M (c^2) x t z)
    (nz : z (x t) ≠ 0) (lo : -c < ratio u z x t) (hi : ratio u z x t < c) :
    HasDerivAt (fun s => BoundedObserver.rapc c (ratio u z x s)) (M*c) t :=
  BoundedObserver.flow_is_translation lo hi (drift h a b nz)

theorem deadline (h : Action u z R P) {M a i j T : ℝ} {x : ℝ → S}
    (hM : 0 < M) (ha : 0 < a)
    (ini : ratio u z x 0 = √i) (exit : ratio u z x T = -√j)
    (run : ∀ t ∈ Set.uIcc 0 T, Clock R P M (-a) x t u ∧
      Clock R P M (-a) x t z ∧ z (x t) ≠ 0) :
    T = 2 / RescueWindow.returnRate M a *
      (arctan (RescueWindow.returnRate M i / RescueWindow.returnRate M a) +
       arctan (RescueWindow.returnRate M j / RescueWindow.returnRate M a)) := by
  rw [← RescueWindow.three_rate hM ha]
  refine RescueWindow.normal_form_passage_time hM ha ini exit ?_
  intro t ht
  obtain ⟨e,f,g⟩ := run t ht
  exact (drift h e f g).congr_deriv (by ring)

#print axioms forced
#print axioms paired
#print axioms drift
#print axioms rapidity
#print axioms deadline
end
end Delayed
