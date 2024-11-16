"""Entry point for react-agent-fundamentals.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import ReActAgent
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=11)
    agent = ReActAgent(llm=llm)
    print(agent.run('What is 2 + 2?'))


if __name__ == "__main__":
    main()
