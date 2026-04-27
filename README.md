# Refund Eligibility Checker

## Video Link：https://youtu.be/01MaKCMEOZU



## What this skill does
The `refund-eligibility-checker` skill determines whether a customer order is eligible for a refund based on a fixed refund-policy window. It calculates the number of days between the order date and the current date, makes a deterministic eligibility decision, and drafts a customer-facing reply.

## Why I chose this skill
I chose this skill because it is a narrow and reusable workflow where code is genuinely required. A language model alone may miscalculate dates or apply the refund rule inconsistently, but Python can reliably perform the date calculation and enforce the policy window. This makes it a good example of a skill where the script is central to the workflow rather than decorative.

## How to use it
This skill is used when a refund request depends on a simple date-based policy.

Example command:

```bash
python python agents/skills/refund-eligibility-checker/scripts/refund_checker.py "Hi, I would like a refund for my damaged item." 2025-04-01 2025-04-20 30
```

## What the script does
Expected inputs:

-customer email text
-order date
-current date
-refund policy window in days

Expected output:

-eligibility decision
-days since purchase
-explanation
-drafted customer reply


## What the script does
The Python script performs the deterministic part of the workflow. It:

parses the order date and current date
validates the input format
calculates the number of days since purchase
compares that value to the refund policy window
returns a structured result
drafts a reply that matches the decision

## What worked well
This skill worked well for normal cases, edge cases, and decline cases. The script correctly handled:

a standard eligible refund request
a boundary case at exactly 30 days
a request outside the refund window

The output was structured, consistent, and easy to interpret.



## What limitations remain
This skill only handles simple date-based refund rules. It does not:

issue actual refunds
override company policy
handle special exceptions
resolve disputes or fraud cases
process requests with missing required information unless the user provides clarification

The drafted reply is also template-based and does not yet adapt to more complex customer service situations.

