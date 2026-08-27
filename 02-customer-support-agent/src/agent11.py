customer_profile = {
    "name": "Ali",
    "order_id": "1001",
    "email": "ali@example.com"
}


def validate_input(message):
    if not message.strip():
        return False, "Your message cannot be empty."

    if len(message.strip()) < 3:
        return False, "Please provide a little more detail."

    return True, ""


def classify_issue(message):
    message = message.lower()

    if "not arrived" in message or "late" in message or "delivery" in message:
        return "delivery", 0.95

    if "wrong item" in message or "wrong product" in message:
        return "order_issue", 0.95

    if "refund" in message or "money back" in message:
        return "refund", 0.95

    if "password" in message or "login" in message or "account" in message:
        return "account", 0.90

    return "general", 0.20


def decide_action(issue, confidence):
    if confidence < 0.70:
        return "human_support"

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

def get_delivery_status(order_id):
    return f"Order #{order_id} is in transit and expected to arrive tomorrow."


def get_order_details(order_id):
    return f"Order #{order_id} contains 1 item: Wireless Headphones."


def check_refund_status(order_id):
    return f"Refund request for order #{order_id} is currently under review."


def get_account_help(email):
    return f"Account recovery instructions have been prepared for {email}."


def use_tool(action):
    if action == "check_delivery":
        return get_delivery_status(customer_profile["order_id"])

    if action == "check_order":
        return get_order_details(customer_profile["order_id"])

    if action == "review_refund":
        return check_refund_status(customer_profile["order_id"])

    if action == "account_help":
        return get_account_help(customer_profile["email"])

    return None


# -------------------------
# Human Escalation
# -------------------------

def escalate_to_human(issue, confidence):
    print("\nAgent: I am not confident enough to resolve this automatically.")
    print(f"Agent: Issue: {issue}")
    print(f"Agent: Confidence: {confidence:.2f}")
    print("Agent: I will escalate this request to human support.")


# -------------------------
# Conversation History
# -------------------------

conversation_history = []


def save_interaction(customer, issue, confidence, action, result):
    conversation_history.append({
        "customer": customer,
        "issue": issue,
        "confidence": confidence,
        "action": action,
        "result": result
    })


def show_history():
    print("\nConversation history:")

    if not conversation_history:
        print("No interactions yet.")
        return

    for number, interaction in enumerate(conversation_history, start=1):
        print(f"\nInteraction {number}")
        print(f"Customer: {interaction['customer']}")
        print(f"Issue: {interaction['issue']}")
        print(f"Confidence: {interaction['confidence']:.2f}")
        print(f"Action: {interaction['action']}")
        print(f"Result: {interaction['result']}")


# -------------------------
# Agent
# -------------------------

def support_agent():
    print("Customer Support Agent")
    print("----------------------")
    print(f"Welcome, {customer_profile['name']}!")
    print(f"Your order ID is #{customer_profile['order_id']}.")

    print("\nCommands:")
    print("  history  - show conversation history")
    print("  exit     - close the agent\n")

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

        valid, error_message = validate_input(customer)

        if not valid:
            print(f"\nAgent: {error_message}\n")
            continue

        issue, confidence = classify_issue(customer)
        action = decide_action(issue, confidence)

        print(f"\nAgent: Issue classified as: {issue}")
        print(f"Agent: Confidence: {confidence:.2f}")
        print(f"Agent: Action selected: {action}")

        if action == "human_support":
            escalate_to_human(issue, confidence)

            save_interaction(
                customer,
                issue,
                confidence,
                action,
                "Escalated to human support."
            )

        else:
            tool_result = use_tool(action)

            print(f"Tool result: {tool_result}")

            save_interaction(
                customer,
                issue,
                confidence,
                action,
                tool_result
            )

            print(
                f"Agent: {customer_profile['name']}, "
                "your request has been processed."
            )

        print("Agent: Thank you for contacting support.\n")


if __name__ == "__main__":
    support_agent()