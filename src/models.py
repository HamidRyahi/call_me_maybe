""""""
from pydantic import BaseModel
from typing import Dict, Any


class FunctionCallingTest(BaseModel):
    """"""
    prompt: str


class ParameterType(BaseModel):
    """"""
    type: str


class FunctionDefinition(BaseModel):
    """"""
    name: str
    description: str
    parameters: Dict[str, ParameterType]
    returns: ParameterType


class FunctionResult(BaseModel):
    """"""
    prompt: str
    name: str
    parameters: Dict[str, Any]
