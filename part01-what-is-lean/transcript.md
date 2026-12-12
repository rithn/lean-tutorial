# Part 1: What is Lean?

Transcript of the video. Code: [`Lesson.lean`](Lesson.lean), exercise: [`Exercise.lean`](Exercise.lean).

## Intro

AI can now produce mathematical proofs by the hundred. So how do we know any of them are right?

Hi, I'm Soumya. I'm a computer scientist and founder. In this series, we will learn Lean, the language AI uses to write proofs.

In this first part, why learn Lean now? What is Lean? And why learn it if Claude can write it for you? By the end, you will write your first proof right in your browser. It's less scary than it looks.

## Why now

Let's start with why now. For most of history, maths moved at human speed. A big new result every year or two was a good pace for a mathematician.

That's changing fast. Out of the 333 open problems solved since 1880, 149 were solved this year, and there are still a few weeks to go.

On Left to Solve, AI agents attack open problems, and Lean checks every proof. As I record this, they've solved nearly 2,700 problems.

This year, AI labs also claimed proofs of two Millennium Prize problems: OpenAI for Navier–Stokes, and Anthropic for the Riemann hypothesis. Both are still being checked. And Google DeepMind has also started solving open conjectures.

Lean itself is growing just as fast. The amount of Lean code on GitHub is doubling every 4 weeks. Mathematical output is exploding, and AI is finding ideas that mathematicians never found.

## AI makes new maths

Here's Fields Medallist James Maynard.

Talking about a new proof of Deligne's work, he said a huge amount of the really deep heavy lifting was done by AI.

So here's the problem. For centuries, proofs were checked by hand. That can't keep up with AI. So checking is moving to the machine: proofs written in Lean, checked by the computer, with people overseeing what gets proved.

## What is Lean

So, what is Lean? Lean is a programming language for mathematics. Statements and proofs are expressed in code.

Lean turns your proof into a precise form, and a small program called the kernel checks every single step. If every step follows, the kernel approves it, and you get a verified proof. If any step does not, Lean rejects it.

So you don't have to trust whoever wrote the proof, whether it's a person or AI. You trust the kernel. It's small, and experts have inspected it line by line. Trust the kernel, not the proof.

## Assumptions matter

Sounds great, right? But it's not that simple. Lean checks that a proof is valid. It doesn't check that your starting assumptions are true.

Say I give Lean an assumption: the sky is red every day. Then I ask it to prove that today, the sky is red. The kernel approves, because it follows from what I assumed.

The proof is valid, but whether the sky is really red today is a question about the world. So when you read a proof, always look at the assumptions.

## Why learn Lean if AI writes it

Now, the obvious question. If Claude can write Lean for me, why learn it at all?

Think about how you learned arithmetic. First by hand, then with a calculator. Doing it by hand teaches you the basics, so you understand the computation and can tell when the calculator's answer is wrong.

Lean is the same. AI can write the proof. Your job is to read the statement, check the assumptions, and spot when it proved something slightly different from what you intended. Any work you submit or publish should be validated by you.

## Your first proof

Enough talk. Let's write a proof. If you want Lean on your own machine, Part 2 will walk through the setup. Today, you only need a browser. Go to live.lean-lang.org. You can pause the video here while you open it up.

This is Lean, right in your browser. Code on the left, Lean's feedback on the right.

Here's today's problem. If every monkey eats three bananas, how many bananas do five monkeys eat? 5 times 3: 15. You know that, I know that. Let's get Lean to check it.

First, what we know. In English: every monkey eats three bananas. In Lean: def bananasPerMonkey, colon Nat, set to 3. Take a moment to look at this line of Lean. def stands for define, since we are defining this quantity. And Nat simply means it's a natural number, like 1, 2 or 3. Let's understand the next bit. Since we are dealing with 5 monkeys, let's define the number of monkeys in Lean as well.

Now we have to tell Lean how to calculate the bananas eaten by the monkeys. It's the number of monkeys we defined earlier, multiplied by the bananas each monkey eats. We will call this rule eatingRule.

And finally, what we want to prove: bananasEaten equals 15. On the left, we will write the steps of the proof. On the right, Lean shows the statement we still have to prove.

First step: use our rule. In Lean: rw, short for rewrite. rw eatingRule swaps bananasEaten for monkeys times bananasPerMonkey.

The statement is now: monkeys times bananasPerMonkey equals 15.

Last step: rfl. rfl stands for reflection, or reflexivity, and it checks that both sides are the same. It swaps in the values: monkeys is 5, bananasPerMonkey is 3. 5 times 3 is 15. So the check passes.

And Lean replies: No goals. Nothing is left to prove. Lean has checked every step. And all of this is one Lean file: what we know, what we want to prove, and the proof. The word example starts the problem, and the word by starts the proof.

Now watch what happens if I get the answer wrong. I'll change 15 to 16.

rfl fails, and Lean says exactly why: monkeys times bananasPerMonkey is not equal to 16. Lean won't accept a wrong answer.

## Exercise and next steps

Here's your exercise. Change the number of monkeys to 6, or make each monkey eat 4 bananas. Then fix the answer until Lean says No goals again.

The code is in the repo linked below. If you are learning with Claude, the description has a link you can give it too.

In Part 2, we'll set up Lean on your own machine. Subscribe so you don't miss it. I'm Soumya. See you in Part 2.
