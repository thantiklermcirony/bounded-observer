import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Recover the unmarked pairs using the two inequalities from interlacing.
The curvature block, Gauss, Codazzi and the variational principle are inputs.
-/
namespace ReadPairs

theorem unpair (full vertical mixed : ℕ)
    (lower : vertical + 2*mixed ≤ full)
    (upper : full ≤ vertical + 2*mixed + 1) :
    (full-vertical)/2 = mixed := by omega

theorem unique_count {f v m n : ℕ}
    (l : v+2*m ≤ f) (h : f ≤ v+2*m+1)
    (u : v+2*n ≤ f) (w : f ≤ v+2*n+1) : m = n := by omega

theorem jump_bound {f g v w r s m n : ℕ}
    (l : v+2*m ≤ f) (h : f ≤ v+2*m+1)
    (u : w+2*n ≤ g) (a : g ≤ w+2*n+1)
    (p : f ≤ g+r) (q : w ≤ v+s) : m ≤ n+r+s := by omega

theorem polarization {a b c d x y : ℝ}
    (h : ∀ u v : ℝ, a*u^2+b*u*v+c*u*v+d*v^2=0) :
    a=0 ∧ d=0 ∧ b = -c ∧ a*x^2+(b+c)*x*y+d*y^2=0 := by
  have ha : a=0 := by linarith [h 1 0]
  have hd : d=0 := by linarith [h 0 1]
  have hb : b= -c := by linarith [h 1 1]
  refine ⟨ha,hd,hb,?_⟩
  rw [ha,hd,hb]
  ring

theorem trace {T v k m : ℝ} (e : T=(k-3*m)+2*m+v) :
    T-v+m = k := by linarith

theorem straddle {a b s : ℝ} (e : a*b= -(s^2)) (h : a ≤ b) :
    a ≤ 0 ∧ 0 ≤ b := by
  have hz : a*b ≤ 0 := by nlinarith [sq_nonneg s]
  constructor
  · by_contra! hp
    exact (not_lt.mpr hz) (mul_pos hp (lt_of_lt_of_le hp h))
  · by_contra! hp
    exact (not_lt.mpr hz) (mul_pos_of_neg_of_neg (lt_of_le_of_lt h hp) hp)

theorem four_d {t k l₂ l₅ u v : ℝ}
    (ht : t=k-(u+v))
    (p : u ≤ l₂) (q : l₂ ≤ u) (r : v ≤ l₅) (s : l₅ ≤ v) :
    t+l₂+l₅=k := by linarith

theorem tangent_test {l h k T : ℝ}
    (p : l*h= -(k^2)/4) (hT : T+l+h=k) :
    (T+l+h)^2+4*l*h=0 := by rw [hT]; linarith

theorem stable {t s l h x y d : ℝ} (ht : |t-s| ≤ 6*d)
    (hl : |l-x| ≤ d) (hh : |h-y| ≤ d) :
    |(t+l+h)-(s+x+y)| ≤ 8*d := by
  rcases abs_le.mp ht with ⟨t₁,t₂⟩
  rcases abs_le.mp hl with ⟨l₁,l₂⟩
  rcases abs_le.mp hh with ⟨h₁,h₂⟩
  rw [abs_le]
  constructor <;> linarith

theorem large_dimension (k : ℕ) (h : 5 ≤ k) :
    2*((k+1)/2)+1 < k*(k-1)/2-1 := by
  have helper (m : ℕ) (hm : 2*(k+4) ≤ m) :
      2*((k+1)/2)+1 < m/2-1 := by omega
  apply helper
  obtain ⟨n, hn⟩ := Nat.exists_eq_add_of_le h
  rw [hn, show 5+n-1=4+n by omega]
  nlinarith

end ReadPairs
#print axioms ReadPairs.unpair
#print axioms ReadPairs.unique_count
#print axioms ReadPairs.jump_bound
#print axioms ReadPairs.polarization
#print axioms ReadPairs.trace
#print axioms ReadPairs.straddle
#print axioms ReadPairs.four_d
#print axioms ReadPairs.tangent_test
#print axioms ReadPairs.stable
#print axioms ReadPairs.large_dimension
