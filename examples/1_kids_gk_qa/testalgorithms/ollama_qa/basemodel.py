import json
import time
import urllib.request

from sedna.common.class_factory import ClassType, ClassFactory

SYSTEM_PROMPT = ("You are a friendly teacher for young children. "
                 "Answer the question correctly in one short sentence.")


@ClassFactory.register(ClassType.GENERAL, alias="OllamaQA")   # alias == `name:` in algorithm.yaml
class OllamaQA:
    def __init__(self, **kwargs):
        # every hyperparameter from algorithm.yaml arrives here as a keyword argument
        self.model = kwargs.get("model", "qwen3.5:4b")
        self.think = bool(kwargs.get("think", False))
        self.max_tokens = int(kwargs.get("max_tokens", 256))
        self.host = kwargs.get("host", "http://localhost:11434")

    # The singletasklearning paradigm always calls train -> save -> load -> predict.
    # A pre-trained LLM has nothing to train, so train/save do nothing.
    def train(self, train_data, valid_data=None, **kwargs):
        return None

    def save(self, model_path):
        return None

    def load(self, model_url=None):
        self._ask("Say OK.")   # warm-up, so model loading time isn't counted against question 1

    def predict(self, data, **kwargs):
        questions = data.x if hasattr(data, "x") else data
        results = []
        for i, question in enumerate(questions, 1):
            result = self._ask(question)
            print(f"[{self.model}] {i}/{len(questions)} {question} -> {result['answer']}")
            results.append(result)
        return results        # this list becomes y_pred in every metric function

    def _ask(self, question):
        body = {
            "model": self.model,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT},
                         {"role": "user", "content": question}],
            "stream": False,
            "think": self.think,                      # Qwen3.5 "thinks" by default; this turns it on/off
            "options": {"temperature": 0, "num_predict": self.max_tokens},
        }
        request = urllib.request.Request(f"{self.host}/api/chat",
                                         data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
        start = time.perf_counter()
        with urllib.request.urlopen(request, timeout=600) as response:
            out = json.load(response)
        latency = time.perf_counter() - start
        tokens = out.get("eval_count", 0)
        gen_seconds = out.get("eval_duration", 0) / 1e9 or 1e-9
        return {"answer": out["message"]["content"].strip(),
                "latency": latency,
                "tokens_per_sec": tokens / gen_seconds}
