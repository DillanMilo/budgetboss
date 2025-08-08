import os
from typing import List, Dict, Any
from pathlib import Path
from dotenv import load_dotenv
import openai

# Ollama runs a local OpenAI-compatible API at http://localhost:11434/v1
openai.base_url = "http://localhost:11434/v1"

class BudgetAgent:
    """
    Core agent logic for BudgetBoss. Loads context from markdown files and interacts with Ollama's OpenAI-compatible API.
    Requires Ollama running locally (https://ollama.com/).
    """
    def __init__(self, context_dir: str = None):
        self.context_dir = context_dir or str(Path(__file__).parent.parent / 'context')
        self.context = self._load_context()

    def _load_context(self) -> Dict[str, str]:
        """Load all .md files from the context directory into a dict."""
        context = {}
        context_path = Path(self.context_dir)
        for md_file in context_path.glob('*.md'):
            with open(md_file, 'r', encoding='utf-8') as f:
                context[md_file.stem] = f.read()
        return context

    def chat(self, messages: List[Dict[str, str]], model: str = 'llama2', **kwargs) -> str:
        """
        Send a chat completion request to Ollama with the given messages.
        """
        response = openai.chat.completions.create(
            model=model,
            messages=messages,
            **kwargs
        )
        return response.choices[0].message.content
