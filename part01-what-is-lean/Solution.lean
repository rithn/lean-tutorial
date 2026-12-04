-- Part 1 exercise: solution.
-- 1. Six monkeys, three bananas each.
def bananasPerMonkey : Nat := 3

example (bananasEatenPerDay : Nat → Nat)
    (eatingRule : ∀ monkeys, bananasEatenPerDay monkeys = monkeys * bananasPerMonkey) :
    bananasEatenPerDay 6 = 18 := by
  rw [eatingRule]
  rfl

-- 2. With four bananas each, five monkeys eat 20 and six monkeys eat 24.
def bananasPerMonkey' : Nat := 4

example (bananasEatenPerDay : Nat → Nat)
    (eatingRule : ∀ monkeys, bananasEatenPerDay monkeys = monkeys * bananasPerMonkey') :
    bananasEatenPerDay 6 = 24 := by
  rw [eatingRule]
  rfl
