# from llm_sdk import Small_LLM_Model
import numpy as np
from .models import FunctionDefinition


def context_creator(defs: list[FunctionDefinition]) -> str:
    role: str = "You are a function-calling assistant.\n"
    instructions: str = (
        "Your task is to select the most appropriate function"
        "for the user's request and generate its arguments.\n"
        "You must select exactly one function from these functions:\n")
    definitions = ",\n".join(f"{item} [{index}]" for index, item in enumerate(defs, start=1))
    return role + instructions + definitions


def prompt_creator(context: str, prompt: str) -> str:
    user_prompt = f"\nUser prompt: {prompt}\n"
    instructions = (
        "Create a JSON object containing:\n"
        "- prompt (string): The original natural-language request\n"
        "- name (string): The name of the function to call\n"
        "-parameters (object): All required arguments with the correct types"
    )
    return context + user_prompt + instructions


def test_llm(defs: list[FunctionDefinition], prompts: list[str]):
    # model = Small_LLM_Model()
    context = context_creator(defs)
    print("context:")
    for prompt in prompts:
        full_prompt = prompt_creator(context, prompt)

        # input_ids = model.encode(prompt)[0].tolist()
        # logits = model.get_logits_from_input_ids(input_ids)
        # next_logit = int(np.argmax(logits))
        # print(f"Length of logits: {len(logits)}")
        # print(f"Next Token: {model.decode([next_logit])}")