""""""
import sys
from typing import Dict, List
from pprint import pprint


VALID_ARGS: List[str] = [
    "--functions_definition",
    "--input",
    "--output"
]
DEFAULT_TESTS_PATH: str = "data/input/function_calling_tests.json"
DEFAULT_DEFINITION_PATH: str = "data/input/functions_definition.json"
DEFAULT_OUTPUT_PATH: str = "data/input/function_calls.json"



def main() -> None:
    """"""
    args: List[str] = sys.argv[1:]

    if len(args) != 6:
        print("Not enough arguments", file=sys.stderr)
        sys.exit()

    args_map: Dict[str, str] = {}

    for i in range(0, len(args), 2):
        user_arg = args[i].lower().strip()

        if user_arg in VALID_ARGS:
            args_map[user_arg] = args[i + 1]
            VALID_ARGS.remove(user_arg)
        else:
            print(f"'{user_arg}' is not a valid argument, usage:",
                  file=sys.stderr)
            sys.exit()

    pprint(args_map)

    definitions_path = args_map.get("--functions_definition", None)
    tests_path = args_map.get("--input", None)
    output_path = args_map.get("--output", None)


if __name__ == "__main__":
    main()
