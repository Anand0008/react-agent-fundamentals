"""Smoke tests for react-agent-fundamentals."""
from src.agent import ReActAgent
from src.mock_llm import MockLLM


def _agent():
    return ReActAgent(llm=MockLLM(seed=42))


def test_returns_a_string():
    agent = _agent()
    _result = agent.run("What is 2+2?")
    assert isinstance(_result, str) and 'Final Answer' in _result


def test_uses_llm_at_least_once():
    agent = _agent()
    _result = agent.run("hi")
    assert agent.llm.call_count >= 1


