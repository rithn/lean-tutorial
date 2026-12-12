-- Part 1 exercise: solution.
-- 1. Six monkeys, three bananas each.
def bananasPerMonkey : Nat := 3

example (bananasEaten : Nat)
    (eatingRule : bananasEaten = 6 * bananasPerMonkey) :
    bananasEaten = 18 := by
  rw [eatingRule]
  rfl

-- 2. With four bananas each, six monkeys eat 24.
def bananasPerMonkey' : Nat := 4

example (bananasEaten : Nat)
    (eatingRule : bananasEaten = 6 * bananasPerMonkey') :
    bananasEaten = 24 := by
  rw [eatingRule]
  rfl
