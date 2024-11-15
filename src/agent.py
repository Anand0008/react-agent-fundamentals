"""ReActAgent — Classic ReAct loop with a mock LLM and three toy tools."""
from __future__ import annotations

from dataclasses import dataclass

from src.tools import TOOLS


@dataclass
class ReActAgent:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        thought = self.llm.respond(f'Thought for: {user_input}')
        action = 'calc'
        observation = TOOLS[action]('2+2')
        return f'{thought}\nObservation: {observation}\nFinal Answer: {observation}'
