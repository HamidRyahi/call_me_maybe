""""""
import json
from pathlib import Path
from typing import List, Union
from src.models import FunctionCallingTest, FunctionDefinition
from argparse import ArgumentParser, Namespace


def parse_arguments() -> Namespace:
    """"""
    parser: ArgumentParser = ArgumentParser(
        description="Function calling system using constrained decoding."
    )

    parser.add_argument(
        "--functions_definition",
        type=Path,
        default=Path("data/input/functions_definition.json"),
        help="Path to the function definitions JSON file",
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/input/function_calling_tests.json"),
        help="Path to the input JSON file",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/output/function_calls.json"),
        help="Path to the output JSON file",
    )

    return parser.parse_args()


def parse_json_file(
    json_file: Path,
    file_type: str
) -> Union[List[FunctionDefinition], List[FunctionCallingTest]]:
    """Load a JSON list and turn each item into a model object."""
    json_content = json.loads(json_file.read_text(encoding="utf-8"))

    if not isinstance(json_content, list):
        raise ValueError("the JSON file must contain a list")

    if file_type == "definitions":
        return [FunctionDefinition(**fn) for fn in json_content]
    return [FunctionCallingTest(**fn) for fn in json_content]


def write_output(output_file: Path, results) -> None:
    """"""
    output_file.parent.mkdir(parents=True, exist_ok=True)
    data = [result.model_dump() for result in results]
    output_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
