import Mathlib

/-!
  Lean blocks for the Introduction ("Before the Replies").
  Compiled against Lean 4.34.1 + Mathlib v4.34.1 in /workspace/russell-lean-check:

      cd /workspace/russell-lean-check && lake env lean /path/to/lean-check-intro.lean

  Everything here compiles. The one deliberate `sorry` (gap_in_zero_add) is the
  red block of the Introduction; Lean accepts it with a warning, and
  `#print axioms` shows what it rests on.
-/

-- The slab arrives: the kernel can see that 2 + 2 and 4 are the same.
example : 2 + 2 = 4 := rfl

-- Green: comments and numbers. Blue: types. Bold blue: keywords and tactics.
theorem two_plus_two : (2 : ℕ) + 2 = 4 := by
  norm_num

-- The red block: a gap, marked as a gap.
theorem gap_in_zero_add (n : ℕ) : 0 + n = n := by
  sorry

#print axioms two_plus_two
#print axioms gap_in_zero_add
