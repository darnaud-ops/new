# Changelog: ticket-contract prompt

Three versioned files and this changelog are used in place of a prompt saved in Bedrock Prompt Management. On this account an organization policy denies `bedrock:ListPrompts` in us-west-2, the Region used for the lab. The call works in us-east-2, where saving a prompt was not tried. Counts are from the December 22, 2026 run on 20 tickets.

## v1, plain instruction
One sentence that asks for a JSON object. Valid JSON 20 of 20, all keys 20 of 20, in enum 0 of 20. `escalate` was a real boolean in 4 of 20.

## v2, schema block
Added the word ONLY, the schema, the closed enums, and the boolean rule. This fixed the wrong values in v1. 20 of 20 on all three levels and on the boolean check. Mean output tokens went from 25.95 to 19.00.

## v3, schema block and two examples
Added two worked examples. They were written before v2 was run and did not come from v2 failures, since v2 had none. 20 of 20 again. Mean output tokens went from 19.00 to 15.00, and mean input tokens went from 87.85 to 150.85.

## Which version to use
`ticket_contract.py` uses v3, the final version in the lab. On this evidence v2 is the better value, because it reached the same score at a lower cost.
