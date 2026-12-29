# from llm_sdk import Small_LLM_Model
from .models import FunctionDefinition, FunctionCall
from .constrained_decoder import Decoder


def context_creator(defs: list[FunctionDefinition]) -> str:
    role: str = "You are a function-calling assistant.\n"
    instructions: str = (
        "Your task is to select the most appropriate function "
        "for the user's request and generate its arguments.\n"
        "You must select exactly one function from these functions:\n")
    definitions = ",\n".join(f"{item} [{index}]" for index, item in enumerate(defs, start=1))
    return role + instructions + definitions


def prompt_creator(context: str, prompt: str) -> str:
    format = (
        "\nCreate a JSON object containing:\n"
        "- prompt (string): The original natural-language request\n"
        "- name (string): The name of the function to call\n"
        "- parameters (object): All required arguments with the correct types"
    )
    user_prompt = f"\nUser prompt: \"{prompt}\""
    return context + format + user_prompt


def test_llm(
        defs: list[FunctionDefinition],
        prompts: list[str]) -> list[FunctionCall]:
    # model = Small_LLM_Model()
    context = context_creator(defs)
    decoder: Decoder = Decoder(model)
    for prompt in prompts:
        full_prompt = prompt_creator(context, prompt)
        print(full_prompt) 
        object = decoder.generate(prompt, full_prompt)
        decoder.json.append(object)
    return decoder.json


