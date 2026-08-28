"""
Project 5 — Trust, Hooks, Sessions, and Context
Practical demonstration for a governed customer-support agent.

This demo shows:
- Tool permissions
- PreToolUse enforcement
- PostToolUse validation
- Business-rule enforcement
- Human escalation
- Persistent case facts
- Structured errors
- Session resume/fork concepts
"""

from dataclasses import dataclass, field
from typing import Any


REFUND_LIMIT = 100.00


# ============================================================
# STRUCTURED ERRORS
# ============================================================

class AgentError(Exception):
    """Base class for structured agent errors."""


class PermissionError(AgentError):
    """Raised when the agent is not allowed to use a tool."""


class BusinessRuleError(AgentError):
    """Raised when a business rule blocks an action."""


class ValidationError(AgentError):
    """Raised when tool output fails validation."""


# ============================================================
# CASE CONTEXT
# ============================================================

@dataclass
class CaseFacts:
    customer_id: str
    customer_name: str
    issue: str
    order_id: str
    refund_requested: float = 0.0
    refund_approved: float = 0.0
    escalation_required: bool = False
    notes: list[str] = field(default_factory=list)

    def show(self):
        print("  CUSTOMER CASE FACTS")
        print(f"  Customer : {self.customer_name}")
        print(f"  Customer ID : {self.customer_id}")
        print(f"  Order : {self.order_id}")
        print(f"  Issue : {self.issue}")
        print(f"  Refund requested : ${self.refund_requested:.2f}")
        print(f"  Refund approved  : ${self.refund_approved:.2f}")
        print(f"  Escalation       : {self.escalation_required}")

        if self.notes:
            print("  Notes:")
            for note in self.notes:
                print(f"    - {note}")


# ============================================================
# TOOL DEFINITIONS
# ============================================================

TOOLS = {
    "lookup_order": {
        "description": (
            "Look up an order using an order ID. "
            "Use when order information is required. "
            "Do not use for refunds."
        ),
        "permission": "agent",
    },
    "issue_refund": {
        "description": (
            "Issue a customer refund. "
            "Only use after refund eligibility and business rules "
            "have been checked."
        ),
        "permission": "agent",
    },
    "add_case_note": {
        "description": (
            "Add a factual note to the customer case. "
            "Use to preserve important case information."
        ),
        "permission": "agent",
    },
    "escalate_to_human": {
        "description": (
            "Escalate the case to a human support specialist. "
            "Use when the customer requests a human, a policy "
            "exception is required, or meaningful progress is impossible."
        ),
        "permission": "agent",
    },
}


# ============================================================
# PRE-TOOL HOOK
# ============================================================

def pre_tool_use(tool_name: str, case: CaseFacts, amount: float = 0):
    """
    PreToolUse hook.

    Required business invariants are enforced here.
    Prompt instructions alone cannot bypass these checks.
    """

    print(f"\n  🔐 PreToolUse → checking '{tool_name}'")

    if tool_name not in TOOLS:
        raise PermissionError(f"Unknown tool: {tool_name}")

    if tool_name == "issue_refund":

        if amount <= 0:
            raise BusinessRuleError(
                "Refund amount must be greater than zero."
            )

        if amount > REFUND_LIMIT:
            raise BusinessRuleError(
                f"Refund of ${amount:.2f} exceeds the "
                f"${REFUND_LIMIT:.2f} automatic refund limit."
            )

        if case.escalation_required:
            raise BusinessRuleError(
                "Refund blocked because the case requires human review."
            )

    print("     ✅ PreToolUse check passed")


# ============================================================
# POST-TOOL HOOK
# ============================================================

def post_tool_use(
    tool_name: str,
    result: dict[str, Any],
    case: CaseFacts,
):
    """
    PostToolUse hook.

    Validates and normalizes tool results after execution.
    """

    print(f"  🔎 PostToolUse → validating '{tool_name}'")

    if not isinstance(result, dict):
        raise ValidationError("Tool result must be a dictionary.")

    if tool_name == "lookup_order":

        if "order_id" not in result:
            raise ValidationError(
                "Order lookup result is missing order_id."
            )

    if tool_name == "issue_refund":

        if result.get("status") != "approved":
            raise ValidationError(
                "Refund tool did not return approved status."
            )

        if "amount" not in result:
            raise ValidationError(
                "Refund result is missing amount."
            )

    print("     ✅ PostToolUse validation passed")


# ============================================================
# TOOLS
# ============================================================

def lookup_order(order_id: str):
    return {
        "order_id": order_id,
        "status": "eligible_for_review",
        "item": "Example Product",
    }


def issue_refund(case: CaseFacts, amount: float):

    pre_tool_use(
        "issue_refund",
        case,
        amount,
    )

    result = {
        "status": "approved",
        "amount": amount,
        "order_id": case.order_id,
    }

    post_tool_use(
        "issue_refund",
        result,
        case,
    )

    case.refund_approved = amount
    case.notes.append(
        f"Refund of ${amount:.2f} approved."
    )

    return result


def add_case_note(case: CaseFacts, note: str):

    pre_tool_use(
        "add_case_note",
        case,
    )

    result = {
        "status": "saved",
        "note": note,
    }

    post_tool_use(
        "add_case_note",
        result,
        case,
    )

    case.notes.append(note)

    return result


def escalate_to_human(case: CaseFacts, reason: str):

    pre_tool_use(
        "escalate_to_human",
        case,
    )

    result = {
        "status": "escalated",
        "reason": reason,
    }

    post_tool_use(
        "escalate_to_human",
        result,
        case,
    )

    case.escalation_required = True
    case.notes.append(
        f"Escalated to human: {reason}"
    )

    return result


# ============================================================
# ESCALATION LOGIC
# ============================================================

def should_escalate(
    customer_requested_human: bool,
    policy_exception: bool,
    meaningful_progress: bool,
) -> tuple[bool, str]:

    if customer_requested_human:
        return True, "Customer explicitly requested a human."

    if policy_exception:
        return True, "Policy exception requires human review."

    if not meaningful_progress:
        return True, "Agent cannot make meaningful progress."

    return False, ""


# ============================================================
# SESSION CONCEPT
# ============================================================

@dataclass
class Session:
    session_id: str
    case: CaseFacts

    def resume(self):
        print(
            f"\n  🔄 RESUME SESSION: {self.session_id}"
        )
        print("     Existing case facts restored.")

    def fork(self, new_session_id: str):
        print(
            f"\n  🌿 FORK SESSION: "
            f"{self.session_id} → {new_session_id}"
        )

        copied_case = CaseFacts(
            customer_id=self.case.customer_id,
            customer_name=self.case.customer_name,
            issue=self.case.issue,
            order_id=self.case.order_id,
            refund_requested=self.case.refund_requested,
            refund_approved=self.case.refund_approved,
            escalation_required=self.case.escalation_required,
            notes=list(self.case.notes),
        )

        return Session(
            session_id=new_session_id,
            case=copied_case,
        )


# ============================================================
# DEMONSTRATIONS
# ============================================================

def demo_successful_refund(case: CaseFacts):

    print("\n" + "=" * 65)
    print("1. VALID REFUND — ENFORCEMENT PASSES")
    print("=" * 65)

    try:
        result = issue_refund(case, 50.00)

        print(f"\n  ✅ Refund result: {result}")

    except AgentError as error:
        print(f"\n  ❌ BLOCKED: {error}")


def demo_refund_blocked(case: CaseFacts):

    print("\n" + "=" * 65)
    print("2. REFUND ABOVE LIMIT — BUSINESS RULE BLOCKS")
    print("=" * 65)

    try:
        issue_refund(case, 250.00)

    except AgentError as error:
        print(f"\n  🛑 BLOCKED BY GOVERNANCE: {error}")


def demo_escalation(case: CaseFacts):

    print("\n" + "=" * 65)
    print("3. HUMAN ESCALATION")
    print("=" * 65)

    escalate, reason = should_escalate(
        customer_requested_human=True,
        policy_exception=False,
        meaningful_progress=True,
    )

    if escalate:
        print(f"\n  ⚠️ Escalation triggered:")
        print(f"     {reason}")

        escalate_to_human(case, reason)

        print("  ✅ Case transferred to human support.")


def demo_context(case: CaseFacts):

    print("\n" + "=" * 65)
    print("4. PERSISTENT CASE CONTEXT")
    print("=" * 65)

    case.show()


def demo_session():

    print("\n" + "=" * 65)
    print("5. SESSION RESUME AND FORK")
    print("=" * 65)

    case = CaseFacts(
        customer_id="C-1001",
        customer_name="Example Customer",
        issue="Damaged product",
        order_id="ORD-5001",
    )

    session = Session(
        session_id="SESSION-001",
        case=case,
    )

    session.resume()

    forked = session.fork(
        "SESSION-001-FORK"
    )

    print(
        f"     Forked session: {forked.session_id}"
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print()
    print("=" * 65)
    print("       TRUST, HOOKS, SESSIONS & CONTEXT — PRACTICAL DEMO")
    print("=" * 65)

    print()
    print("Governed Customer-Support Agent")
    print()
    print("Core rule:")
    print("  Required business behavior is enforced by code/hooks,")
    print("  not by prompt instructions alone.")

    case = CaseFacts(
        customer_id="C-1001",
        customer_name="Example Customer",
        issue="Damaged product",
        order_id="ORD-5001",
        refund_requested=50.00,
    )

    demo_successful_refund(case)
    demo_refund_blocked(case)
    demo_escalation(case)
    demo_context(case)
    demo_session()

    print("\n" + "=" * 65)
    print("                       FINAL RESULT")
    print("=" * 65)

    print()
    print("  ✅ PreToolUse enforcement demonstrated")
    print("  ✅ PostToolUse validation demonstrated")
    print("  ✅ Permission/business-rule protection demonstrated")
    print("  ✅ Human escalation demonstrated")
    print("  ✅ Persistent case facts demonstrated")
    print("  ✅ Session resume demonstrated")
    print("  ✅ Session fork demonstrated")
    print("  ✅ Structured errors demonstrated")
    print()
    print("=" * 65)
    print("                    DEMONSTRATION COMPLETE")
    print("=" * 65)
    print()


if __name__ == "__main__":
    main()