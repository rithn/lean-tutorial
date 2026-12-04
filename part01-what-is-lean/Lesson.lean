-- Every monkey eats three bananas a day.
def bananasPerMonkey : Nat := 3

example (bananasEatenPerDay : Nat → Nat)
    (eatingRule : ∀ monkeys, bananasEatenPerDay monkeys = monkeys * bananasPerMonkey) :
    bananasEatenPerDay 5 = 15 := by
  rw [eatingRule]
  rfl
