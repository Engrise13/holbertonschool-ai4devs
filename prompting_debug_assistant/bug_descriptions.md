# bug descriptions

## bug 1 — `bug1_missing_colon.py`

**Intended Behavior**  
Check whether a number is even. Print `True` for `4` and `False` for `5`.

**Issue Type**  
Syntax error.

**Notes**  
Python raises `SyntaxError` because the `if` statement is missing a colon.

## bug 2 — `bug2_largest_number.py`

**Intended Behavior**  
Find the largest number in a non-empty list. For `[3, 8, 2]`, print `8`.

**Issue Type**  
Logic error.

**Notes**  
The comparison picks the smallest number, so the program prints `2`.

## bug 3 — `bug3_empty_average.py`

**Intended Behavior**  
Calculate the average of a list. Print `4.0` for `[2, 4, 6]` and `0.0` for an empty list.

**Issue Type**  
Runtime exception.

**Notes**  
The program prints `4.0`, then raises `ZeroDivisionError` when it tries to divide by the length of the empty list.

## bug 4 — `bug4_add_text.py`

**Intended Behavior**  
Add two whole-number prices provided as strings. For `"7"` and `"8"`, print `15`.

**Issue Type**  
Data type misuse.

**Notes**  
The `+` operator joins the two strings, so the program prints `78`.

## bug 5 — `bug5_round_up.py`

**Intended Behavior**  
Calculate how many boxes are needed to pack all the items. Packing `11` items in boxes that hold `5` each requires `3` boxes.

**Issue Type**  
Standard library misuse.

**Notes**  
The program rounds down and prints `2`. Two boxes can hold only `10` items.

## bug 6 — `bug6_sum_array.c`

**Intended Behavior**  
Add all three numbers in the array. For `{2, 4, 6}`, print `12`.

**Issue Type**  
Off-by-one error.

**Notes**  
The condition `index < 2` makes the loop stop after adding `2` and `4`. The program prints `6`.
