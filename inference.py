import json
from src.optimizer import MetaPromptOptimizer

model = MetaPromptOptimizer()

def predict(inputs):
    return model.optimize(inputs["prompt"], inputs["task"], inputs["task_hint"])

if __name__ == "__main__":
    sample = {
        "prompt": "Explain what a neural network is.",
        "task": "qa",
        "task_hint": "Answer accurately and simply."
    }
    print(json.dumps(predict(sample), indent=2))
