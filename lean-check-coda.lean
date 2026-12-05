import Mathlib

/-!
  Lean blocks for the last chapter ("What Stands When the Name Is Struck").
  Compiled against Lean 4.34.1 + Mathlib v4.34.1 in /workspace/russell-lean-check:

      cd /workspace/russell-lean-check && lake env lean /path/to/lean-check-coda.lean

  No `sorry` anywhere. The failures the chapter quotes are in lean-fails-coda.lean.
-/

-- (a) Instances and the universal sentence.
-- Each instance is a computation the kernel can run.
example : 7 < 2 ^ 7 := by decide

-- A bounded universal sentence is still a finite computation.
example : ∀ n < 50, n < 2 ^ n := by decide

-- The unbounded one is closed by a proof, not by running anything.
theorem lt_two_pow (n : ℕ) : n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih =>
    calc k + 1 < 2 ^ k + 1 := by omega
      _ ≤ 2 ^ k + 2 ^ k := by
        have : 1 ≤ 2 ^ k := Nat.one_le_two_pow
        omega
      _ = 2 ^ (k + 1) := by rw [pow_succ]; omega

-- (b) The ledger: what a theorem rests on.
theorem bool_de_morgan (a b : Bool) : (!(a && b)) = (!a || !b) := by
  cases a <;> cases b <;> rfl

theorem prop_de_morgan (p q : Prop) : ¬(p ∧ q) ↔ (¬p ∨ ¬q) := by
  constructor
  · intro h
    by_cases hp : p
    · right; intro hq; exact h ⟨hp, hq⟩
    · left; exact hp
  · rintro (hnp | hnq) ⟨hp, hq⟩
    · exact hnp hp
    · exact hnq hq

-- Excluded middle, adopted by name.
theorem em_adopted (p : Prop) : p ∨ ¬p := Classical.em p

-- (c) A hole that work fills: the Introduction's gap_in_zero_add, closed.
theorem gap_closed (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]

#print axioms lt_two_pow
#print axioms bool_de_morgan
#print axioms prop_de_morgan
#print axioms em_adopted
#print axioms gap_closed
