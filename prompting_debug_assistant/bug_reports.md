# Bug reports

AI suggested all six fixes. I reviewed each change, checked the results, and understood why each fix works. No manual edits beyond the AI suggestions were needed. All 23 validation checks passed. [AI debugging log](bug_snippets/ai_debug_log.md) · [Test cases and results](bug_fixes/fix_validation.md)

## Bug Report — `bug1.py`

- **Summary** — The even-number check fails with `SyntaxError` before the script runs.
- **Root Cause** — The `if number % 2 == 0` statement is missing its trailing colon.
- **Resolution** — Applied the AI suggestion to add `:`. The fixed script prints `True` for `4` and `False` for `5`. [Original](bug_snippets/bug1.py) · [Fixed](bug_fixes/bug1_fixed.py)
- **Lesson Learned** — Start with the line named in a syntax error. A missing delimiter can prevent the whole program from running.

## Bug Report — `bug2.py`

- **Summary** — The script returns `2` instead of `8` for `[3, 8, 2]`.
- **Root Cause** — `number < largest` updates the candidate when a smaller value appears, so the loop finds the minimum.
- **Resolution** — Applied the AI suggestion to use `number > largest`. [Original](bug_snippets/bug2.py) · [Fixed](bug_fixes/bug2_fixed.py)
- **Lesson Learned** — Check that the comparison matches the value the loop should keep. Use a test where the maximum is in the middle of the list.

## Bug Report — `bug3.py`

- **Summary** — `average([])` raises `ZeroDivisionError`.
- **Root Cause** — An empty list has a length of `0`, so `total / count` attempts to divide by zero.
- **Resolution** — Applied the AI suggestion to return `0.0` when `count == 0`, as specified by the exercise. [Original](bug_snippets/bug3.py) · [Fixed](bug_fixes/bug3_fixed.py)
- **Lesson Learned** — Test empty inputs and check any denominator that can be zero before dividing.

## Bug Report — `bug4.py`

- **Summary** — Adding `"7"` and `"8"` prints `78` instead of `15`.
- **Root Cause** — Both prices are strings, so `+` concatenates them. The `-> int` annotation performs no runtime conversion.
- **Resolution** — Applied the AI suggestion to use `int(first_price) + int(second_price)`. [Original](bug_snippets/bug4.py) · [Fixed](bug_fixes/bug4_fixed.py)
- **Lesson Learned** — Convert numeric text before doing arithmetic and check the returned type when testing a type-related bug.

## Bug Report — `bug5.c`

- **Summary** — The program reports two boxes for eleven items when three are needed.
- **Root Cause** — Integer division gives `11 / 5 == 2`, so the program counts the full boxes and leaves one item unpacked.
- **Resolution** — Applied the AI suggestion to add one box when `item_count % box_capacity != 0`. [Original](bug_snippets/bug5.c) · [Fixed](bug_fixes/bug5_fixed.c)
- **Lesson Learned** — When calculating capacity, test an exact fit and a case with one item left over.

## Bug Report — `bug6.js`

- **Summary** — `sumUpTo(3)` returns `3` instead of `6`.
- **Root Cause** — The condition `number < limit` stops the loop before it adds `limit`.
- **Resolution** — Applied the AI suggestion to use `number <= limit`, including the final number in the sum. [Original](bug_snippets/bug6.js) · [Fixed](bug_fixes/bug6_fixed.js)
- **Lesson Learned** — Decide whether a loop's upper bound is inclusive and test the smallest input that should trigger an iteration.
