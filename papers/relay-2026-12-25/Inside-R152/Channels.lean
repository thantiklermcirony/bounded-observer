import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases
import Mathlib.Data.Fintype.Basic

namespace Channels

def D (a b c d : ℝ) := (a-1)*(d-1)-(b-1)*(c-1)
def T (a b c d : ℝ) := (1-a)*(1-d)*b*c-(1-b)*(1-c)*a*d

theorem inverted (a b c d : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (hd : d ≠ 0) :
    T a b c d = a*b*c*d*D (1/a) (1/b) (1/c) (1/d) := by
  unfold T D
  field_simp

theorem eliminate (a b c d : ℝ) :
    (a-b)*(a-c)*(b-1)*(c-1) =
      (a*b+a*c-a-b*c)*D a b c d - (a-1)*T a b c d := by
  unfold T D
  ring

theorem duplicate (a b c d : ℝ) (h : D a b c d = 0) (k : T a b c d = 0) :
    (a=1 ∧ b=1) ∨ (c=1 ∧ d=1) ∨ (a=c ∧ b=d) ∨
    (a=1 ∧ c=1) ∨ (b=1 ∧ d=1) ∨ (a=b ∧ c=d) := by
  have p := eliminate a b c d
  rw [h,k,mul_zero,mul_zero,sub_zero] at p
  unfold D at h
  rw [sub_eq_zero] at h
  simp only [mul_eq_zero,sub_eq_zero] at p
  rcases p with ((hab | hac) | hb) | hc
  · rw [← hab] at h
    by_cases u : a=1
    · exact Or.inl ⟨u,hab.symm.trans u⟩
    · have v := mul_left_cancel₀ (sub_ne_zero.mpr u) h
      exact .inr (.inr (.inr (.inr (.inr ⟨hab,by linarith⟩))))
  · rw [← hac, mul_comm (b-1) (a-1)] at h
    by_cases u : a=1
    · exact .inr (.inr (.inr (.inl ⟨u,hac.symm.trans u⟩)))
    · have v := mul_left_cancel₀ (sub_ne_zero.mpr u) h
      exact .inr (.inr (.inl ⟨hac,by linarith⟩))
  · rw [hb,sub_self,zero_mul,mul_eq_zero,sub_eq_zero,sub_eq_zero] at h
    rcases h with z|z
    · exact .inl ⟨z,hb⟩
    · exact .inr (.inr (.inr (.inr (.inl ⟨hb,z⟩))))
  · rw [hc,sub_self,mul_zero,mul_eq_zero,sub_eq_zero,sub_eq_zero] at h
    rcases h with z|z
    · exact .inr (.inr (.inr (.inl ⟨z,hc⟩)))
    · exact .inr (.inl ⟨hc,z⟩)

abbrev I := Fin 3
abbrev Table := I → I → ℝ

def Twins (M : Table) : Prop := ∃ i j, i≠j ∧ ∀ k, M i k=M j k

theorem rowOrColumn (M : Table) (top : ∀ j, M 0 j=1) (left : ∀ i, M i 0=1)
    (h : D (M 1 1) (M 1 2) (M 2 1) (M 2 2)=0)
    (k : T (M 1 1) (M 1 2) (M 2 1) (M 2 2)=0) :
    Twins M ∨ Twins (fun i j => M j i) := by
  rcases duplicate _ _ _ _ h k with e|e|e|e|e|e
  · exact .inl ⟨1,0,by decide,by intro i; fin_cases i <;> simp [left,top,e.1,e.2]⟩
  · exact .inl ⟨2,0,by decide,by intro i; fin_cases i <;> simp [left,top,e.1,e.2]⟩
  · exact .inl ⟨1,2,by decide,by intro i; fin_cases i <;> simp [left,e.1,e.2]⟩
  · exact .inr ⟨1,0,by decide,by intro i; fin_cases i <;> simp [left,top,e.1,e.2]⟩
  · exact .inr ⟨2,0,by decide,by intro i; fin_cases i <;> simp [left,top,e.1,e.2]⟩
  · exact .inr ⟨1,2,by decide,by intro i; fin_cases i <;> simp [top,e.1,e.2]⟩


def curve (h A B C X Y : ℝ) : Prop := h*X*Y+A*X+B*Y+C=0

def Fits (x y u v : I → ℝ) : Prop :=
  ∃ i k : I, i ≠ k ∧ ∃ h A B C : ℝ, h ≠ 0 ∧
    curve h A B C (x i) (y i) ∧ curve h A B C (x k) (y k) ∧
    ∀ j, curve h A B C (u j) (v j)

def Law (x y u v a b : I → ℝ) (M : Table) : Prop :=
  ∀ i j, y i-v j = (u j-x i)*a i*b j*M i j

theorem twoStarts (x y u v a b : I → ℝ) (M : Table)
    (ha : Function.Injective a) (law : Law x y u v a b M)
    (twins : Twins M) : Fits x y u v := by
  obtain ⟨i,k,dist,eq⟩ := twins
  refine ⟨i,k,dist,a i-a k,a k*y i-a i*y k,a k*x k-a i*x i,
    a i*x i*y k-a k*x k*y i,sub_ne_zero.mpr (ha.ne dist),?_,?_,?_⟩
  · unfold curve
    ring
  · unfold curve
    ring
  · intro j
    unfold curve
    have q := law k j
    rw [← eq j] at q
    linear_combination a k*(u j-x k)*(law i j)-a i*(u j-x i)*q

theorem reversed (x y u v a b : I → ℝ) (M : Table)
    (law : Law x y u v a b M) : Law u v x y b a (fun i j => M j i) := by
  intro j i
  linear_combination -(law i j)

theorem fiveOfSix (x y u v a b : I → ℝ) (M : Table)
    (ha : Function.Injective a) (hb : Function.Injective b)
    (law : Law x y u v a b M) (top : ∀ j, M 0 j=1) (left : ∀ i, M i 0=1)
    (nz : ∀ i j, M i j≠0)
    (h : D (M 1 1) (M 1 2) (M 2 1) (M 2 2)=0)
    (k : D (1/M 1 1) (1/M 1 2) (1/M 2 1) (1/M 2 2)=0) :
    Fits x y u v ∨ Fits u v x y := by
  have z := inverted _ _ _ _ (nz 1 1) (nz 1 2) (nz 2 1) (nz 2 2)
  rw [k,mul_zero] at z
  rcases rowOrColumn M top left h z with t|t
  · exact Or.inl (twoStarts _ _ _ _ _ _ _ ha law t)
  · exact Or.inr (twoStarts _ _ _ _ _ _ _ hb (reversed _ _ _ _ _ _ _ law) t)

theorem surplus (N r s m n badF badG : ℕ)
    (size : r*s+2 ≤ N) (mp : 1 ≤ m) (np : 1 ≤ n)
    (fx : badF+m ≤ r) (gy : badG+n ≤ s) :
    m*n+1 < N-(badF+badG) := by
  have b := Nat.mul_le_mul fx gy
  have j : badF*n ≥ badF := by nlinarith
  have i : badG*m ≥ badG := by nlinarith
  have u : m*n+2+(badF+badG) ≤ N := by nlinarith
  omega

end Channels
#print axioms Channels.inverted
#print axioms Channels.eliminate
#print axioms Channels.duplicate
#print axioms Channels.rowOrColumn
#print axioms Channels.twoStarts
#print axioms Channels.reversed
#print axioms Channels.fiveOfSix
#print axioms Channels.surplus
