import json
from pathlib import Path
from .models import FunctionDefinition, Parameter


def definition_parser() -> list[FunctionDefinition]:
    data_file: str = "data/input/functions_definition.json"
    json_path: Path = Path(__file__).resolve().parent.parent / data_file
    required: list[str] = ["name", "description", "parameters", "returns"]
    defs: list[FunctionDefinition] = []
    with open(json_path, "r") as f:
        data = json.load(f)
        for item in data:
            for req in required:
                if item.get(req) is None:
                    raise KeyError(f"Caught missing '{req}' field in '{item}'")
            name: str = item.get("name")
            description: str = item.get("name", None)
            parameters: dict[str, Parameter] = item.get("parameters")
            try:
                for key, val in parameters.items():
                    param_type: str | None = val.get("type", None)
                    if param_type is None:
                        raise KeyError(
                            "Missing 'type' field in "
                            f"'key: {parameters}' in '{item}'")
                    param: Parameter = Parameter(type=param_type)
                    parameters[key] = param
            except AttributeError:
                raise TypeError(
                    f"Caught invalid 'parameters' field in '{item}'")
            returns_field: dict[str, str] = item.get("returns", None)
            try:
                returns_type = returns_field.get("type", None)
                if returns_type is None:
                    raise KeyError(
                        "Missing 'type' field in"
                        f" 'returns: {returns_field}' in '{item}'")
            except AttributeError:
                raise TypeError(f"Caught invalid 'returns' field in '{item}'")
            returns = Parameter(type=returns_type)
            definition = FunctionDefinition(
                name=name, description=description,
                parameters=parameters, returns=returns)
            defs.append(definition)
    return defs
