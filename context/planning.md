# 🧠 BudgetBoss – Planning & Architecture

## 🔍 Project Overview

BudgetBoss is an AI-powered budgeting agent for freelancers and small business owners — starting with Creative Currents LLC. It helps users track income and expenses, estimate taxes, view net profit, and receive intelligent financial suggestions.

The agent operates through natural language interactions and uses markdown-based context engineering to understand goals, constraints, tone, and user preferences.

---

## 🎯 Project Goals

- Build a fully functioning budgeting agent in **Python**.
- Keep the codebase **clean, modular, and under 500 lines per file**.
- Use **markdown context files** to drive behavior and decision-making.
- Store and reference past budgets to provide trends and insights.
- Be able to expand later into a **beautiful, responsive frontend UI** using TypeScript, Tailwind, and ShadCN (Phase 2).

---

## 📐 Architecture Overview

### Backend Stack (Phase 1)

| Layer               | Tool                                                         |
| ------------------- | ------------------------------------------------------------ |
| Agent logic         | Python 3.11+                                                 |
| API layer           | FastAPI                                                      |
| AI interaction      | **Ollama** (running `mistral` or another open model locally) |
| Compatibility Layer | OpenAI Python SDK (used to format requests for Ollama)       |
| Memory (optional)   | Supabase or local JSON                                       |
| Data validation     | Pydantic                                                     |
| Environment config  | python-dotenv                                                |

### Context Directory

Contains all `.md` files that the agent will read and reference:

- `goal.md`
- `user_profile.md`
- `instructions.md`
- `tone_style.md`
- `tools.md`
- `examples.md`
- `tax_rules.md`
- `budget_template.md`
- `memory_logic.md`
- `prompts.md`
- `styling.md`
- `claude.md`
- `planning.md`

---

## 🧱 File Structure

```bash
budgetboss/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── agent.py             # Core agent logic + LLM integration
│   ├── budget_logic.py      # Handles income, expense, and tax math
│   ├── tools.py             # Helpers: formatting, calculations
│   ├── memory.py            # Optional: logs data to Supabase or local file
│   ├── prompts.py           # Prompt templates and loaders
│   └── __init__.py
│
├── context/                 # Markdown context files
├── tests/                   # Pytest unit tests
├── .env                     # API keys and environment variables
├── requirements.txt
├── README.md
└── task.md
```
