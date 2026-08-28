from src.state import AgentState


def test_initial_state():
    state = AgentState()

    assert state.attempts == 0
    assert state.last_result is None
    assert state.completed is False


def test_record_attempt():
    state = AgentState()

    state.record_attempt()
    state.record_attempt()

    assert state.attempts == 2


def test_record_result():
    state = AgentState()

    state.record_result("00:21:56")

    assert state.last_result == "00:21:56"


def test_complete():
    state = AgentState()

    state.complete()

    assert state.completed is True


def test_show_state():
    state = AgentState()

    state.record_attempt()
    state.record_result("00:21:56")
    state.complete()

    assert state.show() == {
        "attempts": 1,
        "last_result": "00:21:56",
        "completed": True
    }