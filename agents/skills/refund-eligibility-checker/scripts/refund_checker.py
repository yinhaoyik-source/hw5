from datetime import datetime
import json
import sys


def check_refund_eligibility(order_date_str, current_date_str, policy_window_days):
    """
    Determine whether an order is eligible for a refund based on
    the number of days between order_date and current_date.
    """

    try:
        order_date = datetime.strptime(order_date_str, "%Y-%m-%d").date()
        current_date = datetime.strptime(current_date_str, "%Y-%m-%d").date()
    except ValueError:
        return {
            "error": "Invalid date format. Use YYYY-MM-DD."
        }

    if current_date < order_date:
        return {
            "error": "Current date cannot be earlier than order date."
        }

    days_since_purchase = (current_date - order_date).days
    eligible = days_since_purchase <= policy_window_days

    if eligible:
        reason = f"The order is within the {policy_window_days}-day refund window."
    else:
        reason = f"The order is outside the {policy_window_days}-day refund window."

    return {
        "eligible": eligible,
        "days_since_purchase": days_since_purchase,
        "reason": reason
    }


def draft_reply(customer_email_text, eligibility_result):
    """
    Draft a simple customer-facing reply based on the refund decision.
    """

    if "error" in eligibility_result:
        return (
            "Hi, thank you for reaching out. "
            "I was unable to evaluate the refund request because of missing or invalid date information. "
            "Please confirm the order date and current date in YYYY-MM-DD format."
        )

    if eligibility_result["eligible"]:
        return (
            "Hi, thank you for reaching out. "
            "I checked your order and it is still within our refund window. "
            "Your request appears eligible based on the purchase date."
        )
    else:
        return (
            "Hi, thank you for reaching out. "
            "I checked your order and it appears to be outside our refund window based on the purchase date. "
            "At this stage, the request would not qualify under the standard refund policy."
        )


def main():
    """
    Example usage:
    python refund_checker.py "I want a refund for my order." 2025-04-01 2025-04-20 30
    """

    if len(sys.argv) != 5:
        print("Usage: python refund_checker.py <customer_email_text> <order_date> <current_date> <policy_window_days>")
        print('Example: python refund_checker.py "I want a refund." 2025-04-01 2025-04-20 30')
        return

    customer_email_text = sys.argv[1]
    order_date_str = sys.argv[2]
    current_date_str = sys.argv[3]

    try:
        policy_window_days = int(sys.argv[4])
    except ValueError:
        print(json.dumps({"error": "policy_window_days must be an integer."}, indent=2))
        return

    result = check_refund_eligibility(order_date_str, current_date_str, policy_window_days)
    reply = draft_reply(customer_email_text, result)

    output = {
        **result,
        "reply": reply
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()