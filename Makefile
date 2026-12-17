run:
	@uv run python -m src \
		--functions_definition data/input/functions_definition.json \
		--input data/input/function_calling_tests.json \
		--output data/output/function_calling_results.json

install:
	uv sync

debug:
	uv run python -m pdb -m src \
		--functions_definition data/input/functions_definition.json \
		--input data/input/function_calling_tests.json \
		--output data/output/function_calling_results.json

clean:
	find . -type d -name "__pycache__" -exec rm -r {} +
	find . -type d -name ".pytest_cache" -exec rm -r {} +
	find . -type d -name ".mypy_cache" -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	rm -rf build dist *.egg-info

lint:
	uv run flake8 . && uv run mypy . --warn-return-any \
		--warn-unused-ignores \
	    --ignore-missing-imports \
	    --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	uv run flake8 . && uv run mypy . --strict

.PHONY: run install debug clean lint lint-strict
