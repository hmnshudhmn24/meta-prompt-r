class PromptMemory:
    def __init__(self):
        self.history = []

    def store(self, prompt, score):
        self.history.append({"prompt": prompt, "score": score})

    def best(self):
        return max(self.history, key=lambda x: x["score"]) if self.history else None
