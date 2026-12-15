1. How LLMs generate text (the foundation)

Tokens and tokenization (BPE, the Ġ space marker)
Token IDs and the vocabulary (the vocab JSON file maps IDs to token strings)
Logits: one raw score per vocabulary token for the next position
Token selection: greedy (argmax) vs sampling
Autoregressive generation: append the chosen token, run the model again, repeat

2. Constrained decoding (the core of the project)

Masking logits: set invalid tokens to -inf so they can never be picked
Deciding which tokens are valid at each step, using the vocab file to know each token's string
Treating JSON generation as a state machine / incremental parser: after {"name": " what can come next? A digit? A quote? A letter from a valid function name?
Schema-aware constraints:
function name restricted to the names in functions_definition.json
number allows only digits, -, ., (maybe e), with valid structure
string allows any text until the closing quote, with escaping handled
boolean, and possibly others
Why a token can span multiple characters, so you check whether a token's string keeps the partial output a valid prefix
Knowing when to stop generating (closing brace, EOS token)

3. Prompt design (but not as the main mechanism)

The model still needs context: the function definitions plus the user prompt, so it can choose well
The subject explicitly forbids relying on the model to produce valid JSON by itself. The prompt guides what it picks, and decoding enforces the shape
Function selection must come from the LLM, not heuristics or keyword matching

4. Python skills the subject demands

Python 3.10+, type hints everywhere, mypy clean, flake8 clean
Docstrings (PEP 257)
Pydantic: all classes must use it for validation (models for function definitions, tests, and output)
JSON loading and writing, with error handling for invalid or missing files
Exceptions and context managers (with), so the program never crashes
argparse for --functions_definition, --input, --output
numpy (useful for the logits array and masking)

5. Tooling and project setup

uv (virtual env, uv sync, uv run python -m src) with pyproject.toml and uv.lock
Running a package with python -m src, so you need src/__main__.py
Makefile with install, run, debug (pdb), clean, lint
.gitignore, and testing with pytest or unittest (not graded, but useful)
Using the provided llm_sdk package only through its public methods (no private attributes)

6. Constraints and rules to remember

Forbidden: dspy, transformers, outlines, pytorch, huggingface packages in your own code
Under 5 minutes for all prompts, 90%+ accuracy, 100% valid JSON
No hardcoding. Inputs change during peer review
Output must match the exact keys: prompt, name, parameters, with correct types
Edge cases: empty strings, large numbers, special characters, ambiguous prompts, multi-parameter functions

7. Documentation and evaluation

README with the italic first line, plus Description, Instructions, Resources (including how you used AI), algorithm explanation, design decisions, performance analysis, challenges, testing strategy, and usage examples
At defense you may be asked to modify the code live, and the AI section stresses that you must be able to explain every line
Bonus ideas
Recode the tokenizer yourself using only get_logits_from_input_ids and the vocab file
Support multiple models
Caching and other performance optimizations
Visualizing generation
Nested function arguments
Advanced error recovery
Suggested learning order
Play with the SDK: encode a sentence, get logits, pick the argmax, and generate a few tokens by hand.
Load the vocab file and map IDs to strings.
Constrain one tiny thing first, like forcing the output to be one of the function names.
Add the number and string constraints.
Assemble the full JSON, then do error handling, linting, tests, and the README.

Since you'll need to defend this to evaluators, build it step by step in small pieces you understand rather than all at once. Want me to expand on any one of these, for example how the JSON state machine for constrained decoding works?

give me the scope of it and by that I mean all the concepts I should search and master before pushing this project, because I find it hard as a 42 student to know where the scope of search is I hope you know what I mean, for example: tansformers, should I study them in this project or no need

Yes, I know what you mean. The rule of thumb is to study whatever you touch directly in your code, understand the black boxes around it at a "what goes in, what comes out" level, and skip the internals.

Tier 1: Must master (you'll code it and be asked about it)

Tokenization and vocabulary

What a token is (a subword piece, not a word or a character)
BPE at a conceptual level, and why Ġ marks a leading space
Token ID ↔ token string mapping via the vocab JSON
Why one token can be several characters, which is what makes constrained decoding tricky
Special tokens, especially EOS (end of sequence)

Logits and token selection

Logits are one raw score per vocabulary token for the next position
Logits vs probabilities (softmax), and why you don't even need softmax for greedy selection
Greedy decoding (argmax), vs sampling and temperature (just know they exist)

Autoregressive generation loop

Run the model, pick a token, append it, repeat until done
Why this loop is where you intervene

Constrained decoding (the heart of the project)

Masking invalid tokens by setting their logits to -inf
Computing "which tokens are valid right now" from the text generated so far
Prefix checking: does appending this token's string keep the output a valid prefix of something legal?
JSON structure as a state machine (expecting a key, a colon, a value, a comma, and so on)
Type rules per JSON type: number (sign, digits, decimal point, exponent), string (quotes, escaping), boolean
Restricting a choice to a finite set (function names), which is basically a trie or prefix-matching problem
Stop conditions

Python and tooling the subject requires

Pydantic models and validation
Type hints, mypy, flake8, docstrings
argparse, JSON read/write, exceptions, context managers
uv, pyproject.toml, python -m src (__main__.py), Makefile
numpy basics (arrays, masking, argmax)
Tier 2: Understand at a high level (be able to explain, not implement)

Transformers (your example)
You don't need to study them in depth. You need to know that the model is a function that takes a list of token IDs and returns logits for the next token. That's all your code ever sees. Attention, embeddings, layers, and training are not part of the project. Evaluators might ask "how does the LLM produce logits?", and a two-sentence answer is enough ("a neural network, a transformer, processes the token IDs and outputs a score for every token in the vocabulary").

Other high-level topics:

What parameters mean (why 0.6B is "small") and why small models are unreliable at JSON
What a prompt does: the model needs the function descriptions and the user request as context so it can choose well
Why function calling exists (the introduction chapter)
KV cache, if you want a performance bonus (just the idea: don't recompute everything each step)
Tier 3: Skip for this project
Attention math, backpropagation, training, fine-tuning
PyTorch internals (the libs are forbidden in your own code anyway)
RAG, embeddings, vector databases, agents, LangChain-style frameworks
Prompt engineering tricks like chain-of-thought and few-shot optimization (a clear, simple prompt is enough)
Quantization, GPUs, and deployment
Quick self-test

Before you start coding, you should be able to answer these without looking anything up:

What does the model return, and what shape is it?
How do I turn a token ID into a string, and why isn't that always a clean character boundary?
If the output so far is {"name": "fn_, which tokens are legal next, and how do I compute that?
How does masking with -inf guarantee a token is never chosen?
How do I know when a number or string value is finished?







--------------------------------------------------------------------------------------------------------




call me maybe: Study Scope
What to study before starting the 42 "call me maybe" project (function calling with constrained decoding).
Rule of thumb: study what you touch directly in your code, understand the black boxes around it at a "what goes in, what comes out" level, and skip the internals.
Tier 1: Must master (you'll code it and be asked about it)
Tokenization and vocabulary
• What a token is: a subword piece, not a word or a character
• BPE at a conceptual level, and why Ġ marks a leading space
• Token ID to token string mapping via the vocab JSON
• Why one token can be several characters, which is what makes constrained decoding tricky
• Special tokens, especially EOS (end of sequence)
Logits and token selection
• Logits are one raw score per vocabulary token for the next position
• Logits vs probabilities (softmax), and why you don't even need softmax for greedy selection
• Greedy decoding (argmax), vs sampling and temperature (just know they exist)
Autoregressive generation loop
• Run the model, pick a token, append it, repeat until done
• This loop is where you intervene
Constrained decoding (the heart of the project)
• Masking invalid tokens by setting their logits to -inf
• Computing "which tokens are valid right now" from the text generated so far
• Prefix checking: does appending this token's string keep the output a valid prefix of something legal?
• JSON structure as a state machine (expecting a key, a colon, a value, a comma, and so on)
• Type rules per JSON type: number (sign, digits, decimal point, exponent), string (quotes, escaping), boolean
• Restricting a choice to a finite set (function names), which is basically a trie or prefix-matching problem
• Stop conditions
Python and tooling the subject requires
• Pydantic models and validation
• Type hints, mypy, flake8, docstrings
• argparse, JSON read/write, exceptions, context managers
• uv, pyproject.toml, python -m src (__main__.py), Makefile
• numpy basics (arrays, masking, argmax)
Tier 2: Understand at a high level (explain, don't implement)
Transformers
You don't need to study them in depth. Know that the model is a function that takes a list of token IDs and returns logits for the next token. That's all your code ever sees. Attention, embeddings, layers, and training are not part of the project.
If an evaluator asks "how does the LLM produce logits?", a two-sentence answer is enough: a neural network (a transformer) processes the token IDs and outputs a score for every token in the vocabulary.
Other high-level topics
• What parameters mean (why 0.6B is "small") and why small models are unreliable at JSON
• What a prompt does: the model needs the function descriptions and the user request as context so it can choose well
• Why function calling exists (the introduction chapter)
• KV cache, if you want a performance bonus (just the idea: don't recompute everything each step)
Tier 3: Skip for this project
• Attention math, backpropagation, training, fine-tuning
• PyTorch internals (the libraries are forbidden in your own code anyway)
• RAG, embeddings, vector databases, agents, LangChain-style frameworks
• Prompt engineering tricks like chain-of-thought and few-shot optimization (a clear, simple prompt is enough)
• Quantization, GPUs, and deployment
Quick self-test
Before you start coding, you should be able to answer these without looking anything up:
1.  What does the model return, and what shape is it?
2.  How do I turn a token ID into a string, and why isn't that always a clean character boundary?
3.  If the output so far is {"name": "fn_, which tokens are legal next, and how do I compute that?
4.  How does masking with -inf guarantee a token is never chosen?
5.  How do I know when a number or string value is finished?
If you can answer all five, you have the scope covered. If any is fuzzy, that's your next thing to study.
Suggested search order
1.  How LLM inference works (token to logits to next token)
2.  BPE tokenization
3.  Constrained decoding / structured generation (search for "logit masking" or "grammar-constrained decoding" concepts, not the forbidden libraries' source code)
4.  Pydantic
