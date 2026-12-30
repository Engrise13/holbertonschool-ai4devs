# Reflection on AI-Assisted Debugging

## Introduction

For a Holberton assignment, I delegated the creation of six short programs with deliberate bugs in Python, C, and JavaScript to AI. I broke the assignment into stages and assigned each stage in order. AI described how each program should behave, diagnosed the bugs, saved the corrected versions separately, and wrote the debugging log, validation report, and a short report for each bug. Keeping the original snippets made it easy to reproduce the problems and compare the behavior before and after each fix.

## Strengths

AI handled every part of this assignment easily. The snippets were small, and the expected behavior was already documented, so the assistant had enough context to diagnose each problem quickly. It also explained its suggestions in detail and turned the work into readable reports. The easiest bug for me to understand was the missing colon in Python because the error message pointed straight to it. The C program that calculated how many boxes were needed for eleven items took me the most thought. The explanation walked through why integer division gives two full boxes, why one item is still left over, and how checking the remainder accounts for that item. Following those steps helped me understand why the fix worked.

## Weaknesses

I did not notice any weaknesses in how AI handled this particular assignment. I would expect a harder time in a very large codebase, especially if the problem is undocumented or the expected behavior is unclear. A snippet can be enough when the cause is local, like a missing colon. In a larger project, the output might depend on code several files away or on assumptions that the prompt leaves out. In that situation, I would first narrow down where the problem occurs and give the assistant a reproducible example.

## Human Role

My role was to delegate each step, organize the workflow, and check that the results matched the assignment. I reviewed the fixes and made sure I could follow the reasoning behind them. AI ran the original examples and added edge cases, such as passing an empty list to the average function or checking how the box calculation handles an exact fit. All twenty-three checks passed. The checks mattered because a program can run successfully and still give the wrong answer, as several of the original snippets did.

### Trust in AI Suggestions

I trusted the AI's suggestions enough to try them because they pointed to specific lines and explained the behavior I saw. I trusted each fix as a solution only after I could follow the explanation and verify the results against the expected behavior. For the C example, checking eleven items showed that the extra box was added. Checking ten items showed that an exact fit still used two boxes. My trust would be lower if the expected behavior were unclear or I could not reproduce the bug. In that situation, I would treat the suggestion as a hypothesis and look for a test that could confirm or disprove it.

## Conclusion

I think AI will become a regular part of how developers debug code. I would use it again to get a first diagnosis, compare possible fixes, and document what changed. I would still define the expected behavior myself and check the result before treating a bug as fixed.
