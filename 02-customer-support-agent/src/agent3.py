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


def respond_to_customer(issue):
    if issue == "delivery":
        return "Your request appears to be about an order delivery."

    if issue == "order_issue":
        return "Your request appears to be about an incorrect order."

    if issue == "refund":
        return "Your request appears to be about a refund."

    if issue == "account":
        return "Your request appears to be about your account."

    return "Your request needs general support."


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
        response = respond_to_customer(issue)

        print(f"\nAgent: I classified your issue as: {issue}")
        print(f"Agent: {response}")
        print("Agent: Thank you for contacting support.\n")


if __name__ == "__main__":
    support_agent()