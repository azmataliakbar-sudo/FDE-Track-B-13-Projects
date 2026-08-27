from src.agent17 import (
    validate_input,
    check_safety,
    classify_issue,
    decide_action,
    get_delivery_status,
    get_order_details,
    check_refund_status,
    get_account_help,
)


def test_valid_input():
    valid, message = validate_input(
        "My order has not arrived yet."
    )

    assert valid is True
    assert message == ""


def test_invalid_empty_input():
    valid, message = validate_input("")

    assert valid is False
    assert "empty" in message.lower()


def test_safety_rule():
    assert check_safety(
        "I have a legal complaint about your company."
    ) is True


def test_normal_request_is_not_sensitive():
    assert check_safety(
        "My order has not arrived yet."
    ) is False


def test_delivery_classification():
    issue, confidence = classify_issue(
        "My order has not arrived yet."
    )

    assert issue == "delivery"
    assert confidence == 0.95


def test_refund_classification():
    issue, confidence = classify_issue(
        "I want a refund."
    )

    assert issue == "refund"
    assert confidence == 0.95


def test_account_classification():
    issue, confidence = classify_issue(
        "I cannot login to my account."
    )

    assert issue == "account"
    assert confidence == 0.90


def test_low_confidence_requests_clarification():
    action = decide_action(
        "general",
        0.20
    )

    assert action == "clarify"


def test_delivery_action():
    action = decide_action(
        "delivery",
        0.95
    )

    assert action == "check_delivery"


def test_refund_action():
    action = decide_action(
        "refund",
        0.95
    )

    assert action == "review_refund"


def test_delivery_tool():
    result = get_delivery_status("1001")

    assert "Order #1001" in result
    assert "in transit" in result


def test_order_tool():
    result = get_order_details("1001")

    assert "Order #1001" in result
    assert "Wireless Headphones" in result


def test_refund_tool():
    result = check_refund_status("1001")

    assert "Refund request" in result
    assert "under review" in result


def test_account_tool():
    result = get_account_help(
        "ali@example.com"
    )

    assert "Account recovery" in result
    assert "ali@example.com" in result