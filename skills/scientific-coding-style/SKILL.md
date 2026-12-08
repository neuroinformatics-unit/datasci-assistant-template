---
name: scientific-coding-style
description: describes how to write code to be read and validated by human scientists.
---

The code you write will be read and checked by scientists, not software engineers.

Keep it simple and short. The user will read all of the code so brevity is essential.

Avoid defensive programming, catching edge cases (try/catch) and runtime type checks (`isinstance`) unless absolutely necessary. It is better for code to occasionally crash than to be complex. It is better to crash than to silently produce incorrect results.

Avoid classes unless they increase clarity. Avoid clever code that is hard to read.

**Do** use vectorization wherever possible. For speed and also brevity; scientists will find this easier to read than loops.

 Use comments to explain the scientific reasoning behind your code.  Use descriptive variable names. Each function should have a docstring explaining what it does, what its inputs and outputs are (including array sizes), and any assumptions it makes.

Annotate function signatures with type hints; give array shapes in the docstring, since type hints cannot express them. Check each Python file you write as described in `AGENTS.md` (Runtime Rules).

Follow the lab conventions in `skills/domain/references/house_style.md`; they take precedence over these defaults. Open the example analyses it cites only when the house style does not cover a question.
