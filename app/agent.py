import os
from typing import List, Dict, Any
from pathlib import Path
from dotenv import load_dotenv
import openai

load_dotenv()

class BudgetAgent:
    """
    Core agent logic for BudgetBoss. Loads context from markdown files and interacts with OpenAI's API.
    """
    def __init__(self, context_dir: str = None):
        self.context_dir = context_dir or str(Path(__file__).parent.parent / 'context')
        self.context = self._load_context()
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        openai.api_key = self.openai_api_key

    def _load_context(self) -> Dict[str, str]:
        """Load all .md files from the context directory into a dict."""
        context = {}
        context_path = Path(self.context_dir)
        for md_file in context_path.glob('*.md'):
            with open(md_file, 'r', encoding='utf-8') as f:
                context[md_file.stem] = f.read()
        return context

    def chat(self, messages: List[Dict[str, str]], model: str = 'gpt-4o', **kwargs) -> str:
        """
        Send a chat completion request to OpenAI with the given messages.
        """
        response = openai.chat.completions.create(
            model=model,
            messages=messages,
            **kwargs
        )
        return response.choices[0].message.content
