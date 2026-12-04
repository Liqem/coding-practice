# Standing rules for this repo

This is a public engineering practice log. Never mention interviews, job hunting, specific companies or assessments in any file or commit message. Never use em dashes. Never write or change my solutions.

## When I paste a problem

The paste has these fields: Problem / Solution / My test cases / Passed first time / Edge case missed / Lesson / Minutes.

1. Create the file with `new_problem.py` in the right `algorithms/` folder.
2. Use MY solution as the main function (convert LeetCode's `class Solution` into a plain function). Add any alternative versions I give and test all of them with pytest parametrize.
3. Turn MY test cases into pytest tests. Do not invent extra tests. Leave out tests outside the problem's constraints and tell me why. If I report a missed edge case, add that one test with a comment saying it was added after the failure.
4. Fill the docstring: link, pattern, constraints, approach, time and space complexity, and notes on any failed attempt.
5. Append a row to `practice_log.csv` using today's date and `passed_first_time` exactly as I report it.
6. Run pytest. If anything fails, stop and show me; never change my solution.
7. Commit (for example "p0242 valid anagram: Counter solution, 10 tests") and push.
8. Tell me any gaps you see in my tests as advice, and confirm the push.

## Commits

Use the GitHub noreply identity configured in this repo (name Liqem). End commit messages with:

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
