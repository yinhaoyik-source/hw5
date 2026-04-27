---
name: refund-eligibility-checker
description: Checks whether a customer order is eligible for a refund by calculating the number of days between the order date and the current date, compares that result to a fixed refund-policy window, and drafts a customer-facing reply. Use this skill when the task requires precise refund deadline calculation plus a clear response message. Do not use it for issuing actual refunds, overriding company policy, or handling complex dispute cases.
---

# Refund Eligibility Checker and Reply Drafter

## When to use this skill
Use this skill when a user needs to determine whether an order is still eligible for a refund under a simple date-based refund policy, and also wants a draft reply to send to the customer.

Examples:
- A customer asks whether they can still get a refund.
- A support agent wants a quick eligibility check based on order date.
- A workflow needs both a deterministic refund decision and a polite response draft.

## When not to use this skill
Do not use this skill when:
- the refund decision depends on complex business exceptions
- the policy is unclear or not date-based
- the task requires issuing or processing a real refund
- the case involves fraud, disputes, legal escalation, or manager approval
- required inputs such as order date are missing and cannot be clarified

## Expected inputs
The skill expects:
- customer email text
- order date
- current date
- refund policy window in days

Optional inputs:
- order ID
- refund reason

## Step-by-step instructions
1. Read the customer request and identify whether the task is specifically about refund eligibility.
2. Collect the required inputs: customer email text, order date, current date, and refund policy window in days.
3. Pass the deterministic date calculation task to the Python script.
4. Calculate the number of days between the order date and the current date.
5. Compare that value to the refund policy window.
6. Return a deterministic decision:
   - eligible
   - not eligible
7. Provide a short explanation of the result.
8. Draft a polite customer-facing reply that matches the decision.
9. Keep the response consistent with the script result. Do not invent exceptions or override the rule.

## Expected output format
The output should be structured and include:
- eligibility decision
- days since purchase
- explanation
- drafted reply

Example:

```json
{
  "eligible": true,
  "days_since_purchase": 18,
  "reason": "The order is within the 30-day refund window.",
  "reply": "Hi, thanks for reaching out. I checked your order and it is still within our 30-day refund window, so your purchase is eligible for a refund."
}
```

## Important limitations and checks
- This skill only handles simple date-based refund rules.
- Do not use it to issue actual refunds.
- Do not override company policy.
- If the order date is missing or invalid, ask for clarification.
- If the current date is earlier than the order date, return an error.
- Keep the drafted reply consistent with the script result.