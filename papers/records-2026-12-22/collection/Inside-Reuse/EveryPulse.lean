import OnePair
noncomputable section
open Matrix QuietLift LocalMeter TwoLabs PairMotion PhaseTest SignedRead PathTime Copies EndToEnd OnePair
namespace EveryPulse
variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {W P : Sq F} {a b : ℝ} {C : Prefix F} {n d : ℕ}
  {J : Matrix F X ℂ} {D : Matrix X Space ℂ}

def weights (x : ℝ) : ℕ → ℝ × ℝ
  | 0 => (0,-1)
  | k+1 => (2*x*(weights x k).1 - (weights x k).2,(weights x k).1)

def forecast (x y c : ℝ) (k : ℕ) :=
  let r := weights x k
  let t := weights y k
  r.1*t.1*c - r.1*t.2*x - r.2*t.1*y + r.2*t.2

theorem propagate (s : Returns J W) (e : Band (block J W) D a b) (i j : Bool) (k : ℕ) :
    let x := val a i * val b j
    let z := PhaseTest.col (J*D) i j
    W^k * z = ((weights x k).1:ℂ) • (W*z) - ((weights x k).2:ℂ) • z := by
  induction k with
  | zero => simp [weights]
  | succ k ih =>
    dsimp only
    rw [pow_succ',Matrix.mul_assoc,ih,Matrix.mul_sub,Matrix.mul_smul,Matrix.mul_smul,
      ← Matrix.mul_assoc W W,← sq,again s e,weights]
    simp only [Complex.ofReal_sub,sub_smul,smul_sub,smul_smul,Complex.ofReal_mul]
    rw [mul_comm (↑(weights (val a i * val b j) k).1:ℂ) ((↑(2:ℝ):ℂ)*(↑(val a i)*↑(val b j)))]
    abel

omit [DecidableEq F] in
theorem expand (x y u v : Vec F) (c d r t : ℝ) :
    dot ((c:ℂ) • x - (r:ℂ) • u) ((d:ℂ) • y - (t:ℂ) • v) =
    c*d*dot x y - c*t*dot x v - r*d*dot u y + r*t*dot u v := by
  simp only [dot,conjTranspose_sub,conjTranspose_smul,Matrix.sub_mul,Matrix.mul_sub,
    Matrix.mul_smul,Matrix.smul_mul,Matrix.sub_apply,Matrix.smul_apply,smul_eq_mul,
    Complex.star_def,Complex.conj_ofReal,Complex.sub_re,Complex.re_ofReal_mul]
  ring

theorem row (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P)
    (i : Bool) (k : ℕ) :
    q (J*D) W P i k = forecast (val a i) (val a i*b) (q (J*D) W P i 1) k := by
  have h := band s e
  have l := center h.2.1 i false
  have r := center h.2.1 i true
  have u := PhaseTest.flips m i
  have z : dot (PhaseTest.col (J*D) i false) (PhaseTest.col (J*D) i false) = 1 := by
    rw [PhaseTest.col,LocalMeter.iso h.1,basis]
  rw [q,q,pow_one,propagate s e,propagate s e,Matrix.mul_sub,Matrix.mul_smul,
    Matrix.mul_smul,expand,u.2,move m.1 (PhaseTest.col _ i false),u.1,
    LocalMeter.swap (PhaseTest.col _ i false) (W * _),l,r,z]
  simp [forecast,val]

def series (a b : ℝ) (k : ℕ) := (1:ℝ)/2 +
  (forecast a (a*b) b k - forecast 1 b b k)/4

theorem allTimes (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P)
    (h : circuit C n W) (z : sender C (J*D)) (g : far C d P) (short : n<d) (k : ℕ) :
    score (J*D) W P k = series a b k := by
  have u : (W^k)ᴴ*W^k = 1 := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ',conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ W,s.l,
        Matrix.one_mul,ih]
  have f := SignedRead.silent (band s e).1 h z g short m.1
  rw [diff,sub_eq_zero,origin s e m] at f
  rw [value (band s e).1 u m.1,diff,row s e m true k,row s e m false k,f,origin s e m]
  simp [val,series]

def prediction (a : ℝ) : Prop :=
  ∀ (I X : Type) [Fintype I] [Fintype X] [DecidableEq I] [DecidableEq X]
    (J : Matrix I X ℂ) (W P : Sq I) (D : Matrix X Space ℂ),
    Returns J W → Band (block J W) D a a → accepts (J*D) P →
    ∀ (C : Prefix I) (n d : ℕ), circuit C n W → sender C (J*D) → far C d P →
    n < d → ∀ k, score (J*D) W P k = series a a k

theorem all (a : ℝ) : prediction a :=
  fun _ _ _ _ _ _ _ _ _ _ s e m _ _ _ h z g short => allTimes s e m h z g short

end EveryPulse
namespace EveryPulse
open Contact Evidence InsideKernel.Reconstruction ObserverClosure Together
variable {A T : Type*} [Monoid A] [StarMul A] [Monoid T] [StarMul T]
  {f : A → ℂ} {g : T → ℂ}

/-- The readings and timing for a single pair. The graph, operation and localized
    experiment remain specified inputs. No ambient spatial metric is used. -/
theorem joint (hf : InsideKernel.Reconstruction.Law f) (nf : f 1 ≠ 0)
    (hg : InsideKernel.Reconstruction.Law g) (ng : g 1 ≠ 0) :
    ∃ n m, stands f n ∧ stands g m ∧ bench n m ∧ histories n m ∧
      Fringe.darkRate n m = b (overlap n m) ∧ SharedLaw.population (overlap n m) ∧
      SharedLaw.coherent n m ∧ SharedLaw.reversible ∧
      (n ≠ m → BranchLaw.response (overlap n m) ∧ BranchLaw.fast (overlap n m) ∧
        BranchLaw.geometry (overlap n m) ∧ BranchLaw.bothTests (overlap n m) ∧
        SignalLaw.network (overlap n m) ∧ CostLaw.coupled (overlap n m) ∧
        paired (overlap n m) ∧ obstruction (mode (overlap n m) 8) ∧
        transfer (odds (overlap n m)) ∧ 4321/8192 ≤ target (odds (overlap n m)) ∧
        prediction (odds (overlap n m))) := by
  obtain ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,e⟩ := EndToEnd.joint hf nf hg ng
  refine ⟨n,m,a,c,device,story,rate,pop,waveLaw,rev,?_⟩
  intro ne
  obtain ⟨lo,hi⟩ := BranchLaw.inside a.1 c.1 ne
  obtain ⟨p,q,r,h,grid,coupled,pair,ob⟩ := e ne
  obtain ⟨s,t⟩ := Copies.rate lo hi
  exact ⟨p,q,r,h,grid,coupled,pair,ob,always s t,floorBound s t,all _⟩

end EveryPulse

#print axioms EveryPulse.propagate
#print axioms EveryPulse.expand
#print axioms EveryPulse.row
#print axioms EveryPulse.allTimes
#print axioms EveryPulse.all
#print axioms EveryPulse.joint
