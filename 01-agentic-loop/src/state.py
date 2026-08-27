class AgentState:
    def __init__(self):
        self.attempts = 0
        self.last_result = None
        self.completed = False

    def record_attempt(self):
        self.attempts += 1

    def record_result(self, result):
        self.last_result = result

    def complete(self):
        self.completed = True

    def show(self):
        return {
            "attempts": self.attempts,
            "last_result": self.last_result,
            "completed": self.completed
        }