import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside532.Hidden

theorem combine (a b : ℕ) :
    2^a - 1 + (2^b - 1) ≤ 2^(a+b) - 1 := by
  have ha : 0 < (2:ℕ)^a := by positivity
  have hb : 0 < (2:ℕ)^b := by positivity
  have h : 2^a + 2^b ≤ 2^a * 2^b + 1 := by nlinarith
  rw [pow_add]
  omega

theorem split (m a b : ℕ) (ha : a ≤ m) (hb : b ≤ m) (h : m ≤ a+b) :
    (2^a - 1) + (2^b - 1) ≤ 2^m - 1 + (2^(a+b-m) - 1) := by
  have gen (r s t : ℕ) :
      (2^(t+r) - 1) + (2^(t+s) - 1) ≤ 2^(t+r+s) - 1 + (2^t - 1) := by
    have hr : 0 < (2:ℕ)^r := by positivity
    have hs : 0 < (2:ℕ)^s := by positivity
    have ht : 0 < (2:ℕ)^t := by positivity
    have hp : (2:ℕ)^r + 2^s ≤ 2^r*2^s+1 := by nlinarith
    have q := Nat.mul_le_mul_left (2^t) hp
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc] at q
    have j : 0 < (2:ℕ)^t*2^r := by positivity
    have k : 0 < (2:ℕ)^t*2^s := by positivity
    simp only [pow_add]
    omega
  have g := gen (m-b) (m-a) (a+b-m)
  rwa [show a+b-m+(m-b)=a by omega, show a+(m-a)=m by omega,
       show a+b-m+(m-a)=b by omega] at g

theorem pack (m : ℕ) (pos : 0 < m) (xs : List ℕ) (cap : ∀ i ∈ xs, i ≤ m) :
    ∃ q r : ℕ, r < m ∧ xs.sum = q*m+r ∧
    (xs.map (fun x => 2^x - 1)).sum ≤ q*(2^m-1)+(2^r-1) := by
  induction xs with
  | nil => exact ⟨0,0,pos, by simp, by simp⟩
  | cons x xs ih =>
    have hx : x ≤ m := cap x (by simp)
    obtain ⟨q,r,hr,h,le⟩ := ih (fun i hi => cap i (by simp [hi]))
    simp only [List.sum_cons,List.map_cons]
    by_cases hc : x+r < m
    · exact ⟨q, x+r, hc, by omega, by have := combine x r; omega⟩
    · refine ⟨q+1, x+r-m, by omega, ?_, ?_⟩
      · rw [Nat.add_mul,Nat.one_mul]
        omega
      · rw [Nat.add_mul,Nat.one_mul]
        have := split m x r hx (by omega) (by omega)
        omega

theorem limit (m o : ℕ) (pos : 0 < m) (odd : o ≤ 1)
    (xs : List ℕ) (cap : ∀ i ∈ xs, i ≤ m) (size : xs.sum = 2*m+o) :
    1 + (xs.map (fun x => 2^x - 1)).sum ≤ 2^(m+1)-1+o := by
  obtain ⟨q,r,hr,h,le⟩ := pack m pos xs cap
  have hp : 0 < (2:ℕ)^m := by positivity
  rw [pow_succ]
  by_cases one : m = 1
  · subst m
    have eq : r = 0 := by omega
    subst r
    norm_num at le h ⊢
    omega
  have low : 2 ≤ q := by
    by_contra! bad
    have := Nat.mul_le_mul_right m (show q ≤ 1 by omega)
    omega
  have high : q ≤ 2 := by
    by_contra! bad
    have := Nat.mul_le_mul_right m (show 3 ≤ q by omega)
    omega
  have eq : q = 2 := by omega
  subst q
  have r0 : r = 0 ∨ r = 1 := by omega
  rcases r0 with h0|h0 <;> subst r <;> norm_num at le <;> omega

theorem sixteen (xs : List ℕ) (cap : ∀ i ∈ xs, i ≤ 8)
    (size : xs.sum = 16) :
    1 + (xs.map (fun x => 2^x - 1)).sum ≤ 511 := by
  exact limit 8 0 (by decide) (by decide) xs cap size

theorem large (m b o : ℕ) (big : m < b) (last : o ≤ 1) :
    (2*m+o)*2^(2*m+o) < b*2^b*(2^(m+1)-1+o) := by
  have low : (m+1)*2^(m+1) ≤ b*2^b :=
    Nat.mul_le_mul big (Nat.pow_le_pow_right (by decide : 0 < 2) big)
  apply lt_of_lt_of_le _ (Nat.mul_le_mul_right _ low)
  have hp : 0 < (2:ℕ)^m := by positivity
  have ht : 2^(m+1) = 2^m*2 := pow_succ 2 m
  have norm : 2^(2*m+o) = (2:ℕ)^m*2^m*2^o := by rw [two_mul, pow_add, pow_add]
  rw [norm,ht]
  rcases Nat.eq_zero_or_pos o with ho|ho
  · subst o
    have g : (2:ℕ)^m * 2 - 1 ≥ 2^m := by omega
    apply lt_of_lt_of_le _ (Nat.mul_le_mul_left _ g)
    simp only [Nat.add_zero, pow_zero, Nat.mul_one]
    nlinarith [show 0 < (2:ℕ)^m*2^m by positivity]
  · have h : o = 1 := by omega
    subst o
    rw [Nat.sub_add_cancel (by omega : 1 ≤ (2:ℕ)^m * 2), pow_one]
    nlinarith [show 0 < (2:ℕ)^m*2^m by positivity]

end Inside532.Hidden

#print axioms Inside532.Hidden.combine
#print axioms Inside532.Hidden.split
#print axioms Inside532.Hidden.pack
#print axioms Inside532.Hidden.limit
#print axioms Inside532.Hidden.sixteen
#print axioms Inside532.Hidden.large
