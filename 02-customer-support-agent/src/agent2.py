def classify_issue(message):
    message = message.lower()

    if "not arrived" in message or "late" in message or "delivery" in message:
        return "delivery"

    if "wrong item" in message or "wrong product" in message:
        return "order_issue"

    if "refund" in message or "money back" in message:
        return "refund"

    if "password" in message or "login" in message or "account" in message:
        return "account"

    return "general"


def support_agent():
    print("Customer Support Agent")
    print("----------------------")

    customer = input("Customer: ")

    issue = classify_issue(customer)

    print(f"\nAgent: I classified your issue as: {issue}")

    if issue == "delivery":
        print("Agent: Your request appears to be about an order delivery.")
    elif issue == "order_issue":
        print("Agent: Your request appears to be about an incorrect order.")
    elif issue == "refund":
        print("Agent: Your request appears to be about a refund.")
    elif issue == "account":
        print("Agent: Your request appears to be about your account.")
    else:
        print("Agent: Your request needs general support.")

    print("Agent: Thank you for contacting support.")


if __name__ == "__main__":
    support_agent()