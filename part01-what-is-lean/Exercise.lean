-- Part 1 exercise. Try it at https://live.lean-lang.org
-- Every monkey eats 3 bananas.
def bananasPerMonkey : Nat := 3

-- 1. Six monkeys.
-- Assume: six monkeys eat 6 × bananasPerMonkey bananas.
-- Prove: six monkeys eat 18 bananas.
-- Replace `sorry` with a proof (hint: copy the steps from the lesson).
example (bananasEaten : Nat)
    (eatingRule : bananasEaten = 6 * bananasPerMonkey) :
    bananasEaten = 18 := by
  sorry

-- 2. Change `bananasPerMonkey` above to 4. Example 1 now fails: fix the total so Lean says "No goals" again.
