import logging


# =========================
# LOGGING
# =========================

logging.basicConfig(
    filename="support_agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================
# POLICY
# =========================

POLICY = {
    "minimum_confidence": 0.70,
    "max_clarification_attempts": 2,
    "sensitive_keywords": [
        "payment information",
        "bank account",
        "credit card",
        "legal complaint",
        "lawsuit",
        "chargeback"
    ]
}


# =========================
# CUSTOMER PROFILE
# =========================

customer_profile = {
    "name": "Ali",
    "order_id": "1001",
    "email": "ali@example.com"
}


# =========================
# CONVERSATION STATE
# =========================

conversation_history = []


# =========================
# INPUT VALIDATION
# =========================

def validate_input(message):

    if not message.strip():
        return False, "Your message cannot be empty."

    if len(message.strip()) < 3:
        return False, "Please provide a little more detail."

    return True, ""


# =========================
# SAFETY CHECK
# =========================

def check_safety(message):

    message = message.lower()

    for keyword in POLICY["sensitive_keywords"]:

        if keyword in message:
            return True

    return False


# =========================
# ISSUE CLASSIFICATION
# =========================

def classify_issue(message):

    message = message.lower()

    if (
        "not arrived" in message
        or "late" in message
        or "delivery" in message
    ):
        return "delivery", 0.95

    if (
        "wrong item" in message
        or "wrong product" in message
    ):
        return "order_issue", 0.95

    if (
        "refund" in message
        or "money back" in message
    ):
        return "refund", 0.95

    if (
        "password" in message
        or "login" in message
        or "account" in message
    ):
        return "account", 0.90

    return "general", 0.20


# =========================
# ACTION DECISION
# =========================

def decide_action(issue, confidence):

    if confidence < POLICY["minimum_confidence"]:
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


# =========================
# SUPPORT TOOLS
# =========================

def get_delivery_status(order_id):

    return (
        f"Order #{order_id} is in transit "
        "and expected to arrive tomorrow."
    )


def get_order_details(order_id):

    return (
        f"Order #{order_id} contains "
        "1 item: Wireless Headphones."
    )


def check_refund_status(order_id):

    return (
        f"Refund request for order #{order_id} "
        "is currently under review."
    )


def get_account_help(email):

    return (
        f"Account recovery instructions "
        f"are available for {email}."
    )


# =========================
# TOOL EXECUTION
# =========================

def use_tool(action):

    try:

        if action == "check_delivery":

            return get_delivery_status(
                customer_profile["order_id"]
            )

        if action == "check_order":

            return get_order_details(
                customer_profile["order_id"]
            )

        if action == "review_refund":

            return check_refund_status(
                customer_profile["order_id"]
            )

        if action == "account_help":

            return get_account_help(
                customer_profile["email"]
            )

        return None

    except Exception as error:

        logging.error(
            "Tool failure | action=%s | error=%s",
            action,
            error
        )

        return None


# =========================
# SAVE HISTORY
# =========================

def save_interaction(
    customer,
    issue,
    confidence,
    action,
    result
):

    conversation_history.append(
        {
            "customer": customer,
            "issue": issue,
            "confidence": confidence,
            "action": action,
            "result": result
        }
    )


# =========================
# SHOW HISTORY
# =========================

def show_history():

    print("\nConversation history:")

    if not conversation_history:

        print("No interactions yet.")
        return

    for number, interaction in enumerate(
        conversation_history,
        start=1
    ):

        print(f"\nInteraction {number}")

        print(
            f"Customer: "
            f"{interaction['customer']}"
        )

        print(
            f"Issue: "
            f"{interaction['issue']}"
        )

        print(
            f"Confidence: "
            f"{interaction['confidence']:.2f}"
        )

        print(
            f"Action: "
            f"{interaction['action']}"
        )

        print(
            f"Result: "
            f"{interaction['result']}"
        )


# =========================
# MAIN AGENT
# =========================

def support_agent():

    print("Customer Support Agent")
    print("----------------------")

    print(
        f"Welcome, {customer_profile['name']}!"
    )

    print(
        f"Your order ID is "
        f"#{customer_profile['order_id']}."
    )

    print("\nCommands:")

    print(
        "  history  - show conversation history"
    )

    print(
        "  exit     - close the agent\n"
    )

    clarification_attempts = 0

    logging.info(
        "Support agent started."
    )

    while True:

        customer = input("Customer: ")

        # =========================
        # EXIT
        # =========================

        if customer.lower() == "exit":

            print("\nAgent: Goodbye!")

            logging.info(
                "Support agent stopped."
            )

            show_history()

            break

        # =========================
        # HISTORY
        # =========================

        if customer.lower() == "history":

            show_history()
            print()

            continue

        # =========================
        # VALIDATION
        # =========================

        valid, error_message = validate_input(
            customer
        )

        if not valid:

            print(
                f"\nAgent: {error_message}\n"
            )

            logging.warning(
                "Invalid input: %s",
                customer
            )

            continue

        # =========================
        # SAFETY GUARD
        # =========================

        if check_safety(customer):

            print(
                "\nAgent: Safety rule triggered."
            )

            print(
                "Agent: Safety confidence: 1.00"
            )

            print(
                "Agent: This request requires "
                "human support."
            )

            print(
                "Agent: I will escalate this request "
                "to a human representative.\n"
            )

            logging.warning(
                "Sensitive request escalated: %s",
                customer
            )

            save_interaction(
                customer,
                "sensitive",
                1.00,
                "human_support",
                "Escalated because of safety rule."
            )

            clarification_attempts = 0

            continue

        # =========================
        # CLASSIFICATION
        # =========================

        issue, confidence = classify_issue(
            customer
        )

        action = decide_action(
            issue,
            confidence
        )

        print(
            f"\nAgent: Issue classified as: "
            f"{issue}"
        )

        print(
            f"Agent: Confidence: "
            f"{confidence:.2f}"
        )

        print(
            f"Agent: Action selected: "
            f"{action}"
        )

        logging.info(
            "Classification | issue=%s | "
            "confidence=%.2f | action=%s",
            issue,
            confidence,
            action
        )

        # =========================
        # LOW CONFIDENCE
        # =========================

        if action == "clarify":

            clarification_attempts += 1

            if (
                clarification_attempts
                <= POLICY["max_clarification_attempts"]
            ):

                print(
                    "\nAgent: I need a little more "
                    "information before I can help."
                )

                print(
                    f"Agent: Clarification attempt "
                    f"{clarification_attempts} of "
                    f"{POLICY['max_clarification_attempts']}."
                )

                print(
                    "Agent: Could you please explain "
                    "what is wrong with your request?\n"
                )

                continue

            print(
                "\nAgent: I still cannot confidently "
                "identify your request."
            )

            print(
                "Agent: I will escalate this to "
                "human support.\n"
            )

            logging.warning(
                "Clarification limit reached: %s",
                customer
            )

            save_interaction(
                customer,
                issue,
                confidence,
                "human_support",
                "Escalated after clarification limit."
            )

            clarification_attempts = 0

            continue

        # =========================
        # NORMAL TOOL EXECUTION
        # =========================

        clarification_attempts = 0

        tool_result = use_tool(action)

        if tool_result:

            print(
                f"Tool result: {tool_result}"
            )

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

        else:

            print(
                "\nAgent: I am unable to access "
                "the required support system right now."
            )

            print(
                "Agent: I will escalate this request "
                "to human support."
            )

            logging.error(
                "Action failed and was escalated: %s",
                action
            )

            save_interaction(
                customer,
                issue,
                confidence,
                "human_support",
                "Tool failure; escalated to human support."
            )

        print(
            "Agent: Thank you for contacting support.\n"
        )


# =========================
# START PROGRAM
# =========================

if __name__ == "__main__":
    support_agent()