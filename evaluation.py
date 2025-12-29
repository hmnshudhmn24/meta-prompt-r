from src.optimizer import MetaPromptOptimizer

def benchmark(cases):
    model = MetaPromptOptimizer()
    return [model.optimize(c["prompt"], c["task"], c["task_hint"]) for c in cases]
