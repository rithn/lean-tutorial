def bananasPerMonkey : Nat := 3
def monkeys : Nat := 5

example (bananasEaten : Nat)
    (eatingRule : bananasEaten =
      monkeys * bananasPerMonkey)
    : bananasEaten = 15 := by
  rw [eatingRule]
  rfl
