from src import (FunctionDefinition, definition_parser, test_llm, prompt_parser,
                 FunctionCall)
from pathlib import Path
from pydantic import ValidationError
from json import JSONDecodeError
import json


def export_to_json(objects: list[FunctionCall], dir: str, file_name: str):
    if not file_name.endswith(".json"):
        file_name += ".json"
    output_path = Path(dir)
    output_path.mkdir(parents=True, exist_ok=True)
    output_file = output_path / file_name
    json_data = json.dumps(
        [obj.model_dump(mode="json") for obj in objects], indent = 2)
    output_file.write_bytes(json_data)

def main():
    data_file: str = "Call Me Maybe/data/input/functions_definition.json"
    prompt_file: str = "Call Me Maybe/data/input/function_calling_tests.json"
    output_file: str = "function_calls.json"

    json_path: Path = Path(__file__).resolve().parent.parent / data_file
    prompt_path: Path = Path(__file__).resolve().parent.parent / prompt_file
    output_path: str = "Call Me Maybe/data/output/"

    defs: list[FunctionDefinition] | None = None
    try:
        defs = definition_parser(json_path)
        prompts = prompt_parser(prompt_path)
        function_calls: list[FunctionCall] = test_llm(defs, prompts)
        export_to_json(function_calls, output_path, output_file)
    except FileNotFoundError as e:
        print(f"File Not Found Error: {e}")
    except JSONDecodeError:
        print(f"JSON Decoding Error: Caught malformed JSON file")
    except ValidationError as e:
        print(e.errors()[0]["msg"].replace("Value error, ", ""))
    except ValueError as e:
        print(str(e))
    # print(defs)


if __name__ == "__main__":
    main()
