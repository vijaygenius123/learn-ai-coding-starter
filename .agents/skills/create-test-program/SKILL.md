---
name: create-test-program
description: Add a runnable example in examples/ plus an exact-output test in tests/test_example_outputs.py for a SlopLang language feature
---

# Create Test Program

Given a language feature, add a small program that exercises it to `examples/` and pin its
exact stdout in `tests/test_example_outputs.py`.

## 1. Read the spec

Read `docs/spec.md` and find the section that defines the feature. Note the exact syntax it
documents — the smart quotes `“ ”`, the em dash `—`, the sparkle terminator `✨`, and the
booleans `✅`/`❌` are part of the language. Straight quotes, `;`, and `//` are lexical errors.

If the spec does not describe the feature, stop and say so. Do not invent syntax.

## 2. Write the example

Create `examples/<feature>.slop`, named after the feature in lowercase (`scope.slop`,
`strings.slop`, `fizzbuzz.slop`).

- Start with a one-line `—` comment saying what the program demonstrates.
- Keep it small: one feature, a handful of statements, no unrelated machinery.
- Prefer output that is easy to read and hard to get right by accident. Print labels and
  values on separate lines rather than packing them into one line.
- Follow the existing examples: `slop` for variables, `clanker` for functions, `vibe`/`nah`
  for branches, `ralph` for loops, `hallucinate` to print, `ship` to return.
- Do not add a trailing newline-only statement or anything that prints a blank line unless the
  feature is about blank lines.

## 3. Run it and capture the output

Run the program with the project's interpreter:

```bash
uv run sloperator.py examples/<feature>.slop
```

Confirm it exits 0 with no stderr. Copy the stdout **exactly** — every newline, tab, and
emoji. Do not hand-write the expected string from memory; paste what the interpreter printed.

## 4. Add the exact-output test

Open `tests/test_example_outputs.py` and add one tuple to `OUTPUTS`:

```python
OUTPUTS = [
    ("<feature>.slop", "<exact stdout>"),
]
```

Keep the list sorted by file name. Use `\n` for newlines and `\t` for tabs. If the output is
long, split it across adjacent string literals the way the `fib.slop` and `primes.slop` entries
do, and keep each line under the 100-character limit.

The test asserts `stderr == ""`, `exit_code == 0`, and `stdout == expected`, so a wrong
expectation fails loudly instead of passing on a substring.

## 5. Validate

Run the full suite from the project root:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

`tests/test_examples.py` also runs every `examples/*.slop` and requires a clean exit with
non-empty stdout, so a new example must satisfy both files. If formatting fails, run
`uv run ruff format` and re-check.

## Checklist

- [ ] `docs/spec.md` read; the feature is documented there.
- [ ] `examples/<feature>.slop` exists, starts with a `—` comment, and runs cleanly.
- [ ] `tests/test_example_outputs.py` has an entry with the exact stdout.
- [ ] `uv run pytest`, `ruff format --check`, `ruff check`, and `ty check` all pass.
