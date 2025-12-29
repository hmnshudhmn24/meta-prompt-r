class PromptParser:
    def parse(self, prompt, task):
        return {
            "task": task,
            "tokens": prompt.split(),
            "length": len(prompt),
            "raw": prompt
        }
