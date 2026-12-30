# Reflection on AI-Assisted Debugging

## Introduction

For a Holberton assignment, I organized a debugging exercise and delegated the work to AI in stages. AI created six short programs with deliberate bugs in Python, C, and JavaScript, described their expected behavior, diagnosed the errors, and saved the fixes in separate files. It also wrote the debugging log and reports. Keeping both versions made it possible to reproduce each bug and compare the results.

## Strengths

AI diagnosed the bugs quickly because the snippets were short and their expected behavior was documented. The missing colon in Python was straightforward because the error message pointed to it. The C example needed more explanation. Integer division gives two full boxes for eleven items when each box holds five, and the remaining item needs a third box. Following that example helped me understand why checking the remainder fixes the calculation.

## Weaknesses

I did not notice any weaknesses in this assignment. I would expect AI to have a harder time with a large codebase when the problem is undocumented or the expected behavior is unclear. In that case, I would first narrow down where the problem occurs and give AI a reproducible example with the expected and actual results.

## Human Role

My role was to organize the workflow, delegate each step, and check the results myself. I went through the explanations and fixes to make sure I understood why each bug happened and why the change worked. AI ran the original examples and additional cases, including an empty list for the average function and an exact fit for the box calculation. All twenty-three checks passed. For the box example, eleven items required three boxes, while ten items still required two. Seeing both results showed me when the remainder actually changed the answer.

### Trust in AI Suggestions

I trusted the suggestions enough to try them because they pointed to specific lines and explained the output. I accepted each fix after I understood the change and verified the results. My trust would be lower if I could not reproduce the bug or if the expected behavior were unclear. In that situation, I would treat the suggestion as a hypothesis and look for a test to check it.

## Conclusion

I think AI will become a regular part of debugging. I would use it again to diagnose bugs, compare fixes, and document the changes. I would still define what the code should do, understand the proposed fix, and check the result before calling the bug fixed.
