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

- _Interact with external systems:_ Call APIs, query databases, control devices.
- _Execute code:_ Perform calculations, data transformations, file operations.
- _Chain operations:_ Break complex tasks into executable steps.
- _Provide structured output:_ Generate JSON, XML, or other machine-readable formats.
- _Extract structured data from unstructured text:_ For example, given a large book, extract fields such as:{protagonist name, protagonist sex, protagonist
age}

- This technology powers modern AI assistants, code generation tools, and autonomous agents, while also enabling tasks like automatic information extraction and knowledge structuring from raw text.

# The Challenge:
- Small language models (like the 0.6B parameter model you’ll use) are notoriously unreliable at generating structured output.
- When prompted to produce JSON, they might succeed only 30% of the time. Yet production systems achieve 99%+ reliability with these same small models.
- How? The answer lies in _constrained decoding_ — a technique that guides the model’s output token-by-token to guarantee valid structure, without relying on prompting alone.

# Common Instructions:
- You can use the numpy and json packages.
- You should create a virtual environment and install the packages _numpy_ and _pydantic_ using _uv_.

# Mandatory part:
- In this project, you will create a function calling tool that translates natural language prompts into structured function calls.
- Given a question like "What is the sum of 40 and 2?", your solution should not return 42, but instead provide:
• The function name: fn_add_numbers
• The arguments: {"a": 40, "b": 2}
- Your implementation must use constrained decoding to guarantee 100% valid JSON output, ensuring near-perfect reliability even with a small 0.6B parameter model.

