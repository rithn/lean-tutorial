-- Part 1 exercise. Try it at https://live.lean-lang.org
-- Every monkey eats three bananas a day.
def bananasPerMonkey : Nat := 3

-- 1. Six monkeys: replace `sorry` with a proof (hint: copy the steps from the lesson).
example (bananasEatenPerDay : Nat → Nat)
    (eatingRule : ∀ monkeys, bananasEatenPerDay monkeys = monkeys * bananasPerMonkey) :
    bananasEatenPerDay 6 = 18 := by
  sorry

-- 2. Change `bananasPerMonkey` above to 4. Example 1 now fails: fix the total so Lean says "No goals" again.
