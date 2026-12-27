from pydantic import BaseModel, Field, model_validator
from typing import Any, Self
import json
from pathlib import Path


class Parameter(BaseModel):
    type: str

    @model_validator(mode="after")
    def type_check(self) -> Self:
        self.type = self.type.lower()
        if self.type not in ["number", "string"]:
            raise ValueError(f"Invalid {self.type}")
        return self


class FunctionDefinition(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    parameters: dict[str, Parameter]
    returns: Parameter


class InputPrompt(BaseModel):
    prompt: str


class FunctionCall(BaseModel):
    prompt: str
    name: str
    parameters: dict[str, Any]

def definition_parser(data_path: Path) -> list[FunctionDefinition]:
    defs: list[FunctionDefinition] = []
    with open(data_path, "r") as f:
        data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("Expected a list of function definitions")
    for item in data:
        definition = FunctionDefinition.model_validate(item)
        defs.append(definition)
    return defs
