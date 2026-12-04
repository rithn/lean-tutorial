# Part 1: What is Lean?

Transcript of the video. Code: [`Lesson.lean`](Lesson.lean), exercise: [`Exercise.lean`](Exercise.lean).

## Intro

AI can now produce mathematical proofs by the hundred. So how do we know any of them are right?

Hi, I'm Soumya. In this series, we'll learn Lean, the language mathematicians use to check proofs with a computer.

In this first part: what Lean is, why it matters right now, and why you should learn it even if an AI writes most of your code. By the end, you'll write your first proof, right in your browser. It's less scary than it looks.

## Why now

Let's start with why now. For most of history, maths moved at human speed. A big new result every year or two was a good pace for a mathematician.

That's changing fast. A chart went viral recently. Of the 333 open problems on it solved since 1880, 149 were solved this year.

There's a site called Left to Solve, where AI agents submit proofs of open problems, and accepted proofs are checked in Lean. When I recorded this, the counter said about two thousand seven hundred open problems solved.

Proofs of two Millennium Prize problems, Navier–Stokes and the Riemann hypothesis, were announced this year. And AI labs like Google DeepMind now publish open conjectures, written in Lean, for AI to work on.

Even Lean itself is exploding. One estimate posted on X has the amount of Lean code on GitHub doubling every four weeks.

Put simply, mathematical output has jumped.

## AI makes new maths

And it's not just volume. AI is finding ideas that mathematicians hadn't found. James Maynard, who won the Fields Medal in 2022, talked about this on Numberphile.

Talking about a recent result, a new and simpler proof of work by Deligne, he said that a huge amount of the really deep heavy lifting was done by AI in this context.

And he added: this is the worst that AI is ever going to be.

So here's the problem. If machines can produce hundreds of proofs at a time, no person can check them all by hand. We need a way to know that each proof is actually correct. That's where Lean comes in.

## What is Lean

Lean is a programming language and a theorem prover. Instead of only building apps, you can write mathematics. A statement is code. A proof is code.

Lean turns your proof into a precise form, and a small program called the kernel checks every single step. If any step doesn't follow, Lean rejects it.

So you don't have to trust whoever wrote the proof, person or AI. You trust the kernel, which is small enough for experts to inspect. And you check what the proof assumes. Which brings us to the catch.

## Assumptions matter

And it matters. Lean checks that a proof is valid. It doesn't check that your starting assumptions are true.

Say I tell Lean: assume the sky is red every day. Then I can prove that today, the sky is red. Lean accepts that proof, because it follows from what I assumed.

The proof is valid: the conclusion follows. But whether the sky is really red today is a separate question about the world. So when you read a Lean proof, always look at what it assumes.

## Mathlib and the community

You also don't start from scratch. Mathlib is Lean's shared maths library, built by a large community, from the foundations up to research-level mathematics.

Kevin Buzzard, a mathematician at Imperial College London, leads a project to formalize a proof of Fermat's Last Theorem in Lean.

And there's Tau Ceti, a new library written largely by AI, built on top of Mathlib. Kevin has drawn up a list of a hundred definitions needed to state recent results from the Annals of Mathematics in Lean.

## Why learn Lean if AI writes it

Now, the obvious question. If Claude can write Lean for me, why learn it at all?

Think of a calculator. It does the arithmetic, but you still need to know what the numbers mean, and notice when an answer looks wrong.

Lean is the same. AI can write the proof, but you need to read the statement, check the assumptions, and spot when it proved something slightly different from what you meant. It's your work, so you should own it.

And it's not only for maths. People are trying the same idea, checking rules with code, in law, tax and auditing.

## Your first proof

Enough talk. Let's write a proof. If you want Lean on your own machine, Part 2 walks through the setup, and the code is in the repo linked below. Today, you only need a browser.

Go to live dot lean dash lang dot org. This is Lean, right in your browser. Code on the left, Lean's feedback on the right.

Here's our problem. Every monkey eats three bananas a day. How many bananas do five monkeys eat? You know it's fifteen. Let's make Lean agree.

First, a constant. def bananasPerMonkey, set to three. def is how we give a name to a value.

Next, the statement. example means: here's something I want to prove, and it doesn't need a name. We say there's a function, bananasEatenPerDay, that takes a number of monkeys and gives a number of bananas.

Then we give Lean a rule, which I've called eatingRule. For any number of monkeys, the bananas eaten equal monkeys times bananasPerMonkey. This is a hypothesis: something we assume.

After the colon comes the goal: bananasEatenPerDay of five equals fifteen. And by says: here comes the proof.

On the right, Lean shows what's left to prove, with this turnstile symbol in front. Our goal is right there.

Our first step is rw, short for rewrite. rw eatingRule swaps bananasEatenPerDay of five for five times bananasPerMonkey.

Look at the goal now: five times bananasPerMonkey equals fifteen.

The last step is rfl, short for reflexivity. It tells Lean: both sides are the same once you compute them. Lean unfolds bananasPerMonkey to three, computes five times three, gets fifteen, and both sides match.

And on the right: No goals. Nothing is left to prove. The proof is complete, and Lean has checked every step.

Now watch what happens if I get the answer wrong. I'll change fifteen to sixteen.

rfl fails, and Lean says exactly why: five times bananasPerMonkey is not equal to sixteen. That's the whole point. Lean won't accept a wrong answer.

## Exercise and next steps

Here's your exercise. Change the number of monkeys to six, or make each monkey eat four bananas. Then fix the answer until Lean says No goals again.

The code is in the repo linked below. If you're learning with Claude, the description has a link you can give it too.

In Part 2, we'll set up Lean on your own machine. Subscribe so you don't miss it. I'm Soumya, see you in Part 2.
