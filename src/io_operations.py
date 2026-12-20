""""""
import json
from pathlib import Path
from typing import List, Any
from src.models import FunctionCallingTest, FunctionDefinition


def parse_function_definitions(functions_definition_file: Path) -> List[FunctionDefinition]:
    """"""
    json_content: List[Any] = json.loads(functions_definition_file.read_text())
    return [FunctionDefinition(**fn) for fn in json_content]


def parse_function_tests(input_file: Path) -> List[FunctionCallingTest]:
    """"""
    json_content: List[Any] = json.loads(input_file.read_text())
    return [FunctionCallingTest(**fn) for fn in json_content]
