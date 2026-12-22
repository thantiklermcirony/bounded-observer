import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- A reversible step with an unchanged challenge, a reader and an auxiliary wire.
   A history is a tuple in chronological order. -/
namespace Resource

structure Cell (M F : Type) where
  step : Bool → Equiv.Perm (M × F)
  read : M → Bool

variable {M F : Type}

def Tape (X : Type) : ℕ → Type
  | 0 => Unit
  | n+1 => Tape X n × X

def frame (d : Cell M F) {A B : Type} (prev : Equiv.Perm (M × A × B)) :
    Equiv.Perm (M × (A × Bool) × (B × F)) where
  toFun
    | (m,(w,q),(f,a)) =>
      let (s,e,r) := prev (m,w,f)
      let (t,b) := d.step q (s,a)
      (t,(e, xor q (d.read t)),(r,b))
  invFun
    | (t,(e,z),(r,b)) =>
      let q := xor z (d.read t)
      let (s,a) := (d.step q).symm (t,b)
      let (m,w,f) := prev.symm (s,e,r)
      (m,(w,q),(f,a))
  left_inv := by
    rintro ⟨m,⟨w,q⟩,⟨f,a⟩⟩
    obtain ⟨s,e,r,h⟩ : ∃ s e r, prev (m,w,f) = (s,e,r) := by
      exact ⟨_,_,_,rfl⟩
    obtain ⟨t,b,k⟩ : ∃ t b, d.step q (s,a) = (t,b) := by
      exact ⟨_,_,rfl⟩
    have v : xor (xor q (d.read t)) (d.read t) = q := by
      cases q <;> cases d.read t <;> rfl
    simp [h,k,v,(d.step q).symm_apply_eq.mpr k.symm,prev.symm_apply_eq.mpr h.symm]
  right_inv := by
    rintro ⟨t,⟨e,z⟩,⟨r,b⟩⟩
    let q := xor z (d.read t)
    obtain ⟨s,a,h⟩ : ∃ s a, (d.step q).symm (t,b) = (s,a) := by
      exact ⟨_,_,rfl⟩
    obtain ⟨m,w,f,k⟩ : ∃ m w f, prev.symm (s,e,r) = (m,w,f) := by
      exact ⟨_,_,_,rfl⟩
    have v : xor q (d.read t) = z := by
      unfold q
      cases z <;> cases d.read t <;> rfl
    simp [← show q = xor z (d.read t) from rfl,h,k,v,
      (d.step q).eq_symm_apply.mp h.symm,
      prev.eq_symm_apply.mp k.symm]

def run (d : Cell M F) : (n : ℕ) → Equiv.Perm (M × Tape Bool n × Tape F n)
  | 0 => Equiv.refl _
  | n+1 => frame d (run d n)

theorem recover (d : Cell M F) (n : ℕ) (x : M × Tape Bool n × Tape F n) :
    (run d n).symm (run d n x) = x := (run d n).symm_apply_apply x

theorem exact_capacity (d : Cell M F) (n : ℕ) {I : Type}
    [Fintype I] [Fintype M] (start : I → M × Tape Bool n × Tape F n)
    (dist : Function.Injective start)
    (same : ∀ i j, (run d n (start i)).2 = (run d n (start j)).2) :
    Fintype.card I ≤ Fintype.card M := by
  apply Fintype.card_le_of_injective (fun i => (run d n (start i)).1)
  intro i j e
  exact dist ((run d n).injective (Prod.ext e (same i j)))

instance tapeFinite {X : Type} [Fintype X] : ∀ n : ℕ, Fintype (Tape X n)
  | 0 => inferInstanceAs (Fintype Unit)
  | n+1 =>
    letI : Fintype (Tape X n) := tapeFinite n
    inferInstanceAs (Fintype (Tape X n × X))

theorem tape_count {X : Type} [Fintype X] (n : ℕ) :
    Fintype.card (Tape X n) = (Fintype.card X)^n := by
  induction n with
  | zero => change Fintype.card Unit = _; simp
  | succ n ih =>
    change Fintype.card (Tape X n × X) = _
    rw [Fintype.card_prod, ih, pow_succ]

theorem full_recall [Fintype M] (d : Cell M F) (n : ℕ) (m : M) (aux : Tape F n)
    (same : ∀ i j, (run d n (m,i,aux)).2 = (run d n (m,j,aux)).2) :
    2^n ≤ Fintype.card M := by
  have h := exact_capacity d n (fun i => (m,i,aux))
    (fun _ _ e => congrArg (fun z => z.2.1) e) same
  simpa only [tape_count, Fintype.card_bool] using h

theorem xor_reuses (m w : Bool) : xor (xor m w) m = w := by
  cases m <;> cases w <;> rfl

theorem overwrite_error (w f : Bool) : xor w (xor w f) = f := by
  cases w <;> cases f <;> rfl

theorem xor_uncorrected (m w : Bool) : xor w (xor m w) = m := by
  cases m <;> cases w <;> rfl

theorem finite_permutation_quotient {S A : Type} [Finite S] (r : A → S)
    (onto : Function.Surjective r) (p : Equiv.Perm A) (s : S → S)
    (link : ∀ a, r (p a) = s (r a)) : Function.Injective s := by
  apply Finite.injective_iff_surjective.mpr
  intro y
  obtain ⟨x,h⟩ := onto y
  exact ⟨r (p.symm x), by rw [← link, p.apply_symm_apply, h]⟩

theorem spectral_budget {I : Type} [Fintype I] (w q chosen : I → ℝ)
    (c : ℝ) (budget : ∑ i, q i = ∑ i, chosen i)
    (sorted : ∀ i, (w i - c) * (q i - chosen i) ≤ 0) :
    (∑ i, w i * q i) ≤ ∑ i, w i * chosen i := by
  have h : (∑ i, (w i - c) * (q i - chosen i)) ≤ 0 :=
    Finset.sum_nonpos (fun i _ => sorted i)
  simp only [sub_mul,mul_sub,Finset.sum_sub_distrib,← Finset.mul_sum,budget] at h
  linarith

/- Translation-invariant three-track rule. u is the upstream neighbour. -/
structure Tracks {I : Type} (u : I → I) where
  W : I → ℕ → Bool
  M : I → ℕ → Bool
  F : I → ℕ → Bool
  stream : ∀ x t, W x (t+1) = W (u x) t
  store : ∀ x t, M x (t+1) = xor (W x t) (xor (M x t) (F x t))
  exportBit : ∀ x t, F x (t+1) = M (u x) t

variable {I : Type} {u : I → I}

def err (a : Tracks u) (x : I) (t : ℕ) := xor (a.M x t) (a.F x t)
def gap (a : Tracks u) (x : I) (t : ℕ) := xor (a.M (u x) t) (a.W x t)

theorem actual_error (a : Tracks u) (x : I) (t : ℕ) :
    xor (a.W x t) (a.M x (t+1)) = err a x t := by
  rw [a.store,overwrite_error]
  rfl

theorem reverse_lane (w m f : Bool) :
    xor (xor w (xor m f)) (xor w m) = f := by
  cases w <;> cases m <;> cases f <;> rfl

theorem gap_step (a : Tracks u) (x : I) (t : ℕ) :
    gap a x (t+1) = err a (u x) t := by
  unfold gap err
  rw [a.store, a.stream]
  cases a.W (u x) t <;> cases a.M (u x) t <;> cases a.F (u x) t <;> rfl

theorem gap_read (a : Tracks u) (x : I) (t : ℕ) :
    gap a x t = xor (err a x (t+1)) (err a x t) := by
  unfold gap err
  rw [a.store, a.exportBit]
  cases a.M (u x) t <;> cases a.W x t <;> cases a.M x t <;>
    cases a.F x t <;> rfl

theorem upstream (a : Tracks u) (x : I) (t : ℕ) :
    err a (u x) t = xor (err a x (t+2)) (err a x (t+1)) := by
  rw [← gap_step, gap_read]

def behind (u : I → I) (x : I) : ℕ → I
  | 0 => x
  | k+1 => behind u (u x) k

theorem reconstruct (a b : Tracks u) (x : I) (k : ℕ)
    (same : ∀ t, t ≤ 2*k+1 → err a x t = err b x t) :
    err a (behind u x k) 0 = err b (behind u x k) 0 ∧
    gap a (behind u x k) 0 = gap b (behind u x k) 0 := by
  induction k generalizing x with
  | zero =>
    simp only [behind, gap_read]
    rw [same 1 (by decide), same 0 (by decide)]
    exact ⟨rfl,rfl⟩
  | succ k ih =>
    apply ih (u x)
    intro t ht
    rw [upstream,upstream,same (t+2) (by omega),same (t+1) (by omega)]

theorem preserved (a : Tracks u)
    (initial : ∀ x, err a x 0 = false ∧ gap a x 0 = false)
    (n : ℕ) : ∀ x, err a x n = false ∧ gap a x n = false := by
  induction n with
  | zero => exact initial
  | succ n ih =>
    intro x
    have h := gap_read a x n
    rw [(ih x).1, (ih x).2] at h
    rw [gap_step, (ih (u x)).1]
    exact ⟨by
      cases e : err a x (n+1) with
      | false => rfl
      | true => rw [e] at h; contradiction, rfl⟩

end Resource
