# ReAct Agent Fundamentals

> A hand-rolled ReAct loop with mock tools — no framework, no API keys.

Implements the classic Reason+Act loop from scratch: the LLM emits `Thought` / `Action: <tool>[<arg>]` / `Observation` triplets until it outputs `Final Answer`. Demonstrates the bare-metal control flow that frameworks like LangChain wrap.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
Thought: The user wants 4.
Observation: 4
Final Answer: 4
```

## Architecture

A single class, a three-tool registry, a mock LLM. Run the loop once and return.


```
User input -> Thought (LLM) -> Action (tool name) -> Observation (tool output) -> Final Answer
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
