from src import FunctionDefinition, definition_parser, test_llm, prompt_parser
from pathlib import Path
from pydantic import ValidationError
from json import JSONDecodeError


def main():
    data_file: str = "Call Me Maybe/data/input/functions_definition.json"
    prompt_file: str = "Call Me Maybe/data/input/function_calling_tests.json"
    json_path: Path = Path(__file__).resolve().parent.parent / data_file
    prompt_path: Path = Path(__file__).resolve().parent.parent / prompt_file

    defs: list[FunctionDefinition] | None = None
    try:
        defs = definition_parser(json_path)
        prompts = prompt_parser(prompt_path)
        test_llm(defs, prompts)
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
