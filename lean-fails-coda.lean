import Mathlib

/-!
  Failures cited in the last chapter. Every declaration here is supposed to be
  REJECTED; the expected messages are recorded in the chapter.
  Compiled against Lean 4.34.1 + Mathlib v4.34.1.
-/

-- The kernel will not decide an unbounded universal sentence by running it.
example : ∀ n : ℕ, n < 2 ^ n := by decide
