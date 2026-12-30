# Fix validation

All six corrected files ran successfully. **23 of 23 checks passed**, including 11 cases from the original entry points and 12 additional function checks. Each file uses the primary fix from the [AI debugging log](../bug_snippets/ai_debug_log.md). No manual tweaks were needed beyond those fixes.

## Bug 1 — [bug1_fixed.py](bug1_fixed.py)

Added the missing colon after the `if` condition in `is_even()`.

| Input | Expected | Actual | Result |
| --- | --- | --- | --- |
| `4` | `True` | `True` | Pass |
| `5` | `False` | `False` | Pass |
| `0` | `True` | `True` | Pass |
| `-3` | `False` | `False` | Pass |

## Bug 2 — [bug2_fixed.py](bug2_fixed.py)

Changed the comparison in `largest_number()` so it keeps the larger value.

| Input | Expected | Actual | Result |
| --- | --- | --- | --- |
| `[3, 8, 2]` | `8` | `8` | Pass |
| `[-4]` | `-4` | `-4` | Pass |
| `[-8, -2, -2]` | `-2` | `-2` | Pass |

## Bug 3 — [bug3_fixed.py](bug3_fixed.py)

Added an empty-list check in `average()` before dividing by the item count.

| Input | Expected | Actual | Result |
| --- | --- | --- | --- |
| `[2, 4, 6]` | `4.0` | `4.0` | Pass |
| `[]` | `0.0` | `0.0` | Pass |
| `[7]` | `7.0` | `7.0` | Pass |
| `[-3, 2]` | `-0.5` | `-0.5` | Pass |

## Bug 4 — [bug4_fixed.py](bug4_fixed.py)

Converted both strings to integers in `add_prices()` before adding them.

| Input | Expected | Actual | Result |
| --- | --- | --- | --- |
| `("7", "8")` | `15` | `15` | Pass |
| `("12", "3")` | `15` | `15` | Pass |
| `("0", "0")` | `0` | `0` | Pass |
| `("007", "2")` | `9` | `9` | Pass |

## Bug 5 — [bug5_fixed.c](bug5_fixed.c)

Updated `boxes_needed()` to add a box when integer division leaves a remainder. For example, `11 / 5` gives two full boxes, and `11 % 5` leaves one item, so the function returns `3`.

| Input (items, capacity) | Expected | Actual | Result |
| --- | --- | --- | --- |
| `(11, 5)` | `3` | `3` | Pass |
| `(10, 5)` | `2` | `2` | Pass |
| `(0, 5)` | `0` | `0` | Pass |
| `(1, 5)` | `1` | `1` | Pass |

## Bug 6 — [bug6_fixed.js](bug6_fixed.js)

Changed the loop condition in `sumUpTo()` to include the upper limit.

| Input | Expected | Actual | Result |
| --- | --- | --- | --- |
| `3` | `6` | `6` | Pass |
| `1` | `1` | `1` | Pass |
| `0` | `0` | `0` | Pass |
| `5` | `15` | `15` | Pass |

## Reproduce the entry-point checks

Run from the repository root. The built-in cases appear first in each table above. All six programs exited with status `0` and produced no standard error output.

```bash
cd prompting_debug_assistant/bug_fixes
python3 bug1_fixed.py
python3 bug2_fixed.py
python3 bug3_fixed.py
python3 bug4_fixed.py
(
    build_dir=$(mktemp -d) || exit 1
    trap 'rm -rf -- "$build_dir"' EXIT
    cc -std=c11 -Wall -Wextra -Werror bug5_fixed.c -o "$build_dir/bug5_fixed" && "$build_dir/bug5_fixed"
)
node bug6_fixed.js
```

The remaining rows were checked by calling the named functions directly. The Python checks used `runpy.run_path()` and compared both values and types. A temporary C harness called `boxes_needed()` with assertions. Node's `vm` module loaded `sumUpTo()` for strict equality checks.
