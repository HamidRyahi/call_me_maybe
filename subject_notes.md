# What is Function Calling?
- Large Language Models (LLMs) are powerful at understanding and generating human language, but they don’t naturally produce structured, machine-executable output.
- Function calling bridges this gap by translating natural language requests into precise function calls with typed arguments.
- The function calling system doesn’t answer the question directly. Instead, it provides the tools to solve it: the right function name and the correct arguments with proper types.

- User: "What is the sum of 40 and 2?"

- Traditional LLM: "The sum of 40 and 2 is 42."
- Function Calling System:

```json
{
    "function": "add_numbers",
    "arguments": {"a": 40, "b": 2}
}
```

- The function calling system doesn’t answer the question directly.
- Instead, it provides the tools to solve it: the right function name and the correct arguments with proper types.

# Why is This Important?
- Function calling enables LLMs to:

- Interact with external systems: Call APIs, query databases, control devices.
- Execute code: Perform calculations, data transformations, file operations.
- Chain operations: Break complex tasks into executable steps.
- Provide structured output: Generate JSON, XML, or other machine-readable formats.
- Extract structured data from unstructured text: For example, given a large book, extract fields such as:{protagonist name, protagonist sex, protagonist
age}

- This technology powers modern AI assistants, code generation tools, and autonomous agents, while also enabling tasks like automatic information extraction and knowledge structuring from raw text.

# The Challenge:
- Small language models (like the 0.6B parameter model you’ll use) are notoriously unreliable at generating structured output.
- When prompted to produce JSON, they might succeed only 30% of the time. Yet production systems achieve 99%+ reliability with these same small models.
- How? The answer lies in _constrained decoding_ — a technique that guides the model’s output token-by-token to guarantee valid structure, without relying on prompting alone.

# Common Instructions:
- You can use the numpy and json packages.
- You should create a virtual environment and install the packages _numpy_ and _pydantic_ using _uv_.

