import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
noncomputable section
open Finset
namespace BallTransition

def flux (k b x y e : ℝ) : ℝ :=
  2 * (k + 1) * (b^2 * (x^2 + y^2) - e * b * x * y) -
    2 * b^2 * y^2 + e * b * x * y

theorem node (k b c x y z e : ℝ) (h : b*x + c*z = e*y) :
    flux k c y z e - flux (k-1) b x y e =
      (2*(k+1)*c^2 - 2*(k-1)*b^2 - e^2)*y^2 := by
  unfold flux
  linear_combination (2*k*(c*z-b*x)-e*y) * h

/-- Arbitrary finite Jacobi path with zero diagonal and both outer edges absent.
The vector is indexed from 1 to M. Normalization is unnecessary. -/
theorem virial (M : ℕ) (B f : ℕ → ℝ) (e : ℝ)
    (bl : B 0 = 0) (br : B M = 0)
    (he : ∀ i < M, B i*f i + B (i+1)*f (i+2) = e*f (i+1)) :
    ∑ i ∈ range M, (2*((i:ℝ)+2)*B (i+1)^2 - 2*(i:ℝ)*B i^2 - e^2)*f (i+1)^2 = 0 := by
  let g (i : ℕ) := flux i (B i) (f i) (f (i+1)) e
  calc
    _ = ∑ i ∈ range M, (g (i+1) - g i) := by
      refine sum_congr rfl ?_
      intro i hi
      have hh := node ((i:ℝ)+1) (B i) (B (i+1)) (f i) (f (i+1)) (f (i+2)) e
        (he i (mem_range.mp hi))
      dsimp [g]
      push_cast
      rw [add_sub_cancel_right] at hh
      linear_combination -hh
    _ = g M - g 0 := sum_range_sub g M
    _ = 0 := by simp [g, flux, bl, br]

theorem diagonal (n d k : ℝ) :
    2*(k+1)*((n+1)^2-(n*d+2*k+1)^2)/4 -
    2*(k-1)*((n+1)^2-(n*d+2*k-1)^2)/4 =
    n^2+2*n-((n*d+2*k)^2+(n*d+2*k)*(2*k)) := by ring

theorem shift (u c : ℝ) :
    u/2 - u^2/24 + c*(u/3-u^2/9) =
    (u/12)*(6-u/2+c*(4-4*u/3)) := by ring

theorem integrated (u v : ℝ) :
    (-u + u^2/24) - (-v + v^2/24) =
    ((u-12)^2 - (v-12)^2)/24 := by ring

theorem fineGain (t c : ℝ) :
    (t^2 - (24*c)^2)/24 - 2*c*(t-24*c) = (t-24*c)^2/24 := by ring

/-- Tangent accounting for arbitrary projections. The inputs separate the
support inclusion, the reference tangent and the tolerance in the spectrum. -/
theorem projection {ι : Type} (s : Finset ι) (m l t eig : ι → ℝ)
    (a b L reward e error : ℝ)
    (tangent : a*(∑ i ∈ s, m i) + b*L = reward)
    (inclusion : e ≤ ∑ i ∈ s, eig i) (near : reward-e ≤ error) :
    ∑ i ∈ s, ((a*m i+b*l i-t i)+(t i-eig i)) ≤
      error + b*((∑ i ∈ s, l i)-L) := by
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum]
  linear_combination tangent + inclusion + near

#print axioms projection
#print axioms node
#print axioms virial
#print axioms diagonal
#print axioms shift
#print axioms integrated
#print axioms fineGain
end BallTransition
