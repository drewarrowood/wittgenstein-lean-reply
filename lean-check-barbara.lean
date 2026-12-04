inductive Cat (T : Type) where
  | A : T → T → Cat T
  | E : T → T → Cat T
  | I : T → T → Cat T
  | O : T → T → Cat T

structure Model (T : Type) where
  D   : Type
  ext : T → D → Prop

def holds (M : Model T) : Cat T → Prop
  | .A s p => ∀ x, M.ext s x → M.ext p x
  | .E s p => ∀ x, M.ext s x → ¬ M.ext p x
  | .I s p => ∃ x, M.ext s x ∧ M.ext p x
  | .O s p => ∃ x, M.ext s x ∧ ¬ M.ext p x

theorem barbara (M : Model T) (s m p : T)
    (h₁ : holds M (.A m p)) (h₂ : holds M (.A s m)) :
    holds M (.A s p) :=
  fun x hs => h₁ x (h₂ x hs)

#print axioms barbara
