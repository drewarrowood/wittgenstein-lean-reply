import Mathlib

/-!
  Failures cited in the Introduction. Every declaration in this file is
  supposed to be REJECTED; the expected messages are recorded beside each.
  Compiled against Lean 4.34.1 + Mathlib v4.34.1.
-/

-- The slab does not arrive.
example : 2 + 2 = 5 := rfl

-- A second road to the same refusal.
example : (2 : ℕ) + 2 = 5 := by decide

-- The claim of Reply VII that is easiest to falsify: rfl on ℝ.
example : (3 ^ 2 + 4 ^ 2 : ℝ) = 5 ^ 2 := rfl
