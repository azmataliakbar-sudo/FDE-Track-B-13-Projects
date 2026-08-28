customer_profile = {
    "name": "Ali",
    "order_id": "1001",
    "email": "ali@example.com"
}

MAX_CLARIFICATION_ATTEMPTS = 2


def validate_input(message):
    if not message.strip():
        return False, "Your message cannot be empty."

    if len(message.strip()) < 3:
        return False, "Please provide a little more detail."

    return True, ""


def check_safety(message):
    message = message.lower()

    sensitive_keywords = [
        "payment information",
        "bank account",
        "credit card",
        "legal complaint",
        "lawsuit",
        "chargeback"
    ]

    for keyword in sensitive_keywords:
        if keyword in message:
            return True

    return False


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
        return "clarify"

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
# History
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

    clarification_attempts = 0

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

        # Safety check happens BEFORE normal classification.
        if check_safety(customer):
            print("\nAgent: Safety rule triggered.")
            print("Agent: This request requires human support.")
            print("Agent: I will escalate your request to a human representative.\n")

            save_interaction(
                customer,
                "sensitive",
                1.00,
                "human_support",
                "Escalated because of safety rule."
            )

            continue

        issue, confidence = classify_issue(customer)
        action = decide_action(issue, confidence)

        print(f"\nAgent: Issue classified as: {issue}")
        print(f"Agent: Confidence: {confidence:.2f}")
        print(f"Agent: Action selected: {action}")

        if action == "clarify":
            clarification_attempts += 1

            if clarification_attempts <= MAX_CLARIFICATION_ATTEMPTS:
                print(
                    f"\nAgent: I need a little more information "
                    f"before I can help."
                )
                print(
                    f"Agent: Clarification attempt "
                    f"{clarification_attempts} of "
                    f"{MAX_CLARIFICATION_ATTEMPTS}."
                )
                print(
                    "Agent: Could you please explain what is wrong "
                    "with your request?\n"
                )
                continue

            print(
                "\nAgent: I still cannot confidently identify "
                "your request."
            )
            print("Agent: I will escalate this to human support.\n")

            save_interaction(
                customer,
                issue,
                confidence,
                "human_support",
                "Escalated after clarification limit."
            )

            clarification_attempts = 0
            continue

        clarification_attempts = 0

        tool_result = use_tool(action)

        if tool_result:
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