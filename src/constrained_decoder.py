# from llm_sdk import Small_LLM_Model
import numpy as np
from .models import FunctionDefinition, FunctionCall
from typing import Any

class Decoder():
    structures: dict[int, str]
    json: list[FunctionCall]
    model: Small_LLM_Model
    index: int
    name: str
    parameters: dict[str, Any]

    def __init__(self, model: Small_LLM_Model, defs: list[FunctionDefinition]):
        self.structures = {
            0: "name",
            1: "parameters",
            2: "end"
        }
        self.json = []
        self.model = model

    def reset(self):
        self. index = 0
        self.name = ""
        self.parameters = {}

    def is_valid(self, logit: float) -> bool:
        return True

    def generate(self, user_prompt: str, full_prompt: str) -> FunctionCall:
        self.reset()
        while True:
            input_ids = self.model.encode(full_prompt)[0].tolist()
            logits = self.model.get_logits_from_input_ids(input_ids)
            for idx, logit in enumerate(logits):
                if not self.is_valid(logit):
                    logits[idx] = float("-inf")
                next_logit = int(np.argmax(logits))
            print(f"Next Token: {self.model.decode([next_logit])}")
            full_prompt += next_logit
            if self.structures.get(self.index) == "end":
                break
        return FunctionCall(
            prompt=user_prompt, name=self.name, parameters=self.parameters)
