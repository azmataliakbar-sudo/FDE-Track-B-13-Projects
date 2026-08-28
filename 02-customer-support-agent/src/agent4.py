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


def decide_action(issue):
    if issue == "delivery":
        return "check_delivery"

    if issue == "order_issue":
        return "check_order"

    if issue == "refund":
        return "review_refund"

    if issue == "account":
        return "account_help"

    return "human_support"


def respond(issue, action):
    print(f"\nAgent: Issue classified as: {issue}")
    print(f"Agent: Action selected: {action}")

    if action == "check_delivery":
        print("Agent: I will check the delivery status of your order.")

    elif action == "check_order":
        print("Agent: I will check your order details.")

    elif action == "review_refund":
        print("Agent: I will review your refund request.")

    elif action == "account_help":
        print("Agent: I will help you with your account.")

    else:
        print("Agent: I will connect you with human support.")


def support_agent():
    print("Customer Support Agent")
    print("----------------------")
    print("Type 'exit' to close the agent.\n")

    while True:
        customer = input("Customer: ")

        if customer.lower() == "exit":
            print("\nAgent: Goodbye!")
            break

        issue = classify_issue(customer)
        action = decide_action(issue)

        respond(issue, action)

        print("Agent: Thank you for contacting support.\n")


if __name__ == "__main__":
    support_agent()