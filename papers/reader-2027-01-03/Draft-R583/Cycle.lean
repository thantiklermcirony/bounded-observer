import Mathlib
open Matrix
namespace Cycle
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

theorem unitary (R L : M) (hR : R.conjTranspose = R)
    (rr : R*R = 1 - L.conjTranspose*L - L*L.conjTranspose)
    (ll : L*L = 0) (rl : R*L = 0) (lr : L*R = 0) :
    (R + L + L.conjTranspose).conjTranspose * (R + L + L.conjTranspose) = 1 := by
  have ll' := congrArg Matrix.conjTranspose ll
  have rl' := congrArg Matrix.conjTranspose rl
  have lr' := congrArg Matrix.conjTranspose lr
  simp only [conjTranspose_mul, hR, conjTranspose_zero] at ll' rl' lr'
  simp only [conjTranspose_add, hR, conjTranspose_conjTranspose,
    mul_add, add_mul, rr, ll, rl, lr, ll', rl', lr']
  abel

theorem balance (H R L : M) (gap : ℝ) (hH : H.conjTranspose = H)
    (silent : R*H = H*R)
    (step : L*H-H*L=(gap:ℂ) • L) :
    (R+L+L.conjTranspose)*H - H*(R+L+L.conjTranspose)
      = (gap:ℂ) • (L-L.conjTranspose) := by
  have adj := congrArg Matrix.conjTranspose step
  have s : ((gap:ℂ) • L).conjTranspose=(gap:ℂ) • L.conjTranspose := by simp
  rw [conjTranspose_sub,conjTranspose_mul,conjTranspose_mul,hH,s] at adj
  rw [smul_sub, ← adj, ← step, add_mul, add_mul, mul_add, mul_add, silent]
  abel

theorem gain (H R L : M) (gap : ℝ) (hH : H.conjTranspose = H)
    (hR : R.conjTranspose = R)
    (rr : R*R = 1 - L.conjTranspose*L - L*L.conjTranspose)
    (ll : L*L = 0) (rl : R*L = 0) (lr : L*R = 0)
    (silent : R*H = H*R) (step : L*H-H*L=(gap:ℂ) • L) :
    H-(R+L+L.conjTranspose).conjTranspose * H * (R+L+L.conjTranspose)
      = (gap:ℂ) • (L.conjTranspose*L - L*L.conjTranspose) := by
  have u := unitary R L hR rr ll rl lr
  have e := congrArg (fun X : M => (R+L+L.conjTranspose).conjTranspose*X)
    (balance H R L gap hH silent step)
  simp only [mul_sub, ← mul_assoc, u, one_mul, Matrix.mul_smul] at e
  rw [e]
  have ll' := congrArg Matrix.conjTranspose ll
  have lr' := congrArg Matrix.conjTranspose lr
  simp only [conjTranspose_mul, hR, conjTranspose_zero] at ll' lr'
  simp [add_mul,hR,rl,lr',ll,ll']

end Cycle
#print axioms Cycle.unitary
#print axioms Cycle.balance
#print axioms Cycle.gain
