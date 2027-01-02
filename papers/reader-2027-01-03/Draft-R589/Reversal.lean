import Mathlib

/- End of the moving-race argument. V has no inner product. Given the
   longitudinal identities on any spanning set of drifts, squared travel
   times of two kinds coincide and their polarization is symmetric bilinear. -/
namespace Reversal
variable {V : Type*} [AddCommGroup V]

def gap (f : V → ℝ) (u x : V) : ℝ := f (u+x) - f u - f x

lemma symm (f : V → ℝ) (u x : V) : gap f u x = gap f x u := by
  unfold gap
  rw [add_comm u x]
  ring

lemma cocycle (f : V → ℝ) (u v x : V) :
    gap f (u+v) x = gap f u (v+x) - gap f u v + gap f v x := by
  unfold gap
  rw [add_assoc]
  ring

variable [Module ℝ V]

def localRule (f g : V → ℝ) (u : V) :=
  ∃ a : V →ₗ[ℝ] ℝ, ∀ (t : ℝ) (x : V),
    gap f (t • u) x = t * a x ∧ gap g (t • u) x = t * a x

theorem propagate {f g : V → ℝ} (hf : f 0=0) (hg : g 0=0)
    {S : Set V} (hyp : ∀ u ∈ S, localRule f g u) (u : V)
    (hu : u ∈ Submodule.span ℝ S) : localRule f g u := by
  induction hu using Submodule.span_induction with
  | mem v hv => exact hyp v hv
  | zero =>
      refine ⟨0, ?_⟩
      intro t x
      simp [gap,hf,hg]
  | add u v _ _ iu iv =>
      obtain ⟨a,ha⟩ := iu
      obtain ⟨b,hb⟩ := iv
      refine ⟨a+b, ?_⟩
      intro t x
      rw [smul_add,cocycle,cocycle g]
      rw [(ha t _).1,(ha t _).1,(hb t _).1,(ha t _).2,(ha t _).2,(hb t _).2]
      simp only [map_add,LinearMap.add_apply]
      constructor <;> ring
  | smul r u _ iu =>
      obtain ⟨a,ha⟩ := iu
      refine ⟨r • a, ?_⟩
      intro t x
      rw [smul_smul]
      simpa only [LinearMap.smul_apply,smul_eq_mul,mul_assoc] using ha (t*r) x

theorem unique {f g : V → ℝ} (hf : f 0=0) (hg : g 0=0)
    {S : Set V} (hyp : ∀ u ∈ S, localRule f g u) (full : Submodule.span ℝ S = ⊤)
    (f2 : ∀ u, f (u+u) = 4 * f u) (g2 : ∀ u, g (u+u) = 4 * g u) :
    f=g ∧ ∀ u, ∃ a : V →ₗ[ℝ] ℝ, (∀ x, gap f u x = 2*a x) ∧ a u=f u := by
  have existsAll (u : V) : localRule f g u :=
    propagate hf hg hyp u (by rw [full]; exact Submodule.mem_top)
  constructor
  · funext u
    obtain ⟨a,h⟩ := existsAll u
    have e := (h 1 u).1.trans (h 1 u).2.symm
    rw [one_smul] at e
    unfold gap at e
    linarith [f2 u,g2 u]
  · intro u
    obtain ⟨a,h⟩ := existsAll u
    refine ⟨(2:ℝ)⁻¹ • a, ?_, ?_⟩
    · intro x
      have e := (h 1 x).1
      rw [one_smul,one_mul] at e
      rw [e,LinearMap.smul_apply,smul_eq_mul]
      ring
    · have e := (h 1 u).1
      rw [one_smul,one_mul] at e
      unfold gap at e
      rw [LinearMap.smul_apply,smul_eq_mul]
      linarith [f2 u]

theorem mixed (a b u v : ℝ) (ha : a<1) (hb : b<1)
    (diag : a/(1-a)=b/(1-b)) (crossEq : u/(1-a)=v/(1-b)) : a=b ∧ u=v := by
  have e := (div_eq_div_iff (by linarith : 1-a≠0) (by linarith : 1-b≠0)).mp diag
  have eq : a=b := by linarith
  subst b
  exact ⟨rfl,(div_left_inj₀ (by linarith : 1-a≠0)).mp crossEq⟩
end Reversal

#print axioms Reversal.symm
#print axioms Reversal.cocycle
#print axioms Reversal.propagate
#print axioms Reversal.unique
#print axioms Reversal.mixed
