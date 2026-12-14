# Trigger cases for <skill-name>

Run each prompt in a fresh session with only this skill installed. Mark the result. Re-run after every change to the description.

## Should fire

| # | Prompt | Fired? |
|---|---|---|
| 1 | <a plain request in the user's words> | |
| 2 | <the same request with a file named> | |
| 3 | <a casual or short version> | |
| 4 | <a request that uses a different verb> | |
| 5 | <a request with extra context around it> | |
| 6 | <a request in the middle of a longer task> | |
| 7 | <a request that names the file type only> | |
| 8 | <a request with a typo or slang> | |
| 9 | <a request that follows an earlier answer> | |
| 10 | <the hardest case that should still fire> | |

## Should not fire

| # | Prompt | Stayed quiet? |
|---|---|---|
| 1 | <a nearby task the "Don't use for" line names> | |
| 2 | <the same file type, a different job> | |
| 3 | <the same job, a different file type> | |
| 4 | <a general question about the topic> | |
| 5 | <a request for another skill's job> | |
| 6 | <a request to write the skill itself> | |
| 7 | <a vague request with no file> | |
| 8 | <a request that mentions the keywords in passing> | |
| 9 | <an unrelated coding task> | |
| 10 | <the closest miss you can think of> | |
