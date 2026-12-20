""""""
from argparse import ArgumentParser, Namespace
from pathlib import Path
from typing import List
from llm_sdk import Small_LLM_Model
from src.models import FunctionCallingTest, FunctionDefinition, FunctionResult
from src.io_operations import parse_function_definitions, parse_function_tests
from src.decoder import ConstrainedDecoder


DEFAULT_FUNCTIONS_DEFINITION: str = "data/input/functions_definition.json"
DEFAULT_INPUT: str = "data/input/function_calling_tests.json"
DEFAULT_OUTPUT: str = "data/output/function_calls.json"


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


def main():
    """"""
    args: Namespace = parse_arguments()

    functions_definition_file = args.functions_definition
    input_file = args.input
    output_file = args.output

    # for path in (functions_definition, input_file):
    #     if not path.is_file():
    #         raise FileNotFoundError(
    #             f"Input file does not exist: {path}"
    #         )

    # output_file.parent.mkdir(parents=True, exist_ok=True)

    functions_definitions: List[FunctionDefinition] = parse_function_definitions(
        functions_definition_file)

    functions_tests: List[FunctionCallingTest] = parse_function_tests(input_file)

    llm: Small_LLM_Model = Small_LLM_Model()
    decoder: ConstrainedDecoder = ConstrainedDecoder()
    results: List[FunctionResult] = []


if __name__ == "__main__":
    main()
