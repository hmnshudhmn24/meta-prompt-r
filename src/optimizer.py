from .prompt_parser import PromptParser
from .mutator import PromptMutator
from .synthesizer import TaskSynthesizer
from .scorer import PromptScorer
from .feedback_loop import FeedbackLoop
from .memory import PromptMemory

class MetaPromptOptimizer:
    def __init__(self):
        self.parser = PromptParser()
        self.mutator = PromptMutator()
        self.synthesizer = TaskSynthesizer()
        self.scorer = PromptScorer()
        self.feedback = FeedbackLoop()
        self.memory = PromptMemory()

    def optimize(self, prompt, task, task_hint):
        parsed = self.parser.parse(prompt, task)
        mutated = self.mutator.mutate(parsed["raw"])
        synthesized = self.synthesizer.synthesize(mutated, task_hint)
        score = self.scorer.score(synthesized)
        self.memory.store(synthesized, score)
        return {
            "optimized_prompt": synthesized,
            "score": score,
            "accepted": self.feedback.improve(score)
        }
