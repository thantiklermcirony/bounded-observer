import Mathlib


namespace Inside516.Fiber

variable {Ω ι V W : Type*} [Fintype Ω] [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]

/-- Strictly positive weights leave no untested members of the finite family. -/
theorem weightedZero (p q : Ω → ℝ) (hp : ∀ ω, 0 < p ω) (hq : ∀ ω, 0 ≤ q ω)
    (check : ∑ ω, p ω * q ω = 0) (ω : Ω) : q ω = 0 := by
  have h : ∀ a ∈ (Finset.univ : Finset Ω), 0 ≤ p a * q a :=
    fun a _ => mul_nonneg (hp a).le (hq a)
  have hz := (Finset.sum_eq_zero_iff_of_nonneg h).mp check ω (Finset.mem_univ ω)
  exact (mul_eq_zero.mp hz).resolve_left (hp ω).ne'

/-- A zero average squared residual identifies the returned vector in every context. -/
theorem residualZero (p : Ω → ℝ) (hp : ∀ ω, 0 < p ω)
    (H : Ω → W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (faithful : ∀ ω, ∀ z : W, z ≠ 0 → 0 < H ω z z)
    (f : Ω → V →ₗ[ℝ] W) (y : Ω → W) (a : V)
    (check : ∑ ω, p ω * H ω (y ω - f ω a) (y ω - f ω a) = 0)
    (ω : Ω) : y ω = f ω a := by
  let d (u : Ω) := y u - f u a
  have nn (u : Ω) : 0 ≤ H u (d u) (d u) := by
    by_cases eq : d u = 0
    · simp [eq]
    · exact (faithful u _ eq).le
  have zero := weightedZero p (fun u => H u (d u) (d u)) hp nn check ω
  by_contra ne
  exact (faithful ω (d ω) (sub_ne_zero.mpr ne)).ne' zero

/-- The scalar version allows a weight test by paired trials in the same context. -/
theorem scalarZero (p : Ω → ℝ) (hp : ∀ ω, 0 < p ω)
    (y : Ω → ℝ) (a : ℝ) (check : ∑ ω, p ω * (y ω - a) ^ 2 = 0)
    (ω : Ω) : y ω = a := by
  have zero := weightedZero p (fun u => (y u - a) ^ 2) hp (fun _ => sq_nonneg _) check ω
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp zero)

/-- The nominal and realized carriers can be different. No surjectivity is needed. -/
theorem extendProducts (b : Module.Basis ι ℝ V)
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (B : W →ₗ[ℝ] W →ₗ[ℝ] W) (f : V →ₗ[ℝ] W)
    (basis : ∀ i j, B (f (b i)) (f (b j)) = f (J (b i) (b j))) (x z : V) :
    B (f x) (f z) = f (J x z) := by
  have eq : (LinearMap.llcomp ℝ V W W).flip f ∘ₗ (B ∘ₗ f) =
      (LinearMap.llcomp ℝ V V W f) ∘ₗ J := by
    apply b.ext
    intro i
    apply b.ext
    intro j
    exact basis i j
  exact DFunLike.congr_fun (DFunLike.congr_fun eq x) z

/-- Exact product and weight checks on a basis imply an isometric embedding. -/
theorem basisEmbedding (b : Module.Basis ι ℝ V)
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (B : W →ₗ[ℝ] W →ₗ[ℝ] W)
    (t : V →ₗ[ℝ] ℝ) (s : W →ₗ[ℝ] ℝ)
    (G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (H : W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (nominal : ∀ x z, G x z = t (J x z))
    (actual : ∀ x z, H x z = s (B x z))
    (faithful : ∀ x : V, x ≠ 0 → 0 < G x x)
    (f : V →ₗ[ℝ] W)
    (read : ∀ i, s (f (b i)) = t (b i))
    (basis : ∀ i j, B (f (b i)) (f (b j)) = f (J (b i) (b j))) :
    (∀ x, s (f x) = t x) ∧ (∀ x z, B (f x) (f z) = f (J x z)) ∧
      (∀ x z, H (f x) (f z) = G x z) ∧ Function.Injective f := by
  have readAll (x : V) : s (f x) = t x := by
    have eq : s.comp f = t := b.ext fun i => read i
    exact DFunLike.congr_fun eq x
  have products := extendProducts b J B f basis
  have iso (x z : V) : H (f x) (f z) = G x z := by
    rw [actual, products, readAll, nominal]
  refine ⟨readAll, products, iso, ?_⟩
  intro x z eq
  by_contra ne
  have pos := faithful _ (sub_ne_zero.mpr ne)
  rw [← iso, map_sub f, eq, sub_self, map_zero] at pos
  exact lt_irrefl _ pos

/-- The two averaged squared-residual tests give the complete conclusion in
each hidden context. There is no inference that every physical vector is reached. -/
theorem finiteEmbedding (b : Module.Basis ι ℝ V) (p : Ω → ℝ) (hp : ∀ ω, 0 < p ω)
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (B : Ω → W →ₗ[ℝ] W →ₗ[ℝ] W)
    (t : V →ₗ[ℝ] ℝ) (s : Ω → W →ₗ[ℝ] ℝ)
    (G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (H : Ω → W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (nominal : ∀ x z, G x z = t (J x z))
    (actual : ∀ ω x z, H ω x z = s ω (B ω x z))
    (faithful : ∀ x : V, x ≠ 0 → 0 < G x x)
    (positive : ∀ ω, ∀ z : W, z ≠ 0 → 0 < H ω z z)
    (f : Ω → V →ₗ[ℝ] W)
    (read : ∀ i, ∑ ω, p ω * (s ω (f ω (b i)) - t (b i)) ^ 2 = 0)
    (products : ∀ i j, ∑ ω, p ω * H ω
      (B ω (f ω (b i)) (f ω (b j)) - f ω (J (b i) (b j)))
      (B ω (f ω (b i)) (f ω (b j)) - f ω (J (b i) (b j))) = 0)
    (ω : Ω) :
    (∀ x, s ω (f ω x) = t x) ∧ (∀ x z, B ω (f ω x) (f ω z) = f ω (J x z)) ∧
      (∀ x z, H ω (f ω x) (f ω z) = G x z) ∧ Function.Injective (f ω) := by
  apply basisEmbedding b J (B ω) t (s ω) G (H ω) nominal (actual ω) faithful (f ω)
  · intro i
    exact scalarZero p hp (fun u => s u (f u (b i))) (t (b i)) (read i) ω
  · intro i j
    exact residualZero p hp H positive f (fun u => B u (f u (b i)) (f u (b j)))
      (J (b i) (b j)) (products i j) ω

end Inside516.Fiber


namespace Inside516.Paths

/-- A specific finite transcript. A fork records one specified comparison sign. -/
inductive Tree (ι A : Type*) where
  | leaf (label : ι)
  | step (action : A) (previous : Tree ι A)
  | fork (sign : Bool) (left right : Tree ι A)

/-- A finite adaptive continuation on one retained record.
At a comparison, the fresh input has a specified preparation history.
Each sign chooses its own remaining protocol and terminal label. -/
inductive Policy (ι A β : Type*) where
  | finish (label : β)
  | step (action : A) (next : Policy ι A β)
  | compare (fresh : Tree ι A) (next : Bool → Policy ι A β)

variable {ι A β Ω V W : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]

section Continuations

variable (v : ι → V) (L : A → V →ₗ[ℝ] V)
    (F : Bool → V →ₗ[ℝ] V →ₗ[ℝ] V)

/-- Each record is unnormalized, so its weight includes its full history. -/
def eval : Tree ι A → V
  | .leaf i => v i
  | .step a r => L a (eval r)
  | .fork s p q => F s (eval p) (eval q)

/-- Sum terminal weights with an arbitrary payoff. An event indicator
gives the total weight of that event, including all routes to it. -/
noncomputable def score (t : V →ₗ[ℝ] ℝ) (pay : β → ℝ) : Policy ι A β → V → ℝ
  | .finish b, x => pay b * t x
  | .step a p, x => score t pay p (L a x)
  | .compare r next, x =>
      score t pay (next false) (F false x (eval v L F r)) +
      score t pay (next true) (F true x (eval v L F r))

variable (w : ι → W) (M : A → W →ₗ[ℝ] W)
    (H : Bool → W →ₗ[ℝ] W →ₗ[ℝ] W)
    (f : V →ₗ[ℝ] W)
    (source : ∀ i, w i = f (v i))
    (unary : ∀ a x, M a (f x) = f (L a x))
    (binary : ∀ s x z, H s (f x) (f z) = f (F s x z))

include source unary binary

theorem chartEval (r : Tree ι A) : eval w M H r = f (eval v L F r) := by
  induction r with
  | leaf i => exact source i
  | step a r ih => rw [eval, ih, unary, eval]
  | fork s p q hp hq => rw [eval, hp, hq, binary, eval]

variable (t : V →ₗ[ℝ] ℝ) (u : W →ₗ[ℝ] ℝ) (read : ∀ x, u (f x) = t x)

include read

theorem chartRead (r : Tree ι A) : u (eval w M H r) = t (eval v L F r) := by
  rw [chartEval v L F w M H f source unary binary, read]

theorem chartScore (pay : β → ℝ) (p : Policy ι A β) (x : V) :
    score w M H u pay p (f x) = score v L F t pay p x := by
  induction p generalizing x with
  | finish b => rw [score, read, score]
  | step a p ih => rw [score, unary, ih, score]
  | compare r next ih =>
    rw [score, chartEval v L F w M H f source unary binary, binary, binary,
      ih false, ih true, score]

theorem adaptiveRead (pay : β → ℝ) (p : Policy ι A β) (r : Tree ι A) :
    score w M H u pay p (eval w M H r) = score v L F t pay p (eval v L F r) := by
  rw [chartEval v L F w M H f source unary binary,
    chartScore v L F w M H f source unary binary t u read]

end Continuations

/-- A mixture has the same scores whenever each fixed context agrees.
No averaging over independently redrawn contexts at internal nodes is assumed. -/
theorem sharedMixture [Fintype Ω] (p outcome : Ω → ℝ) (value : ℝ)
    (mass : ∑ ω, p ω = 1) (agree : ∀ ω, outcome ω = value) :
    ∑ ω, p ω * outcome ω = value := by
  simp_rw [agree]
  rw [← Finset.sum_mul, mass, one_mul]

section Transport

/-- A path lists the transition label and destination context of each step. -/
def destination (a : Ω) : List (A × Ω) → Ω
  | [] => a
  | (_, b) :: rest => destination b rest

def follow (L : Ω → A → Ω → V →ₗ[ℝ] V) (a : Ω) (x : V) : List (A × Ω) → V
  | [] => x
  | (s, b) :: rest => follow L b (L a s b x) rest

variable (L : Ω → A → Ω → V →ₗ[ℝ] V) (M : Ω → A → Ω → W →ₗ[ℝ] W)
    (f : Ω → V →ₗ[ℝ] W)
    (square : ∀ a s b x, M a s b (f a x) = f b (L a s b x))

include square

theorem transport (a : Ω) (x : V) (path : List (A × Ω)) :
    follow M a (f a x) path = f (destination a path) (follow L a x path) := by
  induction path generalizing a x with
  | nil => rfl
  | cons edge rest ih =>
    obtain ⟨s, b⟩ := edge
    rw [follow, square, ih, destination, follow]

theorem transportRead (t : Ω → V →ₗ[ℝ] ℝ) (u : Ω → W →ₗ[ℝ] ℝ)
    (read : ∀ b x, u b (f b x) = t b x) (a : Ω) (x : V) (path : List (A × Ω)) :
    u (destination a path) (follow M a (f a x) path) =
      t (destination a path) (follow L a x path) := by
  rw [transport L M f square, read]

end Transport
end Inside516.Paths


namespace Inside516.Support
open Module
variable {W : Type*} [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]

/-- Self-adjoint D gives an algebraic decomposition into its kernel and range. -/
theorem split (D : W →ₗ[ℝ] W) (G : W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (pos : ∀ x : W, x ≠ 0 → 0 < G x x)
    (adj : ∀ x y, G (D x) y = G x (D y)) (e : W) :
    ∃ u y, D u = 0 ∧ e = u + D y := by
  have zero : LinearMap.range D ⊓ LinearMap.ker D = ⊥ := by
    apply eq_bot_iff.mpr
    rintro x ⟨⟨y,rfl⟩,h⟩
    change D (D y) = 0 at h
    change D y = 0
    by_contra ne
    have p := pos (D y) ne
    rw [adj,h,map_zero] at p
    exact lt_irrefl _ p
  have full : LinearMap.range D ⊔ LinearMap.ker D = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    have eq := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range D) (LinearMap.ker D)
    rw [zero,finrank_bot,add_zero,D.finrank_range_add_finrank_ker] at eq
    exact eq
  have h : e ∈ LinearMap.range D ⊔ LinearMap.ker D := by rw [full];trivial
  obtain ⟨_,⟨y,rfl⟩,u,hu,he⟩ := Submodule.mem_sup.mp h
  exact ⟨u,y,hu,he.symm.trans (add_comm _ _)⟩

/-- On the span of the face of s=p+q, take D=L_(p-q), K=L_((p-q)^2), S=L_s.
Their commutations and the positive action of S yield the support bound. -/
theorem deficit (D K S : W →ₗ[ℝ] W) (G : W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (pos : ∀ x : W, x ≠ 0 → 0 < G x x)
    (adj : ∀ x y, G (D x) y = G x (D y))
    (ka : ∀ x y, G (K x) y = G x (K y))
    (dk : ∀ x, D (K x) = K (D x))
    (sk : ∀ x, S (K x) = K (S x))
    (inj : Function.Injective S)
    (s e : W) (kill : D (s-e) = 0)
    (sq : K e = D (D e)) (sq2 : S (e-(s-e)) = K e) :
    ∃ u : W, G s e - G e e = G u u ∧ G e e ≤ G s e := by
  obtain ⟨u,y,hu,he⟩ := split D G pos adj e
  have nk : K u = 0 := by
    have ku : K u = D (D e - K y) := by
      have k : K e = K u + K (D y) := by rw [← map_add,← he]
      rw [map_sub,← sq,dk,k,add_sub_cancel_right]
    by_contra ne
    have p := pos _ ne
    have eq : G (K u) (K u) = G (D e - K y) (D (K u)) := by
      rw [← adj, ← ku]
    rw [eq,dk,hu,map_zero,map_zero] at p
    exact lt_irrefl _ p
  obtain ⟨z,hz⟩ := (LinearMap.injective_iff_surjective.mp inj) e
  have sub : e-(s-e) = K z := inj (by rw [sq2,sk,hz])
  have dot := ka z u
  rw [nk,map_zero,← sub,map_sub,LinearMap.sub_apply] at dot
  have a : G (s-e) e = G (s-e) u := by
    have k : G (s-e) (D y) = 0 := by rw [← adj, kill,map_zero, LinearMap.zero_apply]
    calc
      _ = G (s-e) (u + D y) := by exact congrArg (G (s-e)) he
      _ = _ := by rw [map_add,k,add_zero]
  have b : G e u = G u u := by rw [he,map_add,LinearMap.add_apply,adj,hu,map_zero,add_zero]
  have c : G s e - G e e = G u u := by
    rw [← LinearMap.sub_apply,← map_sub,a,← b]
    exact (sub_eq_zero.mp dot).symm
  refine ⟨u,c,sub_nonneg.mp ?_⟩
  rw [c]
  by_cases h : u = 0
  · simp [h]
  · exact (pos _ h).le

end Inside516.Support


namespace Inside516.Center
variable {Ω W : Type*} [Fintype Ω] [AddCommGroup W] [Module ℝ W]

/-- Zero pooled squared length controls every positive-mass component. -/
theorem perContext (p : Ω → ℝ) (hp : ∀ a, 0 < p a) (d : Ω → W)
    (G : Ω → W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (faithful : ∀ a v, v ≠ 0 → 0 < G a v v)
    (null : ∑ a, p a * G a (d a) (d a) ≤ 0) (a : Ω) : d a = 0 := by
  have nn (b : Ω) : 0 ≤ p b * G b (d b) (d b) := by
    by_cases h : d b = 0
    · simp [h]
    · exact (mul_pos (hp _) (faithful b _ h)).le
  by_contra h
  have lower : p a * G a (d a) (d a) ≤ ∑ b, p b * G b (d b) (d b) :=
    Finset.single_le_sum (f := fun b => p b * G b (d b) (d b)) (fun b _ => nn b) (Finset.mem_univ a)
  exact (mul_pos (hp a) (faithful a _ h)).not_ge (lower.trans null)

/-- Saturation of the averaged center reading forces the support pointwise. -/
theorem center (p : Ω → ℝ) (hp : ∀ a, 0 < p a) (total : ∑ a, p a = 1)
    (e w : Ω → W) (G : Ω → W →ₗ[ℝ] W →ₗ[ℝ] ℝ)
    (faithful : ∀ a v, v ≠ 0 → 0 < G a v v)
    (cap : ∀ a, G a (e a) (e a) ≤ 2)
    (unit : ∀ a, G a (e a) (w a) = 1 ∧ G a (w a) (e a) = 1)
    (mean : ∑ a, p a * G a (w a) (w a) = 1/2)
    (a : Ω) : e a = (2 : ℝ) • w a := by
  apply sub_eq_zero.mp
  apply perContext p hp (fun b => e b - (2 : ℝ) • w b) G faithful _ a
  calc
    _ ≤ ∑ b, (4 * (p b * G b (w b) (w b)) - 2 * p b) := by
      apply Finset.sum_le_sum
      intro b _
      simp only [map_sub,map_smul,LinearMap.sub_apply,LinearMap.smul_apply,
        smul_eq_mul,(unit b).1,(unit b).2]
      linarith only [mul_le_mul_of_nonneg_left (cap b) (hp b).le]
    _ = 0 := by
      rw [Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,mean,total]
      norm_num

/-- A bounded average of one leaves no room for variation. -/
theorem sharp (p y : Ω → ℝ) (hp : ∀ a, 0 < p a) (total : ∑ a, p a = 1)
    (cap : ∀ a, y a ≤ 1) (mean : ∑ a, p a * y a = 1) (a : Ω) : y a = 1 := by
  have gap : ∑ b, (p b - p b*y b) = 0 := by rw [Finset.sum_sub_distrib,total,mean,sub_self]
  have nn : ∀ b ∈ Finset.univ, 0 ≤ p b - p b*y b :=
    fun b _ => sub_nonneg.mpr (mul_le_of_le_one_right (hp b).le (cap b))
  have eq := (Finset.sum_eq_zero_iff_of_nonneg nn).mp gap a (Finset.mem_univ a)
  apply mul_left_cancel₀ (hp a).ne'
  rw [mul_one]
  exact (sub_eq_zero.mp eq).symm

end Inside516.Center


noncomputable section
namespace Inside516.Six

variable {W : Type*} [AddCommGroup W] [Module ℝ W]

def v4 (x y z : W) : W :=
  (1 / 13 : ℝ) • ((-12 : ℝ) • x + (3 : ℝ) • y + (4 : ℝ) • z)

def v5 (x y : W) : W :=
  (1 / 5 : ℝ) • ((-3 : ℝ) • x + (-4 : ℝ) • y)

def v6 (x z : W) : W :=
  (1 / 5 : ℝ) • ((3 : ℝ) • x + (-4 : ℝ) • z)

def embed (e x y z : W) (a b c d : ℝ) : W := a • e + b • x + c • y + d • z

variable (J : W →ₗ[ℝ] W →ₗ[ℝ] W) (symm : ∀ u v, J u v = J v u)
    (e x y z : W) (hx : J x x = e) (hy : J y y = e) (hz : J z z = e)
    (h4 : J (v4 x y z) (v4 x y z) = e)
    (h5 : J (v5 x y) (v5 x y) = e)
    (h6 : J (v6 x z) (v6 x z) = e)

include symm hx hy hz

include h4 h5 h6 in
/-- Three additional square tests determine all three mixed products.
There is no norm, inner product, or associativity hypothesis. -/
theorem sixOrthogonal : J x y = 0 ∧ J x z = 0 ∧ J y z = 0 := by
  have xy : J x y = 0 := by
    calc
      _ = (25 / 24 : ℝ) • (J (v5 x y) (v5 x y) - e) := by
        simp only [v5, map_smul, map_add, LinearMap.smul_apply, LinearMap.add_apply,
          hx, hy, symm y x]
        module
      _ = 0 := by rw [h5, sub_self, smul_zero]
  have xz : J x z = 0 := by
    calc
      _ = (-25 / 24 : ℝ) • (J (v6 x z) (v6 x z) - e) := by
        simp only [v6, map_smul, map_add, LinearMap.smul_apply, LinearMap.add_apply,
          hx, hz, symm z x]
        module
      _ = 0 := by rw [h6, sub_self, smul_zero]
  refine ⟨xy, xz, ?_⟩
  calc
    _ = (169 / 24 : ℝ) • (J (v4 x y z) (v4 x y z) - e) := by
      simp only [v4, map_smul, map_add, LinearMap.smul_apply, LinearMap.add_apply,
        hx, hy, hz, symm y x, symm z x, symm z y, xy, xz]
      module
    _ = 0 := by rw [h4, sub_self, smul_zero]

/-- The transported product is the four-dimensional spin-factor Jordan product.
This is a multiplication identity, with no assertion that the map is injective. -/
theorem spinProduct (unit : ∀ u, J e u = u)
    (xy : J x y = 0) (xz : J x z = 0) (yz : J y z = 0)
    (a b c d p q r s : ℝ) :
    J (embed e x y z a b c d) (embed e x y z p q r s) =
      embed e x y z (a*p + b*q + c*r + d*s) (a*q + p*b) (a*r + p*c) (a*s + p*d) := by
  have right (u : W) : J u e = u := (symm u e).trans (unit u)
  simp only [embed, map_smul, map_add, LinearMap.smul_apply, LinearMap.add_apply,
    unit, right, hx, hy, hz, symm y x, symm z x, symm z y, xy, xz, yz]
  module

include h4 h5 h6 in
theorem sixSpin (unit : ∀ u, J e u = u) (a b c d p q r s : ℝ) :
    J (embed e x y z a b c d) (embed e x y z p q r s) =
      embed e x y z (a*p + b*q + c*r + d*s) (a*q + p*b) (a*r + p*c) (a*s + p*d) := by
  obtain ⟨xy, xz, yz⟩ := sixOrthogonal J symm e x y z hx hy hz h4 h5 h6
  exact spinProduct J symm e x y z hx hy hz unit xy xz yz a b c d p q r s

include h4 h5 h6 in
/-- A nonzero unit forces independent directions. A second, different axis
eliminates the scalar term left by multiplying the relation by the first axis. -/
theorem sixIndependent (unit : ∀ u, J e u = u) (ne : e ≠ 0) (a b c d : ℝ)
    (h : embed e x y z a b c d = 0) : a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  obtain ⟨xy, xz, yz⟩ := sixOrthogonal J symm e x y z hx hy hz h4 h5 h6
  have cancel (u : W) (hu : u ≠ 0) (r : ℝ) (hr : r • u = 0) : r = 0 := by
    by_contra nr
    have k := congrArg (fun v : W => r⁻¹ • v) hr
    exact hu (by simpa only [smul_smul, inv_mul_cancel₀ nr, one_smul, smul_zero] using k)
  have nx : x ≠ 0 := fun h0 => ne (by rw [← hx, h0, map_zero])
  have ny : y ≠ 0 := fun h0 => ne (by rw [← hy, h0, map_zero])
  have peel (i j : W) (u : ℝ) (ji : J j i = 0) (nj : j ≠ 0)
      (hi : J (embed e x y z a b c d) i = a • i + u • e) : u = 0 := by
    have drop : a • i + u • e = 0 := by rw [← hi, h, map_zero, LinearMap.zero_apply]
    have k := congrArg (J j) drop
    rw [map_add, map_smul, map_smul, ji, smul_zero, zero_add, symm j e, unit, map_zero] at k
    exact cancel j nj u k
  have hb := peel x y b (by rw [symm, xy]) ny (by
    simp [embed, unit, hx, symm y x, symm z x, xy, xz])
  have hc := peel y x c xy nx (by
    simp [embed, unit, hy, symm z y, xy, yz])
  have hd := peel z x d xz nx (by
    simp [embed, unit, hz, xz, yz])
  exact ⟨cancel e ne a (by simpa [embed, hb, hc, hd] using h), hb, hc, hd⟩

include h4 h5 h6 in
theorem sixInjective (unit : ∀ u, J e u = u) (ne : e ≠ 0)
    (a b c d p q r s : ℝ) (h : embed e x y z a b c d = embed e x y z p q r s) :
    a = p ∧ b = q ∧ c = r ∧ d = s := by
  have diff : embed e x y z (a-p) (b-q) (c-r) (d-s) = 0 := by
    rw [show embed e x y z (a-p) (b-q) (c-r) (d-s) =
      embed e x y z a b c d - embed e x y z p q r s by unfold embed; module, h, sub_self]
  simpa only [sub_eq_zero] using
    sixIndependent J symm e x y z hx hy hz h4 h5 h6 unit ne _ _ _ _ diff

end Inside516.Six
end


noncomputable section
namespace Inside516.Line

variable {ι : Type*} [Fintype ι]

/-- A two-leg error estimate needs only nonnegativity and the triangle inequality. -/
theorem distanceBudget {X : Type*} (d : X → X → ℝ)
    (nonneg : ∀ x y, 0 ≤ d x y) (triangle : ∀ x y z, d x z ≤ d x y + d y z)
    (a b c : ι → X) (p q : ι → ℝ)
    (first : ∀ i, d (a i) (b i) ≤ p i) (second : ∀ i, d (b i) (c i) ≤ q i) :
    ∑ i, d (a i) (c i) ^ 2 ≤ ∑ i, (p i + q i) ^ 2 := by
  apply Finset.sum_le_sum
  intro i _
  exact pow_le_pow_left₀ (nonneg _ _)
    ((triangle _ (b i) _).trans (add_le_add (first i) (second i))) 2

section Residual

variable {V : Type*} [NormedAddCommGroup V]

/-- Common fixed vectors are exactly the zeros of the summed residual. -/
theorem zeroIffFixed (U : ι → V → V) (x : V) :
    (∑ i, ‖U i x - x‖ ^ 2 = 0) ↔ ∀ i, U i x = x := by
  constructor
  · intro h i
    have hz := (Finset.sum_eq_zero_iff_of_nonneg
      (fun j _ => sq_nonneg ‖U j x - x‖)).mp h i (Finset.mem_univ i)
    exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hz))
  · intro h
    simp [h]

/-- A candidate axis fixed by the ideal maps has measured residual at most
the sum of squared error budgets. Neither map family need be linear. -/
theorem robustAxis (U R : ι → V → V) (x : V) (ε : ι → ℝ)
    (fixed : ∀ i, R i x = x)
    (error : ∀ i, ‖U i x - R i x‖ ≤ ε i) :
    ∑ i, ‖U i x - x‖ ^ 2 ≤ ∑ i, ε i ^ 2 := by
  apply Finset.sum_le_sum
  intro i _
  have h := error i
  rw [fixed i] at h
  exact pow_le_pow_left₀ (norm_nonneg _) h 2

/-- The same measurement bound with an additional axis mismatch per map. -/
theorem perturbedAxis (U R : ι → V → V) (x : V) (p q : ι → ℝ)
    (error : ∀ i, ‖U i x - R i x‖ ≤ p i) (miss : ∀ i, ‖R i x - x‖ ≤ q i) :
    ∑ i, ‖U i x - x‖ ^ 2 ≤ ∑ i, (p i + q i) ^ 2 := by
  refine distanceBudget (fun a b : V => ‖a - b‖) (fun _ _ => norm_nonneg _)
    (fun a b c => ?_) (fun i => U i x) (fun i => R i x) (fun _ => x) p q error miss
  simpa only [dist_eq_norm] using dist_triangle a b c

end Residual

section Normal

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [FiniteDimensional ℝ V]

/-- The coordinate-free form of the usual sum of transpose products. -/
def normal (U : ι → V →ₗ[ℝ] V) : V →ₗ[ℝ] V :=
  ∑ i, (LinearMap.adjoint (U i - LinearMap.id)).comp (U i - LinearMap.id)

theorem normalEnergy (U : ι → V →ₗ[ℝ] V) (x : V) :
    inner ℝ (normal U x) x = ∑ i, ‖U i x - x‖ ^ 2 := by
  simp only [normal, LinearMap.sum_apply, sum_inner, LinearMap.comp_apply,
    LinearMap.adjoint_inner_left, real_inner_self_eq_norm_sq, LinearMap.sub_apply,
    LinearMap.id_apply]

theorem normalKernel (U : ι → V →ₗ[ℝ] V) (x : V) :
    x ∈ LinearMap.ker (normal U) ↔ ∀ i, U i x = x := by
  rw [LinearMap.mem_ker]
  constructor
  · intro h
    apply (zeroIffFixed (fun i => U i) x).mp
    rw [← normalEnergy, h, inner_zero_left]
  · intro h
    simp [normal, LinearMap.sum_apply, h]

/-- A uniform lower bound above the error budget excludes any ideal
family with a common unit fixed vector within those errors. -/
theorem excludeAxis (U : ι → V →ₗ[ℝ] V) (ε : ι → ℝ) (r : ℝ)
    (lower : ∀ x : V, ‖x‖ = 1 → r ≤ inner ℝ (normal U x) x)
    (gap : ∑ i, ε i ^ 2 < r) (R : ι → V → V)
    (error : ∀ x : V, ‖x‖ = 1 → ∀ i, ‖U i x - R i x‖ ≤ ε i) :
    ¬ ∃ x : V, ‖x‖ = 1 ∧ ∀ i, R i x = x := by
  rintro ⟨x, unit, fix⟩
  have low := lower x unit
  rw [normalEnergy] at low
  exact gap.not_ge (low.trans (robustAxis (fun i => U i) R x ε fix (error x unit)))

end Normal

section Example

/-- Coordinate half-turns. The Euclidean square is specified explicitly,
independently of the norm instance on product types. -/
def turnX : (ℝ × ℝ × ℝ) →ₗ[ℝ] (ℝ × ℝ × ℝ) where
  toFun v := (v.1, -v.2.1, -v.2.2)
  map_add' x y := by simp [add_comm]
  map_smul' r x := by simp

def turnY : (ℝ × ℝ × ℝ) →ₗ[ℝ] (ℝ × ℝ × ℝ) where
  toFun v := (-v.1, v.2.1, -v.2.2)
  map_add' x y := by simp [add_comm]
  map_smul' r x := by simp

def squareLength (v : ℝ × ℝ × ℝ) : ℝ := v.1 ^ 2 + v.2.1 ^ 2 + v.2.2 ^ 2

theorem halfTurns (v : ℝ × ℝ × ℝ) :
    turnX (turnX v) = v ∧ turnY (turnY v) = v ∧
    squareLength (turnX v) = squareLength v ∧ squareLength (turnY v) = squareLength v ∧
    turnX (turnY v) = turnY (turnX v) := by
  simp [turnX, turnY, squareLength]

theorem individualAxes :
    turnX (1, 0, 0) = (1, 0, 0) ∧ turnY (0, 1, 0) = (0, 1, 0) := by
  simp [turnX, turnY]

theorem halfTurnEnergy (v : ℝ × ℝ × ℝ) :
    squareLength (turnX v - v) + squareLength (turnY v - v) =
      4 * (squareLength v + v.2.2 ^ 2) := by
  simp [turnX, turnY, squareLength]
  ring

theorem halfTurnGap (v : ℝ × ℝ × ℝ) (unit : squareLength v = 1) :
    4 ≤ squareLength (turnX v - v) + squareLength (turnY v - v) := by
  rw [halfTurnEnergy, unit]
  linarith only [sq_nonneg v.2.2]

theorem noCommonAxis (v : ℝ × ℝ × ℝ) (hx : turnX v = v) (hy : turnY v = v) : v = 0 := by
  obtain ⟨a, b, c⟩ := v
  simp [turnX] at hx
  simp [turnY] at hy
  have ha : a = 0 := by linarith only [hy.1]
  have hb : b = 0 := by linarith only [hx.1]
  have hc : c = 0 := by linarith only [hx.2]
  rw [ha, hb, hc]
  rfl

end Example
end Inside516.Line
end


open scoped ComplexConjugate

noncomputable section
namespace Inside516.Phase

variable {Ω : Type*}

def calibrate (a b : ℂ) (z : Ω → ℂ) : Ω → ℂ := fun i => a * z i + b

def diff (z r : Ω → ℂ) : Ω → ℂ := fun i => z i - r i

/-- A single channel uses its same affine calibration for both endpoints. -/
theorem cancelOffset (a b : ℂ) (z r : Ω → ℂ) :
    diff (calibrate a b z) (calibrate a b r) = fun i => a * diff z r i := by
  funext i
  simp only [diff, calibrate, add_sub_add_right_eq_sub, mul_sub]

variable [Fintype Ω]

def U (p : Ω → ℝ) (x y : Ω → ℂ) : ℂ :=
  ∑ i, (p i : ℂ) * (x i * conj (y i))

def V (p : Ω → ℝ) (x y : Ω → ℂ) : ℂ :=
  ∑ i, (p i : ℂ) * (x i * y i)

def M (p : Ω → ℝ) (y : Ω → ℂ) : ℂ := V p y y

def W (p : Ω → ℝ) (x y : Ω → ℂ) : ℂ :=
  M p y * U p x y * conj (V p x y)

theorem scaleU (p : Ω → ℝ) (x y : Ω → ℂ) (a b : ℂ) :
    U p (fun i => a * x i) (fun i => b * y i) = (a * conj b) * U p x y := by
  unfold U
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [map_mul]
  ring

theorem scaleV (p : Ω → ℝ) (x y : Ω → ℂ) (a b : ℂ) :
    V p (fun i => a * x i) (fun i => b * y i) = (a * b) * V p x y := by
  unfold V
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem scaleM (p : Ω → ℝ) (y : Ω → ℂ) (b : ℂ) :
    M p (fun i => b * y i) = b ^ 2 * M p y := by
  unfold M
  rw [scaleV, sq]

/-- Only the positive real gain survives the two complex channel phases. -/
theorem scaleW (p : Ω → ℝ) (x y : Ω → ℂ) (a b : ℂ) :
    W p (fun i => a * x i) (fun i => b * y i) =
      ((‖a‖ ^ 2 * ‖b‖ ^ 4 : ℝ) : ℂ) * W p x y := by
  unfold W
  rw [scaleM, scaleU, scaleV, map_mul, map_mul]
  calc
    _ = (a * conj a) * (b * conj b) ^ 2 * (M p y * U p x y * conj (V p x y)) := by ring
    _ = _ := by
      rw [Complex.mul_conj', Complex.mul_conj', Complex.ofReal_mul, Complex.ofReal_pow,
        Complex.ofReal_pow]
      ring

theorem affineW (p : Ω → ℝ) (x r y s : Ω → ℂ) (a u b v : ℂ) :
    W p (diff (calibrate a u x) (calibrate a u r))
      (diff (calibrate b v y) (calibrate b v s)) =
      ((‖a‖ ^ 2 * ‖b‖ ^ 4 : ℝ) : ℂ) * W p (diff x r) (diff y s) := by
  rw [cancelOffset, cancelOffset, scaleW]

theorem affineImaginary (p : Ω → ℝ) (x r y s : Ω → ℂ) (a u b v : ℂ) :
    (W p (diff (calibrate a u x) (calibrate a u r))
      (diff (calibrate b v y) (calibrate b v s))).im =
      (‖a‖ ^ 2 * ‖b‖ ^ 4) * (W p (diff x r) (diff y s)).im := by
  rw [affineW]
  simp only [Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero]

/-- Zero and both strict signs are preserved when neither channel loses its signal. -/
theorem affineSigns (p : Ω → ℝ) (x r y s : Ω → ℂ) (a u b v : ℂ)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    let before := (W p (diff x r) (diff y s)).im
    let after := (W p (diff (calibrate a u x) (calibrate a u r))
      (diff (calibrate b v y) (calibrate b v s))).im
    (0 < after ↔ 0 < before) ∧ (after = 0 ↔ before = 0) ∧ (after < 0 ↔ before < 0) := by
  dsimp only
  rw [affineImaginary]
  have pos := mul_pos (pow_pos (norm_pos_iff.mpr ha) 2) (pow_pos (norm_pos_iff.mpr hb) 4)
  exact ⟨mul_pos_iff_of_pos_left pos, mul_eq_zero_iff_left pos.ne',
    fun h => lt_of_not_ge (fun h0 => h.not_ge (mul_nonneg pos.le h0)),
    mul_neg_of_pos_of_neg pos⟩

/-- An orientation reversal is not complex-affine. Reversing just the first
channel leaves this ordered statistic unchanged. -/
theorem reverseFirst (p : Ω → ℝ) (x y : Ω → ℂ) :
    W p (fun i => conj (x i)) y = W p x y := by
  have hu : U p (fun i => conj (x i)) y = conj (V p x y) := by
    simp [U, V, map_sum]
  have hv : V p (fun i => conj (x i)) y = conj (U p x y) := by
    simp [U, V, map_sum]
  rw [W, hu, hv, starRingEnd_self_apply, W]
  ring

/-- Reversing just the second channel conjugates the statistic, reversing
its imaginary part. Both orders matter for an orientation test. -/
theorem reverseSecond (p : Ω → ℝ) (x y : Ω → ℂ) :
    W p x (fun i => conj (y i)) = conj (W p x y) := by
  have hu : U p x (fun i => conj (y i)) = V p x y := by
    simp [U, V]
  have hv : V p x (fun i => conj (y i)) = U p x y := rfl
  have hm : M p (fun i => conj (y i)) = conj (M p y) := by
    simp [M, V, map_sum]
  rw [W, hu, hv, hm, W, map_mul, map_mul, starRingEnd_self_apply]
  ring

end Inside516.Phase
end


namespace Inside516.Accuracy

/-- Scalar spectral truncation on the full unit interval. -/
theorem truncate (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) :
    let q : ℝ := if 1/2 < x then 1 else 0
    q ≤ x + 2 * (x-x^2) ∧ (1-q)*x ≤ 2*(x-x^2) := by
  dsimp only
  split
  · constructor
    · nlinarith [mul_nonneg (show 0 ≤ 2*x-1 by linarith) (sub_nonneg.mpr hi)]
    · nlinarith [mul_nonneg lo (sub_nonneg.mpr hi)]
  · constructor
    · nlinarith [mul_nonneg lo (sub_nonneg.mpr hi)]
    · nlinarith [mul_nonneg lo (show 0 ≤ 1-2*x by linarith)]

/-- In expectation, a signed center controls both squared distance and missing mass. -/
theorem signedCenter (z w q loss a b c δ : ℝ)
    (size : z ≤ 2+4*δ) (center : w ≤ 1/2 + a^2*δ)
    (miss : 1-q ≤ 2*(b+c)*δ-loss) :
    (4*w-4*q+z)+4*loss ≤ (4+4*a^2+8*(b+c))*δ := by
  linarith

/-- The inverse of the four off-diagonal row sums. -/
theorem recover (a b c d : ℝ) :
    3*a = (a+c+d)+(a+b+d)+(a+b+c)-2*(b+c+d) := by
  ring

/-- Errors on the mixed cubic equations control each missing component. -/
theorem recoverBound (a b c d r : ℝ)
    (h₁ : |b+c+d| ≤ r) (h₂ : |a+c+d| ≤ r)
    (h₃ : |a+b+d| ≤ r) (h₄ : |a+b+c| ≤ r) :
    |a| ≤ 5*r/3 := by
  rw [abs_le] at *
  constructor <;> linarith

/-- Scalar sharpness example with the rare device switched on with probability p. -/
theorem pooledShift (p : ℝ) :
    ((1-p)*(1+1/26)/2+p)-(1+1/26)/2=25*p/52 ∧
    (1-p)*(0:ℝ)^2+p*(25/52)^2=625*p/2704 := by
  constructor <;> ring

end Inside516.Accuracy


namespace Inside516.Selection

/-- The scalar inequality on an associative coordinate. -/
theorem scalar (x y z : ℝ) (a : x ∈ Set.Icc (0:ℝ) 1)
    (b : y ∈ Set.Icc (0:ℝ) 1) (c : z ∈ Set.Icc (0:ℝ) 1) :
    x*y+y*z-x*z ≤ y := by
  have h := mul_nonneg (mul_nonneg b.1 (sub_nonneg.mpr a.2)) (sub_nonneg.mpr c.2)
  have k := mul_nonneg (mul_nonneg (sub_nonneg.mpr b.2) a.1) c.1
  linarith

/-- Any finite positive weighting, with source y normalized. -/
theorem associative {ι : Type*} [Fintype ι] (w x y z : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i)
    (a : ∀ i, x i ∈ Set.Icc (0:ℝ) 1) (b : ∀ i, y i ∈ Set.Icc (0:ℝ) 1)
    (c : ∀ i, z i ∈ Set.Icc (0:ℝ) 1)
    (total : ∑ i, w i*y i = 1) :
    (∑ i, w i*(x i*y i)) + (∑ i, w i*(y i*z i)) - (∑ i, w i*(x i*z i)) ≤ 1 := by
  rw [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib, ← total]
  apply Finset.sum_le_sum
  intro i _
  rw [← mul_add, ← mul_sub]
  exact mul_le_mul_of_nonneg_left (scalar _ _ _ (a i) (b i) (c i)) (hw i)

/-- Selection radius necessary when each of the three means is within r. -/
theorem radius (x y z r : ℝ) (tri : x+y-z ≤ 1)
    (a : |x-8/13| ≤ r) (b : |y-89/130| ≤ r) (c : |z-1/10| ≤ r) :
    1/15 ≤ r := by
  rw [abs_le] at a b c
  linarith

/-- Binary simultaneous assignments, where a,b,c,d denote labels 1,2,4,5. -/
theorem binary (a b c d : Bool) :
    (if b = c then 1 else 0 : ℝ) ≤ (if a = c then 1 else 0 : ℝ) +
      (if a = d then 1 else 0 : ℝ) + (if b = d then 1 else 0 : ℝ) := by
  cases a <;> cases b <;> cases c <;> cases d <;> norm_num

theorem binaryRadius (x y z w r : ℝ) (cycle : x ≤ y+z+w)
    (a : |x-8/13| ≤ r) (b : |y-1/26| ≤ r)
    (c : |z-1/5| ≤ r) (d : |w-1/10| ≤ r) :
    9/130 ≤ r := by
  rw [abs_le] at a b c d
  linarith

/-- The score bound including an allowed shift from one reference distribution. -/
theorem score (x y z a b c r : ℝ) (tri : x+y-z ≤ 1)
    (ha : |a-x| ≤ r) (hb : |b-y| ≤ r) (hc : |c-z| ≤ r) :
    ((1+a)/2+(1+b)/2+(1-c)/2)/3 ≤ 2/3+r/2 := by
  rw [abs_le] at ha hb hc
  linarith

end Inside516.Selection

#print axioms Inside516.Fiber.weightedZero
#print axioms Inside516.Fiber.residualZero
#print axioms Inside516.Fiber.scalarZero
#print axioms Inside516.Fiber.extendProducts
#print axioms Inside516.Fiber.basisEmbedding
#print axioms Inside516.Fiber.finiteEmbedding
#print axioms Inside516.Paths.chartEval
#print axioms Inside516.Paths.chartRead
#print axioms Inside516.Paths.chartScore
#print axioms Inside516.Paths.adaptiveRead
#print axioms Inside516.Paths.sharedMixture
#print axioms Inside516.Paths.transport
#print axioms Inside516.Paths.transportRead
#print axioms Inside516.Support.split
#print axioms Inside516.Support.deficit
#print axioms Inside516.Center.perContext
#print axioms Inside516.Center.center
#print axioms Inside516.Center.sharp
#print axioms Inside516.Six.sixOrthogonal
#print axioms Inside516.Six.spinProduct
#print axioms Inside516.Six.sixSpin
#print axioms Inside516.Six.sixIndependent
#print axioms Inside516.Six.sixInjective
#print axioms Inside516.Line.distanceBudget
#print axioms Inside516.Line.zeroIffFixed
#print axioms Inside516.Line.robustAxis
#print axioms Inside516.Line.perturbedAxis
#print axioms Inside516.Line.normalEnergy
#print axioms Inside516.Line.normalKernel
#print axioms Inside516.Line.excludeAxis
#print axioms Inside516.Line.halfTurns
#print axioms Inside516.Line.individualAxes
#print axioms Inside516.Line.halfTurnEnergy
#print axioms Inside516.Line.halfTurnGap
#print axioms Inside516.Line.noCommonAxis
#print axioms Inside516.Phase.cancelOffset
#print axioms Inside516.Phase.scaleU
#print axioms Inside516.Phase.scaleV
#print axioms Inside516.Phase.scaleM
#print axioms Inside516.Phase.scaleW
#print axioms Inside516.Phase.affineW
#print axioms Inside516.Phase.affineImaginary
#print axioms Inside516.Phase.affineSigns
#print axioms Inside516.Phase.reverseFirst
#print axioms Inside516.Phase.reverseSecond
#print axioms Inside516.Accuracy.truncate
#print axioms Inside516.Accuracy.signedCenter
#print axioms Inside516.Accuracy.recover
#print axioms Inside516.Accuracy.recoverBound
#print axioms Inside516.Accuracy.pooledShift
#print axioms Inside516.Selection.scalar
#print axioms Inside516.Selection.associative
#print axioms Inside516.Selection.radius
#print axioms Inside516.Selection.binary
#print axioms Inside516.Selection.binaryRadius
#print axioms Inside516.Selection.score
