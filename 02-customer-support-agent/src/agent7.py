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


# -------------------------
# Tools
# -------------------------

def get_delivery_status():
    return "Order #1001 is in transit and expected to arrive tomorrow."


def get_order_details():
    return "Order #1001 contains 1 item: Wireless Headphones."


def check_refund_status():
    return "Refund request received. It is currently under review."


def get_account_help():
    return "Account recovery instructions are available."


def use_tool(action):
    if action == "check_delivery":
        return get_delivery_status()

    if action == "check_order":
        return get_order_details()

    if action == "review_refund":
        return check_refund_status()

    if action == "account_help":
        return get_account_help()

    return "No tool available."


# -------------------------
# Conversation Memory
# -------------------------

conversation_history = []


def save_interaction(customer, issue, action, result):
    conversation_history.append({
        "customer": customer,
        "issue": issue,
        "action": action,
        "result": result
    })


def show_history():
    print("\nConversation history:")

    for number, interaction in enumerate(conversation_history, start=1):
        print(f"\nInteraction {number}")
        print(f"Customer: {interaction['customer']}")
        print(f"Issue: {interaction['issue']}")
        print(f"Action: {interaction['action']}")
        print(f"Result: {interaction['result']}")


# -------------------------
# Agent
# -------------------------

def support_agent():
    print("Customer Support Agent")
    print("----------------------")
    print("Type 'history' to view conversation history.")
    print("Type 'exit' to close the agent.\n")

    while True:
        customer = input("Customer: ")

        if customer.lower() == "exit":
            print("\nAgent: Goodbye!")
            show_history()
            break

        if customer.lower() == "history":
            show_history()
            print()
            continue

        issue = classify_issue(customer)
        action = decide_action(issue)

        print(f"\nAgent: Issue classified as: {issue}")
        print(f"Agent: Action selected: {action}")

        tool_result = use_tool(action)

        print(f"Tool result: {tool_result}")

        save_interaction(
            customer,
            issue,
            action,
            tool_result
        )

        print("Agent: Thank you for contacting support.\n")


if __name__ == "__main__":
    support_agent()