import Reuse
noncomputable section
open Matrix Fresh Reuse

namespace Stream
variable {n : ℕ} {Z X : Type*}

def no (A : In n Z X) := exchange (put A) - (n : ℂ)⁻¹ • put A

/-- Keep alternating the question. Exchange here just renames which
pair is called the current one, so all steps share a single table. -/
theorem update (hn : 0 < n) (A : In n Z X) :
    let a := (n : ℂ)⁻¹
    exchange (cross (put A)) = a • put A ∧
    exchange (put A - cross (put A)) = no A ∧
    exchange (cross (no A)) = (1-a^2) • put A ∧
    exchange (no A - cross (no A)) = (-a) • no A := by
  obtain ⟨_,_,u,v⟩ := blocks hn A
  dsimp only [no]
  simp only [map_sub,map_smul,u,v,back]
  refine ⟨trivial,trivial,?_,?_⟩ <;> module

def sector (p : ℝ) (b : Bool) : ℝ := if b then 1 else 1-p
def next (b m : Bool) : Bool := if m then b else !b

def iid (p : ℝ) : List Bool → ℝ
  | [] => 1
  | m::w => (if m then p else 1-p) * iid p w

def state (b : Bool) (A : In n Z X) : Out n Z X := if b then put A else no A

def gain (a : ℂ) (b m : Bool) : ℂ :=
  if m then (if b then a else -a) else if b then 1 else 1-a^2

def read (b : Bool) : Out n Z X →ₗ[ℂ] Out n Z X :=
  exchange.comp (if b then cross else LinearMap.id - cross)

def walk : Bool → List Bool → Out n Z X →ₗ[ℂ] Out n Z X
  | _, [] => LinearMap.id
  | b, m::w => (walk (next b m) w).comp (read (next b m))

theorem step (hn : 0 < n) (A : In n Z X) (b m : Bool) :
    read (next b m) (state b A) = gain ((n : ℂ)⁻¹) b m • state (next b m) A := by
  obtain ⟨u,v,r,s⟩ := update hn A
  cases b <;> cases m <;> simp [state,read,next,gain,u,v,r,s]

theorem paid (n : ℕ) (b m : Bool) :
    let p := 1/(n : ℝ)^2
    let g := gain ((n : ℂ)⁻¹) b m
    star g * g * (sector p (next b m) : ℂ) =
      (sector p b : ℂ) * (↑(if m then p else 1-p : ℝ) : ℂ) := by
  cases b <;> cases m <;>
    simp [gain,next,sector,inv_pow,div_eq_mul_inv] <;> ring

variable [Fintype Z]

theorem record (hn : 0 < n) (A : In n Z X) (w : List Bool) (b : Bool) :
    let p := 1/(n : ℝ)^2
    let Y := walk b w (state b A)
    Yᴴ * Y = (↑(sector p b * iid p w) : ℂ) • (Aᴴ * A) := by
  dsimp only
  induction w generalizing b with
  | nil =>
    cases b
    · have e := room hn A
      simpa [walk,state,iid,sector,no,inv_pow,div_eq_mul_inv] using e
    · have e : (put A)ᴴ * put A = Aᴴ * A := SwapRead.norm hn A
      simpa [walk,state,iid,sector] using e
  | cons m w ih =>
    rw [walk,LinearMap.comp_apply,step hn,map_smul,conjTranspose_smul,
      Matrix.smul_mul,Matrix.mul_smul,smul_smul,ih,smul_smul,iid,
      Complex.ofReal_mul,← mul_assoc,paid,Complex.ofReal_mul,Complex.ofReal_mul,mul_assoc]

theorem stream (hn : 0 < n) (A : In n Z X) (w : List Bool) :
    let Y := walk true w (put A)
    Yᴴ * Y = (↑(iid (1/(n : ℝ)^2) w) : ℂ) • (Aᴴ * A) := by
  simpa [sector,state] using record hn A w true

end Stream

#print axioms Stream.update
#print axioms Stream.step
#print axioms Stream.paid
#print axioms Stream.record
#print axioms Stream.stream
