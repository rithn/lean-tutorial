# Lean Tutorial

Companion repo for the **Lean Tutorial** YouTube series: a step-by-step course in Lean 4, the theorem prover and programming language.

**Episodes:**

- [Part 1: What is Lean?](part01-what-is-lean/): try it in the browser at [live.lean-lang.org](https://live.lean-lang.org), or clone and build below.

## How it will work

- Each video gets a folder (`part01-…`, `part02-…`) with the transcript, the lesson file, an exercise and a solution.
- Clone the repo and run `lake build`: every lesson compiles against the pinned Lean version.
- Learning with Claude or another AI assistant? Point it at [`llms.txt`](llms.txt). [`CLAUDE.md`](CLAUDE.md) tells it how to tutor you.

## Setup

Install Lean with [elan](https://github.com/leanprover/elan), then:

```
git clone https://github.com/rithn/lean-tutorial
cd lean-tutorial
lake build
```

## License

MIT. See [LICENSE](LICENSE).
