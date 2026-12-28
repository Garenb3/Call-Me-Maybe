from src import FunctionDefinition, definition_parser
from pathlib import Path
from pydantic import ValidationError
from json import JSONDecodeError


def main():
    data_file: str = "Call Me Maybe/data/input/functions_definition.json"
    json_path: Path = Path(__file__).resolve().parent.parent / data_file

    defs: list[FunctionDefinition] | None = None
    try:
        defs = definition_parser(json_path)
    except FileNotFoundError as e:
        print(f"File Not Found Error: {e}")
    except JSONDecodeError:
        print(f"JSON Decoding Error: Caught malformed JSON file")
    except ValidationError as e:
        print(e.errors()[0]["msg"].replace("Value error, ", ""))
    except ValueError as e:
        print(str(e))
    print(defs)


if __name__ == "__main__":
    main()
