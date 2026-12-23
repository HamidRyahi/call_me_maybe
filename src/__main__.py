""""""
import sys
from llm_sdk import Small_LLM_Model
from argparse import Namespace
from typing import List, NoReturn
from src.models import  FunctionResult
from src.io_utils import parse_arguments, parse_json_file, write_output
from src.decoder import ConstrainedDecoder


DEFAULT_FUNCTIONS_DEFINITION: str = "data/input/functions_definition.json"
DEFAULT_INPUT: str = "data/input/function_calling_tests.json"
DEFAULT_OUTPUT: str = "data/output/function_calls.json"


def exit_with_error(step: str, error: Exception) -> NoReturn:
    """"""
    print(f"[ERROR] {step}: {type(error).__name__}: {error}",
          file=sys.stderr)
    sys.exit(1)


def main():
    """"""
    try:
        args: Namespace = parse_arguments()
    except Exception as error:
        exit_with_error("Could not parse arguments", error)

    functions_definition_file = args.functions_definition
    input_file = args.input
    output_file = args.output

    try:
        functions_definitions = parse_json_file(
            functions_definition_file,
            "definitions")
    except Exception as error:
        exit_with_error(
            f"Could not load '{functions_definition_file}'", error)

    try:
        prompts = parse_json_file(input_file, "tests")
    except Exception as error:
        exit_with_error(f"Could not load '{input_file}'", error)

    if not functions_definitions or not prompts:
        print("[ERROR] No function definitions or no test cases found.",
              file=sys.stderr)
        sys.exit(1)

    print("Loading LLM model...")
    try:
        llm_model: Small_LLM_Model = Small_LLM_Model()
    except Exception as error:
        exit_with_error("Could not load the LLM model", error)

    try:
        decoder: ConstrainedDecoder = ConstrainedDecoder(
            model=llm_model,
            functions_defs=functions_definitions,
        )
    except Exception as error:
        exit_with_error("Could not create the decoder", error)

    results: List[FunctionResult] = []
    failed: int = 0

    for i, prompt in enumerate(prompts):

        prompt_text: str = prompt.prompt.strip()

        if not prompt_text:
            print(f"[WARN] Test case {i + 1} has empty 'prompt' field, "
                  "skipping...", file=sys.stderr)
            continue

        print(f"[{i + 1}/{len(prompts)}] Prompt: '{prompt_text}'")

        try:
            result = decoder.process_prompt(prompt_text)
        except Exception as error:
            print(f"[ERROR] Test case {i + 1} failed: "
                  f"{type(error).__name__}: {error}", file=sys.stderr)
            failed += 1
            continue

        results.append(result)

    try:
        write_output(
            output_file=output_file,
            results=results
        )
    except (OSError, TypeError, ValueError) as error:
        exit_with_error(f"Could not write '{output_file}'", error)

    if failed:
        print(f"[ERROR] {failed} test case(s) failed.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Process cancelled by user.",
              file=sys.stderr)
        sys.exit(130)
    except Exception as error:
        print(f"[ERROR] {type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(1)
