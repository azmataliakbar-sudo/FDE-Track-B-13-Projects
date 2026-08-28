def test_initial_state():
    state = {
        "attempts": 0,
        "last_result": None,
        "completed": False
    }

    assert state["attempts"] == 0
    assert state["last_result"] is None
    assert state["completed"] is False


def test_state_after_tool():
    state = {
        "attempts": 1,
        "last_result": "00:06:42",
        "completed": False
    }

    assert state["attempts"] == 1
    assert state["last_result"] == "00:06:42"
    assert state["completed"] is False


def test_completed_state():
    state = {
        "attempts": 2,
        "last_result": "00:06:58",
        "completed": True
    }

    assert state["attempts"] == 2
    assert state["last_result"] == "00:06:58"
    assert state["completed"] is True