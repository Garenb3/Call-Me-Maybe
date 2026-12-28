from pydantic import BaseModel, model_validator
import json
from pathlib import Path
from .models import FunctionDefinition


def definition_parser(data_path: Path) -> list[FunctionDefinition]:
    defs: list[FunctionDefinition] = []
    with open(data_path, "r") as f:
        data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("Expected a list of function definitions")
    names: set = set()
    for item in data:
        defi----------nition = FunctionDefinition.model_validate(item)
        if definition.name in names:
            raise ValueError(
                "Function names should be unique."
                f" Caught duplicate '{definition.name}'")
        names.add(definition.name)
        defs.append(definition)
    return defs
