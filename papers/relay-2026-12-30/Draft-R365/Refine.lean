import Mathlib

/-! Intervening sharp readings and dyadic subdivision. -/
namespace Refine365
section Sharp
variable {M : Type*} [Monoid M] [StarMul M]

theorem reducing {p x : M} (hp : star p = p) (hx : star x = x)
    (h : p * (x * p) = x * p) : p * x = x * p := by
  have h' := congrArg star h
  simp only [star_mul, hp, hx, mul_assoc] at h'
  exact h'.symm.trans h

/-- u evolves up to the inserted reading q. The future endpoint
pulled back to that time is f. Exact success before and after insertion
makes q at that time compatible with the starting sector p. -/
theorem insertion {p q u f : M} (hp : star p = p) (hq : star q = q)
    (hf : star f = f) (shift : u * p = f * u)
    (passes : f * (q * (u * p)) = q * (u * p)) :
    p * (star u * (q * u)) = (star u * (q * u)) * p := by
  have rev := congrArg star shift
  simp only [star_mul,hp,hf] at rev
  apply reducing hp
  · simp only [star_mul,hq,star_star,mul_assoc]
  · simp only [mul_assoc]
    rw [← mul_assoc p, rev]
    simp only [mul_assoc, passes]
end Sharp

section Words
variable {A : Type*}

def coarse (w : ℕ → A) (m q : ℕ) : Prop :=
  ∀ i j, w (i + j*q) = w i ↔ m ∣ j

def repeats (w : ℕ → A) (L : ℕ) : Prop := ∀ i, w (i + L) = w i

theorem many {w : ℕ → A} {L : ℕ} (h : repeats w L) (i k : ℕ) :
    w (i + L*k) = w i := by
  induction k with
  | zero => simp
  | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, h _, ih]

theorem coarse_divides {w : ℕ → A} {L m q : ℕ} (law : coarse w m q)
    (h : repeats w L) : m ∣ L :=
  (law 0 L).mp (many h 0 q)

theorem dyadic {w : ℕ → A} {L m : ℕ} (k : ℕ) (even : 2 ∣ m)
    (law : coarse w m (2^k)) (h : repeats w L) : m * 2^k ∣ L := by
  induction k generalizing L w with
  | zero =>
    rw [pow_zero, mul_one]
    exact coarse_divides law h
  | succ k ih =>
    obtain ⟨t,rfl⟩ := dvd_trans even (coarse_divides law h)
    let v := fun i => w (2*i)
    have ret : coarse v m (2^k) := by
      intro i j
      unfold v
      rw [show 2 * (i + j * 2^k) = 2*i + j*2^(k+1) by ring]
      exact law (2*i) j
    have per : repeats v t := by
      intro i
      unfold v
      rw [mul_add, h]
    obtain ⟨c,hc⟩ := ih ret per
    exact ⟨c, by rw [hc]; ring⟩

theorem budget {I : Type*} [Fintype I] (w : I → ℕ → A) (m k : ℕ)
    (L weight : I → ℕ) (even : 2 ∣ m)
    (law : ∀ i, coarse (w i) m (2^k)) (per : ∀ i, repeats (w i) (L i)) :
    m * 2^k ∣ ∑ i, L i * weight i := by
  apply Finset.dvd_sum
  exact fun i _ => dvd_mul_of_dvd_left (dyadic k even (law i) (per i)) _
end Words

#print axioms reducing
#print axioms insertion
#print axioms many
#print axioms coarse_divides
#print axioms dyadic
#print axioms budget
end Refine365
