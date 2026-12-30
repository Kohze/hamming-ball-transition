import Init
namespace BallTransition.Finite
set_option maxRecDepth 30000
set_option maxHeartbeats 6000000

def row (n j : Nat) : Nat × Nat :=
  Nat.rec (motive := fun _ => Nat × Nat) (1,1) (fun i st =>
    let b := st.1 * (n-i) / (i+1)
    (b,st.2+b)) j

theorem volume : (row 617 230).2 * 2^383 < (row 1000 400).2 := by decide +kernel

def scale : Nat := 1000000000
def shift (n : Nat) : Nat := n * scale - 29493778164

def minors (n j : Nat) : Nat × Nat × Bool :=
  Nat.rec (motive := fun _ => Nat × Nat × Bool) (1,shift n,true) (fun i st =>
    let c := shift n * st.2.1
    let d := scale^2 * (n-i) * (i+1) * st.1
    (st.2.1,c-d,st.2.2 && decide (d<c))) j

theorem large : 0 < shift 1000 ∧ (minors 1000 400).2.2 = true := by decide +kernel
theorem small :
    0 < shift 617 ∧ (minors 617 229).2.2 = true ∧
    shift 617 * (minors 617 229).2.1 <
      scale^2 * (617-229) * 230 * (minors 617 229).1 := by decide +kernel

#print axioms volume
#print axioms large
#print axioms small
end BallTransition.Finite
