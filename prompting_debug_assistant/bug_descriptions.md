# bug descriptions

## bug 1 — `bug1.py`

**Intended Behavior**  
Check whether a number is even. Print `True` for `4` and `False` for `5`.

**Issue Type**  
Syntax error.

**Notes**  
Python raises `SyntaxError` because the `if` statement is missing a colon.

## bug 2 — `bug2.py`

**Intended Behavior**  
Find the largest number in a non-empty list. For `[3, 8, 2]`, print `8`.

**Issue Type**  
Logic error.

**Notes**  
The comparison picks the smallest number, so the program prints `2`.

## bug 3 — `bug3.py`

**Intended Behavior**  
Calculate the average of a list. Print `4.0` for `[2, 4, 6]` and `0.0` for an empty list.

**Issue Type**  
Runtime exception.

**Notes**  
The program prints `4.0`, then raises `ZeroDivisionError` when it tries to divide by the length of the empty list.

## bug 4 — `bug4.py`

**Intended Behavior**  
Add two whole-number prices provided as strings. Print `15` for each pair of inputs, `("7", "8")` and `("12", "3")`.

**Issue Type**  
Data type misuse.

**Notes**  
The `+` operator joins the strings, so the program prints `78` and `123`.

## bug 5 — `bug5.c`

**Intended Behavior**  
Calculate how many boxes are needed to pack all the items. With a capacity of `5` items per box, print `3` for `11` items and `2` for `10` items.

**Issue Type**  
Integer division error.

**Notes**  
Integer division drops the remainder, so the program prints `2` for both examples. The first example leaves one item unpacked.

## bug 6 — `bug6.js`

**Intended Behavior**\
Add the integers from `1` through the given limit. Print `6` for a limit of `3` and `1` for a limit of `1`.

**Issue Type**\
Off-by-one error.

**Notes**\
The loop condition `number < limit` skips the limit itself. The program prints `3` for the first example and `0` for the second.
