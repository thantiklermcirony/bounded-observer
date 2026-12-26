/- The relational part of the modular lift, independent of Mathlib.
   Graphs allow domain restrictions. S and A represent the Tomita map and
   its adjoint separately. Analytic facts about these graphs are inputs. -/
namespace Lift211
section

abbrev Graph (X : Type _) := X → X → Prop
abbrev Convergence (X : Type _) := (Nat → X) → X → Prop

variable {K : Type _} {H : Type _} {S A : Graph K} {T B : Graph H} {e : K → H}

def Includes (e : K → H) (S : Graph K) (T : Graph H) : Prop :=
  ∀ ⦃x y⦄, S x y → T (e x) (e y)

def Product (S A : Graph K) : Graph K :=
  fun x y => ∃ z, S x z ∧ A z y

theorem product_inclusion (hs : Includes e S T) (ha : Includes e A B) :
    Includes e (Product S A) (Product T B) := by
  rintro x y ⟨z, hx, hy⟩
  exact ⟨e z, hs hx, ha hy⟩

-- A core approximates input and output along the same sequence.
def Core (conv : Convergence K) (D G : Graph K) : Prop :=
  (∀ ⦃x y⦄, D x y → G x y) ∧
  ∀ ⦃x y⦄, G x y → ∃ u v : Nat → K, (∀ n, D (u n) (v n)) ∧ conv u x ∧ conv v y

def Closed (conv : Convergence H) (G : Graph H) : Prop :=
  ∀ ⦃u v : Nat → H⦄ ⦃x y⦄, (∀ n, G (u n) (v n)) → conv u x → conv v y → G x y

def Continuous (ck : Convergence K) (ch : Convergence H) (e : K → H) : Prop :=
  ∀ ⦃u x⦄, ck u x → ch (fun n => e (u n)) (e x)

variable {ck : Convergence K} {ch : Convergence H}

theorem lift_from_core {D : Graph K} (cont : Continuous ck ch e)
    (core : Core ck D S) (closed : Closed ch T) (seed : Includes e D T) :
    Includes e S T := by
  intro x y h
  obtain ⟨u, v, hu, hx, hy⟩ := core.2 h
  exact closed (fun n => seed (hu n)) (cont hx) (cont hy)

section Shift
variable {R : Type _} [SMul R K] [SMul R H] [Add K] [Add H]
variable {s : R} {U : K → K} {V : H → H}

-- A spectral application chooses s > 0. Only existence and uniqueness of
-- solutions for that shift are needed here, so no order is imposed on R.
def Shifted (G : Graph K) (s : R) (x rhs : K) : Prop :=
  ∃ y, G x y ∧ s • x + y = rhs

structure Resolvent (G : Graph K) (s : R) (U : K → K) : Prop where
  solves : ∀ b, Shifted G s (U b) b
  unique : ∀ ⦃b x⦄, Shifted G s x b → x = U b

theorem lift_solution (add : ∀ x y, e (x + y) = e x + e y)
    (scalar : ∀ x, e (s • x) = s • e x)
    (inc : Includes e S T) {x b : K} (h : Shifted S s x b) :
    Shifted T s (e x) (e b) := by
  obtain ⟨y, hy, rfl⟩ := h
  exact ⟨e y, inc hy, by rw [add, scalar]⟩

theorem resolvent_intertwines (add : ∀ x y, e (x + y) = e x + e y)
    (scalar : ∀ x, e (s • x) = s • e x)
    (forward : Includes e S T) (adjoint : Includes e A B)
    (small : Resolvent (Product S A) s U) (large : Resolvent (Product T B) s V)
    (b : K) : e (U b) = V (e b) :=
  large.unique (lift_solution add scalar (product_inclusion forward adjoint) (small.solves b))

theorem modular_lift {D D' : Graph K} (cont : Continuous ck ch e)
    (add : ∀ x y, e (x + y) = e x + e y) (scalar : ∀ x, e (s • x) = s • e x)
    (core : Core ck D S) (core' : Core ck D' A)
    (closed : Closed ch T) (closed' : Closed ch B)
    (forward : Includes e D T) (adjoint : Includes e D' B)
    (small : Resolvent (Product S A) s U) (large : Resolvent (Product T B) s V) :
    ∀ b : K, e (U b) = V (e b) :=
  resolvent_intertwines add scalar (lift_from_core cont core closed forward)
    (lift_from_core cont core' closed' adjoint) small large

-- For an injective embedding, the ambient shifted equation has no extra
-- embedded solutions. The right side is itself required to be embedded.
theorem shifted_restriction (inj : Function.Injective e)
    (small : Resolvent S s U) (large : Resolvent T s V)
    (inter : ∀ b, e (U b) = V (e b)) (x b : K) :
    Shifted T s (e x) (e b) ↔ Shifted S s x b := by
  constructor
  · intro h
    have hx : x = U b := inj ((large.unique h).trans (inter b).symm)
    rw [hx]
    exact small.solves b
  · intro h
    rw [small.unique h, inter]
    exact large.solves (e b)

end Shift

-- Common graph cores, as opposed to agreement on a merely dense domain.
theorem core_inclusion {D : Graph H} (core : Core ch D T) (closed : Closed ch B)
    (h : ∀ ⦃x y⦄, D x y → B x y) : ∀ ⦃x y⦄, T x y → B x y := by
  intro x y ht
  obtain ⟨u, v, hu, hx, hy⟩ := core.2 ht
  exact closed (fun n => h (hu n)) hx hy

theorem common_core_unique {D : Graph H} (ct : Closed ch T) (cb : Closed ch B)
    (ht : Core ch D T) (hb : Core ch D B) : ∀ x y, T x y ↔ B x y := by
  intro x y
  exact ⟨fun h => core_inclusion ht cb hb.1 h, fun h => core_inclusion hb ct ht.1 h⟩

-- D names the bounded actions of the commutant. Commutation includes
-- preservation of the potentially proper operator domain.
def Commutes (D : (H → H) → Prop) (G : Graph H) : Prop :=
  ∀ a, D a → ∀ ⦃x y⦄, G x y → G (a x) (a y)

def Orbit (D : (H → H) → Prop) (Ω x : H) : Prop :=
  ∃ a, D a ∧ a Ω = x

def OnOrbit (D : (H → H) → Prop) (Ω : H) (G : Graph H) : Graph H :=
  fun x y => Orbit D Ω x ∧ G x y

def Functional (G : Graph H) : Prop :=
  ∀ ⦃x y z⦄, G x y → G x z → y = z

variable {D : (H → H) → Prop} {Ω ξ : H}

theorem orbit_inclusion (ht : T Ω ξ) (hb : B Ω ξ)
    (ft : Functional T) (mt : Commutes D T) (mb : Commutes D B) :
    ∀ ⦃x y⦄, OnOrbit D Ω T x y → B x y := by
  rintro _ y ⟨⟨a, ha, rfl⟩, hy⟩
  rw [ft hy (mt a ha ht)]
  exact mb a ha hb

-- A graph core on just the small side suffices for inclusion.
theorem orbit_extension (ht : T Ω ξ) (hb : B Ω ξ)
    (ft : Functional T) (mt : Commutes D T) (mb : Commutes D B)
    (core : Core ch (OnOrbit D Ω T) T) (closed : Closed ch B) :
    ∀ ⦃x y⦄, T x y → B x y :=
  core_inclusion core closed (orbit_inclusion ht hb ft mt mb)

theorem vacuum_unique (ht : T Ω ξ) (hb : B Ω ξ)
    (ft : Functional T) (fb : Functional B) (mt : Commutes D T) (mb : Commutes D B)
    (ct : Closed ch T) (cb : Closed ch B)
    (kt : Core ch (OnOrbit D Ω T) T) (kb : Core ch (OnOrbit D Ω B) B) :
    ∀ x y, T x y ↔ B x y := by
  intro x y
  exact ⟨fun h => orbit_extension ht hb ft mt mb kt cb h,
    fun h => orbit_extension hb ht fb mb mt kb ct h⟩

-- For bounded continuous maps, a dense commutant orbit suffices.
theorem bounded_vacuum_unique {f g : H → H} (agree : f Ω = g Ω)
    (mf : ∀ a, D a → ∀ x, f (a x) = a (f x))
    (mg : ∀ a, D a → ∀ x, g (a x) = a (g x))
    (cf : Continuous ch ch f) (cg : Continuous ch ch g)
    (dense : ∀ x, ∃ u, (∀ n : Nat, Orbit D Ω (u n)) ∧ ch u x)
    (unique : ∀ ⦃u v x y⦄, ch u x → ch v y → (∀ n, u n = v n) → x = y) :
    ∀ x, f x = g x := by
  intro x
  obtain ⟨u, hu, hx⟩ := dense x
  apply unique (cf hx) (cg hx)
  intro n
  obtain ⟨a, ha, h⟩ := hu n
  rw [← h, mf a ha, mg a ha, agree]

end
end Lift211

#print axioms Lift211.product_inclusion
#print axioms Lift211.lift_from_core
#print axioms Lift211.lift_solution
#print axioms Lift211.resolvent_intertwines
#print axioms Lift211.modular_lift
#print axioms Lift211.shifted_restriction
#print axioms Lift211.core_inclusion
#print axioms Lift211.common_core_unique
#print axioms Lift211.orbit_inclusion
#print axioms Lift211.orbit_extension
#print axioms Lift211.vacuum_unique
#print axioms Lift211.bounded_vacuum_unique
