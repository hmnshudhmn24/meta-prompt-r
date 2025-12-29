import random

class PromptMutator:
    def mutate(self, prompt):
        strategies = [
            lambda p: p + " Be concise.",
            lambda p: p.replace("Explain", "Describe"),
            lambda p: "In simple terms, " + p,
            lambda p: p + " Include examples."
        ]
        return random.choice(strategies)(prompt)
