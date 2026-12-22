import Mathlib
import Divisors
namespace KeepLaw

variable {D Y : Type*} [Fintype D] [Fintype Y]

/-- The conditional answer law depends on a class only. Postprocessing it
cannot contribute more than one correctly guessed label per class. -/
theorem classPayoff (f : D → Y) (p : Y → D → ℝ) (h : ∀ y d, 0 ≤ p y d)
    (s : ∀ y, ∑ d, p y d ≤ 1) : ∑ d, p (f d) d ≤ (Fintype.card Y:ℝ) := by
  classical
  calc
    _ ≤ ∑ d, ∑ y, p y d := by
      exact Finset.sum_le_sum (fun d _ => Finset.single_le_sum (f:=fun y => p y d)
        (fun y _ => h y d) (Finset.mem_univ (f d)))
    _ = ∑ y, ∑ d, p y d := Finset.sum_comm
    _ ≤ ∑ _ : Y, (1:ℝ) := Finset.sum_le_sum (fun y _ => s y)
    _ = _ := by simp

open scoped Classical

theorem attain (f : D → Y) (pick : Y → D) (right : Function.RightInverse pick f) :
    (Finset.univ.filter (fun d => pick (f d) = d)).card = Fintype.card Y := by
  classical
  have eq : (Finset.univ.filter (fun d => pick (f d) = d)) = Finset.univ.image pick := by
    ext d
    simp only [Finset.mem_filter,Finset.mem_univ,true_and,Finset.mem_image]
    constructor
    · exact fun h => ⟨f d,h⟩
    · rintro ⟨y,rfl⟩
      rw [right y]
  rw [eq, Finset.card_image_of_injective _ right.injective,Finset.card_univ]

open Divisors

theorem sumPayoff (n : ℕ) [NeZero n] (a : ZMod n → ℤ) (inj : Function.Injective a)
    (p : ZMod n × ZMod n → ℝ) (prob : ℝ)
    (classBound : ∀ pair, p pair ≤ weight n a pair)
    (means : prob * (n:ℝ)^3 = ∑ pair, p pair) :
    prob ≤ (total n:ℝ)/(n:ℝ)^2 := by
  apply bound n a inj
  rw [means,Nat.cast_sum]
  exact Finset.sum_le_sum (fun i _ => classBound i)

theorem eightTicks (a : ZMod 8 → ℤ) (inj : Function.Injective a)
    (p : ZMod 8 × ZMod 8 → ℝ) (prob : ℝ)
    (classBound : ∀ pair, p pair ≤ weight 8 a pair)
    (means : prob * 8^3 = ∑ pair, p pair) :
    prob ≤ 5/16 := by
  rw [←eight]
  simpa using sumPayoff 8 a inj p prob classBound (by simpa using means)

theorem advantage (n : ℝ) (growth : ℝ) (hp : 0 < n)
    (h : growth > 2-1/n) : (2*n-1)/n^2 < growth/n := by
  field_simp at h ⊢
  linarith

theorem screen (p q δ : ℝ) (h : Real.sqrt p ≤ Real.sqrt q + Real.sqrt δ)
    (pos : 0 ≤ δ) (le : q ≤ p) : (Real.sqrt p - Real.sqrt q)^2 ≤ δ := by
  have g : 0 ≤ Real.sqrt p - Real.sqrt q := sub_nonneg.mpr (Real.sqrt_le_sqrt le)
  have k := pow_le_pow_left₀ g (by linarith : Real.sqrt p - Real.sqrt q ≤ Real.sqrt δ) 2
  rwa [Real.sq_sqrt pos] at k

theorem front (p δ : ℝ) (h : Real.sqrt p ≤ Real.sqrt (15/64) + Real.sqrt δ)
    (low : 2/3 ≤ p) : 1/10 < δ := by
  by_contra! falseBound
  have b : Real.sqrt (15/64) < 49/100 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  have c : Real.sqrt δ < 32/100 := (Real.sqrt_lt' (by norm_num)).mpr (by linarith)
  have a' : 81/100 < Real.sqrt p := (Real.lt_sqrt (by norm_num)).mpr (by linarith)
  linarith

end KeepLaw

#print axioms KeepLaw.classPayoff
#print axioms KeepLaw.attain
#print axioms KeepLaw.sumPayoff
#print axioms KeepLaw.eightTicks
#print axioms KeepLaw.advantage
#print axioms KeepLaw.screen
#print axioms KeepLaw.front
