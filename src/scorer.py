class PromptScorer:
    def score(self, prompt):
        clarity = min(1.0, 100 / max(len(prompt), 20))
        relevance = 0.8 if "Explain" in prompt or "Describe" in prompt else 0.6
        length_penalty = max(0.0, 1 - len(prompt) / 200)
        return round(0.4*clarity + 0.4*relevance + 0.2*length_penalty, 3)
