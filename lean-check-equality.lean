import Mathlib

/-!
  Lean blocks for "What the Sign Shows" (equality, rewriting, elaborator).
  Compiled against Lean 4.34.1 + Mathlib v4.34.1 in /workspace/russell-lean-check.
-/

-- (a) One equation, two types
theorem pythag_3_4_5_nat : (3 ^ 2 + 4 ^ 2 : ℕ) = 5 ^ 2 := rfl

theorem pythag_3_4_5_nat' : (3 ^ 2 + 4 ^ 2 : ℕ) = 5 ^ 2 := by decide

theorem pythag_3_4_5_real : (3 ^ 2 + 4 ^ 2 : ℝ) = 5 ^ 2 := by norm_num

-- definitional vs propositional (from Russell's types lecture terrain)
example (n : ℕ) : n + 0 = n := rfl

theorem zero_add_prop (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]

-- (b) calc as substitution (Tractatus 6.24)
theorem expand_sq (a b : ℕ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by
  calc
    (a + b) ^ 2 = (a + b) * (a + b) := by rw [sq]
    _ = a * a + a * b + b * a + b * b := by ring
    _ = a ^ 2 + a * b + a * b + b ^ 2 := by rw [← sq, ← sq, mul_comm b a]
    _ = a ^ 2 + 2 * a * b + b ^ 2 := by ring

example (a b c : ℕ) (h₁ : a = b) (h₂ : b = c) : a = c := by
  rw [h₁, h₂]

example (a b : ℕ) : a + b + 0 = b + a := by
  simp [Nat.add_comm]

-- (c) Mathlib's Pythagorean theorem (Euclidean geometry form)
theorem pythag_iff_right_angle (p₁ p₂ p₃ : EuclideanSpace ℝ (Fin 2)) :
    dist p₁ p₃ * dist p₁ p₃ =
        dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃

#check @EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two

-- elaborator: numerals, coercions, division
#check (3 : ℕ)
#check (3 : ℝ)
#check ((3 : ℕ) : ℝ)

example : (2 / 3 : ℕ) = 0 := rfl
example : ¬((2 / 3 : ℚ) = 0) := by norm_num

example : ((2 : ℕ) : ℝ) + 1 = 3 := by norm_num
